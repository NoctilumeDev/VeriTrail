from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


PLAN_SCHEMA = "veritrail/post-r1-oracle-falsifier-qualification-plan/0.1"
RESULT_SCHEMA = "veritrail/post-r1-oracle-falsifier-qualification-result/0.1"
REFERENCE_PROJECTOR_ID = "git-ls-tree-r-z-full-tree/0.1"
REFERENCE_NORMALIZATION_ID = "post-r1-ls-tree-terminal-records/0.1"
DUT_PROJECTOR_ID = "veritrail-review-python-raw-tree-projector/0.1"
DUT_NORMALIZATION_ID = "veritrail-review-source-snapshot-canonicalization/0.1"
ADMITTED = "REFERENCE_BASELINE_CONSISTENT"


class QualificationError(RuntimeError):
    pass


class RecordParseError(QualificationError):
    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


@dataclass(frozen=True)
class TerminalRecord:
    git_mode: str
    git_object_type: str
    git_oid_sha1: str
    git_path_hex: str

    @property
    def path_bytes(self) -> bytes:
        return bytes.fromhex(self.git_path_hex)

    @property
    def entry_kind(self) -> str:
        return {
            ("100644", "BLOB"): "REGULAR_BLOB",
            ("100755", "BLOB"): "EXECUTABLE_BLOB",
            ("120000", "BLOB"): "SYMLINK_BLOB",
            ("160000", "COMMIT"): "GITLINK",
            ("040000", "TREE"): "DIRECTORY",
        }.get((self.git_mode, self.git_object_type), "OTHER_TRACKED_ENTRY")

    def document(self) -> dict[str, str]:
        return {
            "entry_kind": self.entry_kind,
            "git_mode": self.git_mode,
            "git_object_type": self.git_object_type,
            "git_oid_sha1": self.git_oid_sha1,
            "git_path_hex": self.git_path_hex,
        }

    def raw_record(self) -> bytes:
        return (
            self.git_mode.encode("ascii")
            + b" "
            + self.git_object_type.lower().encode("ascii")
            + b" "
            + self.git_oid_sha1.encode("ascii")
            + b"\t"
            + self.path_bytes
            + b"\x00"
        )


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise QualificationError(message)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=True,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("ascii")


