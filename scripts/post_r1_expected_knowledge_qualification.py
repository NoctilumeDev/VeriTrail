from __future__ import annotations

import argparse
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


CONTRACT_SCHEMA = "veritrail/post-r1-expected-knowledge-contract/0.1"
RESULT_SCHEMA = "veritrail/post-r1-expected-universe-qualification/0.1"
RECORDS_SCHEMA = "veritrail/post-r1-expected-terminal-records/0.1"
REFERENCE_PROJECTOR_ID = "git-ls-tree-r-z-full-tree/0.1"
REFERENCE_NORMALIZATION_ID = "post-r1-ls-tree-terminal-records/0.1"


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


def _pretty_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=True, indent=2) + "\n").encode("ascii")


def load_contract(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    value = json.loads(raw)
    _require(isinstance(value, dict), "expected-knowledge contract must be an object")
    _require(value.get("schema") == CONTRACT_SCHEMA, "unexpected contract schema")
    _require(value.get("contract_state") == "SEALED_FOR_QUALIFICATION", "contract is not sealed")
    validate_contract(value)
    return value, _sha256(raw)


def validate_contract(contract: dict[str, Any]) -> None:
    construction = contract.get("construction", {})
    _require(
        construction.get("case_id") == "CASE-GIT-2520-ROOT-TERMINAL-INVENTORY-001",
        "unexpected case identity",
    )
    _require(
        construction.get("claim_id") == "INTEGRITY-SNAPSHOT-INVENTORY-001",
        "unexpected claim identity",
    )
    _require(
        construction.get("oracle_path_id") == "ORACLE-PATH-GIT2520-LS-TREE-001",
        "unexpected oracle path identity",
    )
    protocol = contract.get("construction_protocol", {})
    _require(protocol.get("reference_projector_id") == REFERENCE_PROJECTOR_ID, "projector drift")
    _require(
        protocol.get("reference_normalization_id") == REFERENCE_NORMALIZATION_ID,
        "normalization drift",
    )
    _require(protocol.get("imports_dut_code") is False, "DUT import is forbidden")
    expected = contract.get("sealed_expected_universe", {})
    _require(expected.get("terminal_entry_count") == 4682, "unexpected expected count")
    _require(
        expected.get("raw_ls_tree_sha256")
        == "545f7ec8186243915d027c2bcfe7b3991ccfc076df90d982bce2b419fad94a61",
        "unexpected raw reference digest",
    )
    _require(
        expected.get("canonical_records_sha256")
        == "427931a8ab7b5bc4b853c79c2afc4b38a28c934fba17ad3397b7bd818d121a71",
        "unexpected canonical records digest",
    )
    falsifier = contract.get("oracle_qualification_boundary", {}).get(
        "qualified_falsifier_suite", {}
    )
    _require(falsifier.get("required_items") == 18, "falsifier denominator drift")
    _require(falsifier.get("qualified_items") == 18, "falsifier qualification incomplete")
    ceiling = contract.get("authority_ceiling")
    _require(isinstance(ceiling, list) and "NO_DUT_CONFORMS_OR_BREACH" in ceiling, "authority ceiling missing")
    _require("NO_COVERAGE_OBLIGATION_OR_D_E" in ceiling, "coverage ceiling missing")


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


def canonical_records_bytes(records: tuple[TerminalRecord, ...]) -> bytes:
    return _canonical_json_bytes([record.document() for record in records])


def kind_counts(records: tuple[TerminalRecord, ...]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for record in records:
        counts[record.entry_kind] = counts.get(record.entry_kind, 0) + 1
    return dict(sorted(counts.items()))


def _run(command: list[str], *, cwd: Path) -> bytes:
    result = subprocess.run(command, cwd=cwd, capture_output=True, check=False)
    if result.returncode != 0:
        stderr = result.stderr.decode("utf-8", errors="replace")
        raise QualificationError(f"command failed ({result.returncode}): {command!r}: {stderr}")
    return result.stdout


def _git_text(git_executable: str, repository: Path, *arguments: str) -> str:
    raw = _run([git_executable, *arguments], cwd=repository)
    return raw.decode("ascii").strip()


def verify_upstream_bindings(contract: dict[str, Any], repository: Path) -> list[dict[str, str]]:
    exact_base = contract["construction"]["exact_base"]
    observed: list[dict[str, str]] = []
    for name, binding in contract["upstream_qualified_inputs"].items():
        path = binding["path"]
        blob = _git_text("git", repository, "rev-parse", f"{exact_base}:{path}")
        raw = _run(["git", "show", f"{exact_base}:{path}"], cwd=repository)
        digest = _sha256(raw)
        _require(blob == binding["git_blob_sha1"], f"upstream blob mismatch: {name}")
        _require(digest == binding["sha256"], f"upstream digest mismatch: {name}")
        observed.append({"name": name, "path": path, "git_blob_sha1": blob, "sha256": digest})
    return observed


def qualify_expected_universe(
    contract: dict[str, Any],
    *,
    contract_sha256: str,
    veritrail_repository: Path,
    case_repository: Path,
    git_executable: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    upstream = verify_upstream_bindings(contract, veritrail_repository)
    subject = contract["case_identity"]
    tag_object = _git_text(git_executable, case_repository, "rev-parse", f"{subject['tag_name']}^{{tag}}")
    peeled_commit = _git_text(git_executable, case_repository, "rev-parse", f"{subject['tag_name']}^{{}}")
    root_tree = _git_text(git_executable, case_repository, "rev-parse", f"{peeled_commit}^{{tree}}")
    _require(tag_object == subject["tag_object_sha1"], "tag object mismatch")
    _require(peeled_commit == subject["peeled_commit_sha1"], "peeled commit mismatch")
    _require(root_tree == subject["root_tree_sha1"], "root tree mismatch")

    executable = shutil.which(git_executable)
    _require(executable is not None, "git executable not found")
    executable_path = Path(executable).resolve()
    executable_sha256 = _sha256(executable_path.read_bytes())
    git_version = _git_text(git_executable, case_repository, "--version")
    runtime_expected = contract["construction_protocol"]["runtime_expectation"]
    _require(git_version == runtime_expected["git_version"], "git version mismatch")
    _require(executable_sha256 == runtime_expected["git_executable_sha256"], "git executable mismatch")

    raw = _run(
        [git_executable, "ls-tree", "-r", "-z", "--full-tree", root_tree],
        cwd=case_repository,
    )
    records = parse_ls_tree(raw)
    canonical = canonical_records_bytes(records)
    expected = contract["sealed_expected_universe"]
    actual_counts = kind_counts(records)
    _require(len(records) == expected["terminal_entry_count"], "terminal count mismatch")
    _require(actual_counts == expected["entry_kind_counts"], "entry-kind counts mismatch")
    _require(not any(record.entry_kind == "DIRECTORY" for record in records), "directory leaked into terminal universe")
    _require(_sha256(raw) == expected["raw_ls_tree_sha256"], "raw expected-universe digest mismatch")
    _require(
        _sha256(canonical) == expected["canonical_records_sha256"],
        "canonical expected-universe digest mismatch",
    )

    documents = [record.document() for record in records]
    by_path = {record["git_path_hex"]: record for record in documents}
    for selected in expected["selected_records"].values():
        _require(by_path.get(selected["git_path_hex"]) == {"entry_kind": {
            "100644": "REGULAR_BLOB",
            "100755": "EXECUTABLE_BLOB",
            "120000": "SYMLINK_BLOB",
            "160000": "GITLINK",
        }[selected["git_mode"]], **selected}, "selected expected record mismatch")

    identity_basis = {
        "contract_sha256": contract_sha256,
        "case_id": contract["construction"]["case_id"],
        "claim_id": contract["construction"]["claim_id"],
        "oracle_path_id": contract["construction"]["oracle_path_id"],
        "root_tree_sha1": root_tree,
        "terminal_entry_count": len(records),
        "raw_ls_tree_sha256": _sha256(raw),
        "canonical_records_sha256": _sha256(canonical),
    }
    expected_universe_identity = _sha256(_canonical_json_bytes(identity_basis))
    records_artifact = {
        "schema": RECORDS_SCHEMA,
        "expected_universe_identity": expected_universe_identity,
        "contract_sha256": contract_sha256,
        "case_id": contract["construction"]["case_id"],
        "claim_id": contract["construction"]["claim_id"],
        "root_tree_sha1": root_tree,
        "records": documents,
    }
    records_bytes = _pretty_json_bytes(records_artifact)
    observed_at = datetime.now(timezone.utc).astimezone().isoformat()
    runtime = {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "python_optimized": not __debug__,
        "python_executable_sha256": _sha256(Path(sys.executable).read_bytes()),
        "git_version": git_version,
        "git_executable_sha256": executable_sha256,
    }
    execution_identity = _sha256(
        _canonical_json_bytes(
            {
                "expected_universe_identity": expected_universe_identity,
                "runtime": runtime,
                "observed_at": observed_at,
                "pid": os.getpid(),
            }
        )
    )
    result = {
        "schema": RESULT_SCHEMA,
        "record_id": "POST_R1_EXPECTED_UNIVERSE_QUALIFICATION_GIT2520_ROOT_TERMINAL_INVENTORY_0_1",
        "record_state": "CANDIDATE_NOT_QUALIFIED_NOT_FROZEN",
        "construction": dict(contract["construction"]),
        "contract": {
            "contract_id": contract["contract_id"],
            "contract_sha256": contract_sha256,
        },
        "execution": {
            "observed_at": observed_at,
            "execution_identity": execution_identity,
            "runtime": runtime,
        },
        "upstream_bindings": upstream,
        "source_binding": {
            "tag_object_sha1": tag_object,
            "peeled_commit_sha1": peeled_commit,
            "root_tree_sha1": root_tree,
        },
        "expected_universe": {
            "expected_universe_identity": expected_universe_identity,
            "terminal_entry_count": len(records),
            "entry_kind_counts": actual_counts,
            "raw_ls_tree_sha256": _sha256(raw),
            "canonical_records_sha256": _sha256(canonical),
            "records_artifact_sha256": _sha256(records_bytes),
            "records_artifact_bytes": len(records_bytes),
        },
        "qualification_result": {
            "status": "BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION_QUALIFIED",
            "oracle_qualification": "QUALIFIED_FOR_THIS_X_K_EXPECTED_UNIVERSE_ONLY",
            "expected_knowledge_contract_qualified": True,
            "expected_universe_qualified": True,
            "future_dut_result_admitted": False,
            "coverage_obligations_created": False,
            "dut_attack_executed": False,
        },
        "unresolved_assumptions": list(
            contract["oracle_qualification_boundary"]["unresolved_assumptions"]
        ),
        "authority_ceiling": list(contract["authority_ceiling"]),
    }
    result["semantic_projection_sha256"] = _sha256(
        _canonical_json_bytes(
            {
                "construction": result["construction"],
                "contract": result["contract"],
                "source_binding": result["source_binding"],
                "expected_universe": result["expected_universe"],
                "qualification_result": result["qualification_result"],
                "unresolved_assumptions": result["unresolved_assumptions"],
                "authority_ceiling": result["authority_ceiling"],
            }
        )
    )
    return result, records_artifact


def main() -> int:
    parser = argparse.ArgumentParser(description="Qualify one bounded expected-knowledge contract")
    parser.add_argument("--contract", type=Path, required=True)
    parser.add_argument("--veritrail-repository", type=Path, required=True)
    parser.add_argument("--case-repository", type=Path, required=True)
    parser.add_argument("--git-executable", default="git")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--records-output", type=Path, required=True)
    arguments = parser.parse_args()
    if arguments.output.exists() or arguments.records_output.exists():
        raise QualificationError("refusing to overwrite qualification evidence")
    contract, contract_sha256 = load_contract(arguments.contract)
    result, records = qualify_expected_universe(
        contract,
        contract_sha256=contract_sha256,
        veritrail_repository=arguments.veritrail_repository.resolve(),
        case_repository=arguments.case_repository.resolve(),
        git_executable=arguments.git_executable,
    )
    arguments.records_output.parent.mkdir(parents=True, exist_ok=True)
    records_bytes = _pretty_json_bytes(records)
    arguments.records_output.write_bytes(records_bytes)
    _require(
        result["expected_universe"]["records_artifact_sha256"] == _sha256(records_bytes),
        "records artifact changed before write",
    )
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_bytes(_pretty_json_bytes(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