def load_plan(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    value = json.loads(raw)
    _require(isinstance(value, dict), "qualification plan must be a JSON object")
    _require(value.get("schema") == PLAN_SCHEMA, "unexpected qualification plan schema")
    _require(value.get("plan_state") == "SEALED_FOR_QUALIFICATION", "plan is not sealed")
    _validate_plan(value)
    return value, _sha256(raw)


def _validate_plan(plan: dict[str, Any]) -> None:
    required = plan.get("required_falsifiers")
    mutations = plan.get("critical_mutations")
    _require(isinstance(required, list) and len(required) == 8, "expected eight falsifiers")
    _require(isinstance(mutations, list) and len(mutations) == 10, "expected ten mutations")
    ids = [item.get("id") for item in [*required, *mutations]]
    _require(all(isinstance(item, str) and item for item in ids), "invalid suite id")
    _require(len(ids) == len(set(ids)), "duplicate suite id")
    for item in [*required, *mutations]:
        _require(isinstance(item.get("operation"), str), f"missing operation: {item}")
        reasons = item.get("expected_reasons")
        _require(
            isinstance(reasons, list)
            and reasons
            and all(isinstance(reason, str) for reason in reasons),
            f"missing expected reasons: {item.get('id')}",
        )
    expected = plan.get("sealed_reference_expectation")
    _require(isinstance(expected, dict), "missing sealed reference expectation")
    _require(expected.get("terminal_entry_count") == 4682, "unexpected sealed entry count")
    _require(
        expected.get("raw_ls_tree_sha256")
        == "545f7ec8186243915d027c2bcfe7b3991ccfc076df90d982bce2b419fad94a61",
        "unexpected sealed raw digest",
    )
    _require(
        expected.get("canonical_records_sha256")
        == "427931a8ab7b5bc4b853c79c2afc4b38a28c934fba17ad3397b7bd818d121a71",
        "unexpected sealed canonical digest",
    )


def parse_ls_tree(raw: bytes) -> tuple[TerminalRecord, ...]:
    records: list[TerminalRecord] = []
    seen_paths: set[bytes] = set()
    for raw_record in raw.split(b"\x00"):
        if not raw_record:
            continue
        header, separator, path = raw_record.partition(b"\t")
        if not separator or not path:
            raise RecordParseError("MALFORMED_LS_TREE_RECORD")
        if path in seen_paths:
            raise RecordParseError("DUPLICATE_PATH")
        parts = header.split(b" ")
        if len(parts) != 3:
            raise RecordParseError("MALFORMED_LS_TREE_HEADER")
        try:
            mode, object_type, oid = (part.decode("ascii") for part in parts)
        except UnicodeDecodeError as exc:
            raise RecordParseError("NON_ASCII_LS_TREE_HEADER") from exc
        if len(mode) != 6 or any(char not in "01234567" for char in mode):
            raise RecordParseError("INVALID_GIT_MODE")
        if object_type not in {"blob", "commit", "tree"}:
            raise RecordParseError("INVALID_GIT_OBJECT_TYPE")
        if len(oid) != 40 or any(char not in "0123456789abcdef" for char in oid):
            raise RecordParseError("INVALID_GIT_OID")
        if path.startswith(b"/") or path.endswith(b"/") or b"\x00" in path:
            raise RecordParseError("INVALID_GIT_PATH")
        seen_paths.add(path)
        records.append(
            TerminalRecord(
                git_mode=mode,
                git_object_type=object_type.upper(),
                git_oid_sha1=oid,
                git_path_hex=path.hex(),
            )
        )
    records.sort(key=lambda record: record.path_bytes)
    return tuple(records)


def encode_records(records: list[TerminalRecord] | tuple[TerminalRecord, ...]) -> bytes:
    ordered = sorted(records, key=lambda record: record.path_bytes)
    return b"".join(record.raw_record() for record in ordered)


def canonical_records_bytes(records: tuple[TerminalRecord, ...] | list[TerminalRecord]) -> bytes:
    ordered = sorted(records, key=lambda record: record.path_bytes)
    return _canonical_json_bytes([record.document() for record in ordered])


def kind_counts(records: tuple[TerminalRecord, ...] | list[TerminalRecord]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for record in records:
        counts[record.entry_kind] = counts.get(record.entry_kind, 0) + 1
    return dict(sorted(counts.items()))


def make_envelope(
    plan: dict[str, Any],
    *,
    raw: bytes,
    plan_sha256: str,
    runtime: dict[str, str],
) -> dict[str, Any]:
    subject = plan["case_identity"]
    evidence_ids = list(plan["required_evidence_ids"])
    return {
        "subject": {
            "tag_object_sha1": subject["tag_object_sha1"],
            "peeled_commit_sha1": subject["peeled_commit_sha1"],
            "root_tree_sha1": subject["root_tree_sha1"],
        },
        "reference_path": {
            "path_id": plan["oracle_path"]["path_id"],
            "projector_id": REFERENCE_PROJECTOR_ID,
            "normalization_id": REFERENCE_NORMALIZATION_ID,
            "imports_dut_code": False,
        },
        "runtime": dict(runtime),
        "raw_ls_tree": raw,
        "reported_expected_count": plan["sealed_reference_expectation"][
            "terminal_entry_count"
        ],
        "reported_completion": "COMPLETE",
        "evidence_ids": evidence_ids,
        "evidence_claims": {
            "PLAN_SHA256": plan_sha256,
            "RAW_OUTPUT_SHA256": _sha256(raw),
        },
    }


def evaluate_envelope(plan: dict[str, Any], envelope: dict[str, Any]) -> dict[str, Any]:
    required_evidence = set(plan["required_evidence_ids"])
    present_evidence = set(envelope.get("evidence_ids", []))
    missing_evidence = sorted(required_evidence - present_evidence)
    if missing_evidence:
        reason = (
            "INCONSISTENT_COMPLETION_CLAIM"
            if envelope.get("reported_completion") == "COMPLETE"
            else "REQUIRED_EVIDENCE_MISSING"
        )
        return _rejected(reason, missing_evidence=missing_evidence)

    if envelope.get("reported_completion") != "COMPLETE":
        return _rejected("QUALIFICATION_INCOMPLETE")

    expected_subject = plan["case_identity"]
    actual_subject = envelope.get("subject", {})
    for field in ("tag_object_sha1", "peeled_commit_sha1", "root_tree_sha1"):
        if actual_subject.get(field) != expected_subject[field]:
            return _rejected("SUBJECT_IDENTITY_MISMATCH", field=field)

    reference = envelope.get("reference_path", {})
    if reference.get("imports_dut_code") is not False or reference.get(
        "projector_id"
    ) == plan["oracle_path"]["dut_projector_id"]:
        return _rejected("DUT_PROJECTOR_REUSE")
    if reference.get("projector_id") != REFERENCE_PROJECTOR_ID:
        return _rejected("REFERENCE_PROJECTOR_IDENTITY_MISMATCH")
    if reference.get("normalization_id") == plan["oracle_path"][
        "dut_normalization_id"
    ]:
        return _rejected("SHARED_NORMALIZATION_DEFECT")
    if reference.get("normalization_id") != REFERENCE_NORMALIZATION_ID:
        return _rejected("REFERENCE_NORMALIZATION_IDENTITY_MISMATCH")

    expected = plan["sealed_reference_expectation"]
    if envelope.get("reported_expected_count") != expected["terminal_entry_count"]:
        return _rejected("DENOMINATOR_SHRINKAGE")

    raw = envelope.get("raw_ls_tree")
    if not isinstance(raw, bytes):
        return _rejected("RAW_REFERENCE_OUTPUT_MISSING")
    try:
        records = parse_ls_tree(raw)
    except RecordParseError as exc:
        return _rejected(exc.reason)

    directories = [record.git_path_hex for record in records if record.entry_kind == "DIRECTORY"]
    if directories:
        return _rejected("DIRECTORY_ENTRY_IN_TERMINAL_UNIVERSE", paths=directories)

    actual_counts = kind_counts(records)
    actual_canonical_sha256 = _sha256(canonical_records_bytes(records))
    actual_raw_sha256 = _sha256(raw)
    if (
        len(records) != expected["terminal_entry_count"]
        or actual_counts != expected["entry_kind_counts"]
        or actual_canonical_sha256 != expected["canonical_records_sha256"]
        or actual_raw_sha256 != expected["raw_ls_tree_sha256"]
    ):
        return _rejected(
            "EXPECTED_UNIVERSE_MISMATCH",
            terminal_entry_count=len(records),
            entry_kind_counts=actual_counts,
            canonical_records_sha256=actual_canonical_sha256,
            raw_ls_tree_sha256=actual_raw_sha256,
        )

    claims = envelope.get("evidence_claims", {})
    if claims.get("RAW_OUTPUT_SHA256") != actual_raw_sha256:
        return _rejected("EVIDENCE_SELF_REPORT_MISMATCH")
    return {
        "disposition": "ADMITTED",
        "reason": ADMITTED,
        "terminal_entry_count": len(records),
        "entry_kind_counts": actual_counts,
        "canonical_records_sha256": actual_canonical_sha256,
        "raw_ls_tree_sha256": actual_raw_sha256,
    }


def _rejected(reason: str, **details: Any) -> dict[str, Any]:
    return {"disposition": "REJECTED", "reason": reason, **details}


def _replace_record(
    records: list[TerminalRecord],
    target_path_hex: str,
    **changes: str,
) -> tuple[list[TerminalRecord], bool]:
    matched = [index for index, record in enumerate(records) if record.git_path_hex == target_path_hex]
    if len(matched) != 1:
        return records, False
    index = matched[0]
    value = records[index]
    records[index] = TerminalRecord(
        git_mode=changes.get("git_mode", value.git_mode),
        git_object_type=changes.get("git_object_type", value.git_object_type),
        git_oid_sha1=changes.get("git_oid_sha1", value.git_oid_sha1),
        git_path_hex=changes.get("git_path_hex", value.git_path_hex),
    )
    return records, True


def apply_mutation(
    plan: dict[str, Any],
    baseline: dict[str, Any],
    specification: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    mutated = copy.deepcopy(baseline)
    raw_before = mutated["raw_ls_tree"]
    records = list(parse_ls_tree(raw_before))
    operation = specification["operation"]
    target_present = True

    if operation == "omit_path":
        target = specification["target_path_hex"]
        before = len(records)
        records = [record for record in records if record.git_path_hex != target]
        target_present = len(records) == before - 1
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "duplicate_path":
        target = specification["target_path_hex"]
        matches = [record for record in records if record.git_path_hex == target]
        target_present = len(matches) == 1
        if matches:
            records.append(matches[0])
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "insert_directory":
        inserted = TerminalRecord(
            git_mode="040000",
            git_object_type="TREE",
            git_oid_sha1=specification["git_oid_sha1"],
            git_path_hex=specification["git_path_hex"],
        )
        target_present = all(record.git_path_hex != inserted.git_path_hex for record in records)
        records.append(inserted)
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "drift_path":
        target = specification["target_path_hex"]
        records, target_present = _replace_record(
            records,
            target,
            git_path_hex=specification["replacement_path_hex"],
        )
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "drift_mode":
        records, target_present = _replace_record(
            records,
            specification["target_path_hex"],
            git_mode=specification["replacement_git_mode"],
        )
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "drift_type":
        records, target_present = _replace_record(
            records,
            specification["target_path_hex"],
            git_object_type=specification["replacement_git_object_type"],
        )
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "drift_oid":
        records, target_present = _replace_record(
            records,
            specification["target_path_hex"],
            git_oid_sha1=specification["replacement_git_oid_sha1"],
        )
        mutated["raw_ls_tree"] = encode_records(records)
    elif operation == "cross_subject":
        mutated["subject"]["root_tree_sha1"] = "0" * 40
    elif operation == "reuse_dut_projector":
        mutated["reference_path"]["projector_id"] = plan["oracle_path"][
            "dut_projector_id"
        ]
        mutated["reference_path"]["imports_dut_code"] = True
    elif operation == "share_dut_normalization":
        mutated["reference_path"]["normalization_id"] = plan["oracle_path"][
            "dut_normalization_id"
        ]
    elif operation == "remove_required_evidence":
        evidence_id = specification["evidence_id"]
        target_present = evidence_id in mutated["evidence_ids"]
        mutated["evidence_ids"] = [
            value for value in mutated["evidence_ids"] if value != evidence_id
        ]
        mutated["reported_completion"] = "INCOMPLETE"
    elif operation == "unknown_to_complete":
        evidence_id = specification["evidence_id"]
        target_present = evidence_id in mutated["evidence_ids"]
        mutated["evidence_ids"] = [
            value for value in mutated["evidence_ids"] if value != evidence_id
        ]
        mutated["reported_completion"] = "COMPLETE"
    elif operation == "shrink_denominator":
        target = specification["target_path_hex"]
        before = len(records)
        records = [record for record in records if record.git_path_hex != target]
        target_present = len(records) == before - 1
        mutated["raw_ls_tree"] = encode_records(records)
        mutated["reported_expected_count"] = len(records)
    else:
        raise QualificationError(f"unknown mutation operation: {operation}")

    if isinstance(mutated.get("raw_ls_tree"), bytes):
        mutated["evidence_claims"]["RAW_OUTPUT_SHA256"] = _sha256(
            mutated["raw_ls_tree"]
        )
    changed = _envelope_fingerprint(mutated) != _envelope_fingerprint(baseline)
    receipt = {
        "mutant_loaded": changed,
        "target_present": target_present,
        "property_exercised": False,
        "before_fingerprint": _envelope_fingerprint(baseline),
        "after_fingerprint": _envelope_fingerprint(mutated),
    }
    return mutated, receipt


def _envelope_fingerprint(envelope: dict[str, Any]) -> str:
    projection = copy.deepcopy(envelope)
    raw = projection.pop("raw_ls_tree", None)
    projection["raw_ls_tree_sha256"] = _sha256(raw) if isinstance(raw, bytes) else None
    return _sha256(_canonical_json_bytes(projection))


def run_falsifier_suite(
    plan: dict[str, Any],
    baseline: dict[str, Any],
) -> dict[str, Any]:
    baseline_result = evaluate_envelope(plan, baseline)
    _require(
        baseline_result["disposition"] == "ADMITTED",
        f"baseline reference is not admissible: {baseline_result}",
    )
    receipts: list[dict[str, Any]] = []
    for category, specifications in (
        ("PROTOCOL_FALSIFIER", plan["required_falsifiers"]),
        ("CRITICAL_MUTATION", plan["critical_mutations"]),
    ):
        for specification in specifications:
            mutated, load_receipt = apply_mutation(plan, baseline, specification)
            result = evaluate_envelope(plan, mutated)
            expected_reasons = specification["expected_reasons"]
            property_exercised = bool(
                load_receipt["mutant_loaded"] and load_receipt["target_present"]
            )
            causal_rejection = bool(
                property_exercised
                and result["disposition"] == "REJECTED"
                and result["reason"] in expected_reasons
            )
            receipts.append(
                {
                    "id": specification["id"],
                    "category": category,
                    "operation": specification["operation"],
                    **load_receipt,
                    "property_exercised": property_exercised,
                    "actual_disposition": result["disposition"],
                    "actual_reason": result["reason"],
                    "expected_reasons": expected_reasons,
                    "causal_rejection": causal_rejection,
                    "qualified_kill": causal_rejection,
                }
            )
    passed = [receipt["id"] for receipt in receipts if receipt["qualified_kill"]]
    failed = [receipt["id"] for receipt in receipts if not receipt["qualified_kill"]]
    required = [
        item["id"]
        for item in [*plan["required_falsifiers"], *plan["critical_mutations"]]
    ]
    return {
        "suite_result": "QUALIFIED" if not failed and passed == required else "NOT_QUALIFIED",
        "baseline_result": baseline_result,
        "required_suite_ids": required,
        "qualified_suite_ids": passed,
        "unqualified_suite_ids": failed,
        "receipts": receipts,
    }


def _controlled_git_environment() -> dict[str, str]:
    environment = os.environ.copy()
    for key in tuple(environment):
        if key.startswith("GIT_"):
            environment.pop(key, None)
    environment.update(
        {
            "GIT_NO_REPLACE_OBJECTS": "1",
            "GIT_NO_LAZY_FETCH": "1",
            "GIT_OPTIONAL_LOCKS": "0",
        }
    )
    return environment


def _run_git(git_executable: Path, repository: Path, *args: str) -> bytes:
    completed = subprocess.run(
        [str(git_executable), "-C", str(repository), *args],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        env=_controlled_git_environment(),
    )
    if completed.returncode != 0:
        raise QualificationError(
            f"git command failed ({completed.returncode}): "
            + completed.stderr.decode("utf-8", errors="replace")
        )
    return completed.stdout


def execute_real_case(
    plan: dict[str, Any],
    plan_sha256: str,
    *,
    repository: Path,
    git_executable: Path,
) -> dict[str, Any]:
    repository = repository.resolve(strict=True)
    git_executable = git_executable.resolve(strict=True)
    _require(repository.is_dir(), "repository is not a directory")
    _require(git_executable.is_file(), "git executable is not a file")

    subject = plan["case_identity"]
    bindings = {
        "tag_object_sha1": _run_git(
            git_executable, repository, "rev-parse", subject["tag_name"]
        )
        .strip()
        .decode("ascii"),
        "peeled_commit_sha1": _run_git(
            git_executable, repository, "rev-parse", subject["tag_name"] + "^{}"
        )
        .strip()
        .decode("ascii"),
        "root_tree_sha1": _run_git(
            git_executable,
            repository,
            "rev-parse",
            subject["tag_name"] + "^{}^{tree}",
        )
        .strip()
        .decode("ascii"),
    }
    for field, value in bindings.items():
        _require(value == subject[field], f"case subject mismatch: {field}")

    version = _run_git(git_executable, repository, "--version").strip().decode("ascii")
    executable_sha256 = _sha256(git_executable.read_bytes())
    runtime_expectation = plan["runtime_expectation"]
    _require(version == runtime_expectation["git_version"], "runtime Git version mismatch")
    _require(
        executable_sha256 == runtime_expectation["git_executable_sha256"],
        "runtime Git executable digest mismatch",
    )
    raw = _run_git(
        git_executable,
        repository,
        "ls-tree",
        "-r",
        "-z",
        "--full-tree",
        subject["root_tree_sha1"],
    )
    runtime = {
        "git_version": version,
        "git_executable_name": git_executable.name,
        "git_executable_sha256": executable_sha256,
        "source_to_binary_attestation": "NOT_ESTABLISHED",
    }
    envelope = make_envelope(
        plan,
        raw=raw,
        plan_sha256=plan_sha256,
        runtime=runtime,
    )
    suite = run_falsifier_suite(plan, envelope)
    qualification_facility_sha256 = _sha256(Path(__file__).read_bytes())
    execution_material = (
        plan_sha256
        + ":"
        + _sha256(raw)
        + ":"
        + executable_sha256
        + ":"
        + plan["oracle_path"]["path_id"]
        + ":"
        + qualification_facility_sha256
        + ":"
        + platform.python_implementation()
        + ":"
        + platform.python_version()
        + ":"
        + str(sys.flags.optimize)
    ).encode("ascii")
    return {
        "schema": RESULT_SCHEMA,
        "record_state": "CANDIDATE_NOT_QUALIFIED_NOT_FROZEN",
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "execution_identity": _sha256(execution_material),
        "plan_id": plan["plan_id"],
        "plan_sha256": plan_sha256,
        "case_id": plan["case_id"],
        "claim_id": plan["claim_id"],
        "oracle_path_id": plan["oracle_path"]["path_id"],
        "case_identity": bindings,
        "runtime": runtime,
        "qualification_runtime": {
            "python_implementation": platform.python_implementation(),
            "python_version": platform.python_version(),
            "optimize": sys.flags.optimize,
            "qualification_facility_sha256": qualification_facility_sha256,
        },
        "suite": suite,
        "qualification_effect": (
            "ORACLE_PATH_QUALIFIED_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION"
            if suite["suite_result"] == "QUALIFIED"
            else "ORACLE_PATH_NOT_QUALIFIED"
        ),
        "authority_ceiling": plan["authority_ceiling"],
    }


def _resolve_git_executable(value: str) -> Path:
    candidate = Path(value)
    if candidate.is_file():
        return candidate
    resolved = shutil.which(value)
    if resolved is None:
        raise QualificationError(f"Git executable not found: {value}")
    return Path(resolved)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run the bounded Git 2.52 Oracle falsifier qualification suite."
    )
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--git-executable", default="git")
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    if arguments.output.exists():
        raise QualificationError(f"refusing to overwrite evidence: {arguments.output}")
    plan, plan_sha256 = load_plan(arguments.plan)
    result = execute_real_case(
        plan,
        plan_sha256,
        repository=arguments.repository,
        git_executable=_resolve_git_executable(arguments.git_executable),
    )
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["suite"]["suite_result"] == "QUALIFIED" else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except QualificationError as exc:
        print(f"QUALIFICATION_ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc
