from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

from veritrail.acceptance_evaluation import evaluate_acceptance
from veritrail_github.handoff import import_verified_handoff_evidence
from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff_contracts import handoff_manifest_digest


ASSET_ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ASSET_ROOT / "source.json").read_bytes())
ROOT = ASSET_ROOT / "observations"
WORKTREE = Path(CONFIG["worktree"])
SHA = CONFIG["merge"]
BASE_SHA = CONFIG["base"]
CONTRACT_HEAD = CONFIG["head"]
TREE = CONFIG["tree"]
KIND = "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_FREEZE_REQUALIFICATION_READBACK"
SUMMARY = "r1-language-support-parse-gate-projection-implementation-freeze-requalification-readback-summary.json"
MANIFEST = "r1-language-support-parse-gate-projection-implementation-freeze-requalification-readback-manifest.json"
TARGETS = (
    ("README", "readme", "r1-lspg-impl-requal-readme", "README.md", "main@df7f3d5a190d317a47c0fc1fb9405419e6b76828"),
    ("DOCUMENT_212", "doc212", "r1-lspg-impl-requal-doc212", "docs/212-r1-language-support-eligible-operation-projection-implementation-freeze-requalification.md", "R1 Language Support eligible operation projection / same-attempt gate 实现冻结重新资格化发布"),
    ("MILESTONES", "milestones-3", "r1-lspg-impl-requal-milestones-3", "docs/milestones.md", "R1 Language Support eligible operation projection / same-attempt gate 实现冻结重新资格化发布（条件状态）"),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/212-r1-language-support-eligible-operation-projection-implementation-freeze-requalification.md",
    "docs/milestones.md",
)
ASSET_FILES = (
    "veritrail-0.13.0-py3-none-any.whl",
    "veritrail_github_evidence-0.1.0-py3-none-any.whl",
    "run_readback.py",
    "verify_readbacks.py",
    "check_public_bytes.py",
    "prepare_environment_evidence.py",
    "prepare_lspg_impl_requalification_readback.py",
    "record_formal_observation_history.py",
    "formal-observation-history.json",
    "formal-observation-milestones-001-error.txt",
    "formal-observation-milestones-002-error.txt",
    "source.json",
    "api-preflight.json",
    "setup-history.json",
    "public-bytes-check.json",
    "installed-environment.json",
    f"ci-{CONFIG['pr_ci']}.json",
    f"ci-{CONFIG['main_ci']}.json",
    f"ci-{CONFIG['browser_ci']}.json",
)

def require(condition: object, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_bytes())
    require(isinstance(value, dict), f"{path} is not a JSON object")
    return value


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(WORKTREE), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )
    return result.stdout.strip()


def blob_sha1(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def verify_target(
    label: str,
    directory: str,
    plan_id: str,
    repository_path: str,
    marker: str,
) -> tuple[dict[str, Any], bytes]:
    root = ROOT / directory
    raw = (root / SUMMARY).read_bytes()
    summary = json.loads(raw)
    require(raw == canonical_json_bytes(summary) + b"\n", f"{label} summary is not canonical")

    plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
    report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
    api = read_json(root / "github-api.json")
    render = read_json(root / "github-public-render.json")
    handoff = read_json(root / "github-evidence-handoff.json")
    verify_sealed_acceptance_plan(plan)

    require(plan["plan_id"] == plan_id, f"{label} Plan identity drifted")
    require(summary["plan_id"] == plan_id, f"{label} summary Plan identity drifted")
    require(plan["seal"]["digest"] == summary["plan_digest"], f"{label} Plan digest drifted")
    require(sha256_json(api) == summary["api_evidence_sha256"], f"{label} API digest drifted")
    require(sha256_json(render) == summary["render_evidence_sha256"], f"{label} Render digest drifted")
    require(sha256_json(report) == summary["report_sha256"], f"{label} report digest drifted")
    require(handoff_manifest_digest(handoff) == summary["handoff_digest"], f"{label} handoff digest drifted")
    recomputed = evaluate_acceptance(plan, list(import_verified_handoff_evidence(root / "github-evidence-handoff.json")), report["execution_status"])
    for key, value in recomputed.items():
        require(value == report[key], f"{label} Core recomputation drifted: {key}")
    require(report["acceptance_id"] == plan_id, f"{label} report identity drifted")
    require(report["verdict"] == "PASS", f"{label} report is not PASS")
    require(report["execution_status"] == "COMPLETED", f"{label} execution is not complete")
    require(report["missing_evidence"] == [], f"{label} retains missing Evidence")
    require(all(item["status"] == "PASS" for item in report["rule_results"]), f"{label} retains a non-PASS rule")

    require(summary["acceptance_kind"] == KIND, f"{label} acceptance kind drifted")
    require(summary["boundary"] == "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT", f"{label} boundary drifted")
    require(summary["target_label"] == label, f"{label} label drifted")
    require(summary["target_commit_sha"] == SHA, f"{label} exact SHA drifted")
    require(summary["repository_path"] == repository_path, f"{label} path drifted")
    require(summary["literal_marker"] == marker, f"{label} marker drifted")
    require(summary["marker_occurrences"] == 1, f"{label} marker is absent or non-unique")
    require(summary["viewport_profile"] == "DESKTOP_1365X768", f"{label} viewport drifted")
    require(summary["top_level_http_status"] == 200, f"{label} HTTP status drifted")
    require(summary["requested_equals_final"] is True, f"{label} requested/final URL drifted")
    require(summary["samples_stable"] is True, f"{label} samples are unstable")
    require(summary["api_coverage"] == summary["render_coverage"] == "COMPLETE", f"{label} coverage is not complete")
    require(
        all(summary[key] == 0 for key in ("active_streams", "cleanup_errors", "coverage_reasons", "conflicts")),
        f"{label} retains an observation defect",
    )
    require(summary["verdict"] == "PASS", f"{label} summary is not PASS")
    require(
        summary["installed_versions"]
        == {"veritrail": "0.13.0", "veritrail-github-evidence": "0.1.0"},
        f"{label} installed versions drifted",
    )

    api_observation = api["metadata"]["veritrail_observation"]
    render_observation = render["metadata"]["veritrail_observation"]
    api_collection = api["metadata"]["github_collection"]
    render_collection = render["metadata"]["github_public_render_collection"]
    navigation = render["facts"]["navigation"]
    window = render["facts"]["content"]["window"]
    body = render_collection["response_body_observation"]
    exact_path = f"/NoctilumeDev/VeriTrail/blob/{SHA}/{repository_path}"

    require(api_collection["access_mode"] == "ANONYMOUS", f"{label} API was not anonymous")
    require(api_collection["visibility"] == "PUBLIC", f"{label} API visibility drifted")
    require(api_collection["errors"] == [], f"{label} API retains errors")
    require(
        all(probe["http_status"] == 200 and probe["outcome"] == "SUCCESS" for probe in api_collection["probes"]),
        f"{label} API retains an unsuccessful probe",
    )
    require(api["facts"]["commit"]["sha"] == SHA, f"{label} API commit drifted")
    require(api["facts"]["conflicts"] == [], f"{label} API retains conflicts")
    require(render_collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT", f"{label} Render was not fresh anonymous")
    require(render_collection["errors"] == [], f"{label} Render retains errors")
    require(render_collection["coverage_reasons"] == [], f"{label} Render retains coverage reasons")
    require(render_collection["cleanup_errors"] == [], f"{label} Render retains cleanup errors")
    require(render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, f"{label} Render commit drifted")
    require(navigation["requested_url"]["path"] == exact_path, f"{label} requested URL drifted")
    require(navigation["final_url"]["path"] == exact_path, f"{label} final URL drifted")
    require(render["facts"]["conflicts"] == [], f"{label} Render retains conflicts")
    require(
        render["facts"]["content"]["scope"]
        == {"observed_count": 1, "profile": "GITHUB_MARKDOWN_FILE", "usable": True},
        f"{label} scope drifted",
    )
    require(
        len(window["sample_digests"]) == 3
        and len(set(window["sample_digests"])) == 1
        and window["truncations"] == [],
        f"{label} samples drifted",
    )
    require(
        window["stable_facts"]["literal_markers"]
        == [{"literal": marker, "rendered_text_occurrences": 1}],
        f"{label} marker observation drifted",
    )
    require(body["failure"] is None, f"{label} response-body observation failed")
    require(body["active_streams"] == 0, f"{label} retains active streams")
    require(body["delivered_response_body_bytes"] == body["total_response_body_bytes"], f"{label} response byte accounting drifted")
    require(
        api_observation["plan_digest"]
        == render_observation["plan_digest"]
        == summary["plan_digest"],
        f"{label} Plan binding drifted",
    )
    require(
        api_observation["collection_session_id"]
        == render_observation["collection_session_id"]
        == summary["collection_session_id"],
        f"{label} session binding drifted",
    )
    require(api_observation["coverage"] == render_observation["coverage"] == "COMPLETE", f"{label} Evidence coverage drifted")

    return (
        {
            "label": label,
            "repository_path": repository_path,
            "literal_marker": marker,
            "plan_id": plan_id,
            "collection_session_id": summary["collection_session_id"],
            "plan_digest": summary["plan_digest"],
            "handoff_digest": summary["handoff_digest"],
            "api_evidence_sha256": summary["api_evidence_sha256"],
            "render_evidence_sha256": summary["render_evidence_sha256"],
            "report_sha256": summary["report_sha256"],
            "summary_sha256_bytes": hashlib.sha256(raw).hexdigest(),
            "api_facts_digest": api_observation["facts_digest"],
            "render_facts_digest": render_observation["facts_digest"],
            "sample_digests": window["sample_digests"],
            "verdict": "PASS",
        },
        raw,
    )


def main() -> int:
    for run_id, expected_sha, jobs in (
        (CONFIG["pr_ci"], CONTRACT_HEAD, 11),
        (CONFIG["main_ci"], SHA, 11),
        (CONFIG["browser_ci"], SHA, 1),
    ):
        ci = read_json(ASSET_ROOT / f"ci-{run_id}.json")
        require(ci["databaseId"] == run_id and ci["headSha"] == expected_sha, "CI source identity drifted")
        require(ci["attempt"] == 1 and ci["status"] == "completed" and ci["conclusion"] == "success", "CI not original successful observation")
        require(len(ci["jobs"]) == jobs and all(job["conclusion"] == "success" for job in ci["jobs"]), "CI jobs not successful")

    formal_history = read_json(ASSET_ROOT / "formal-observation-history.json")
    require(formal_history["schema_version"] == "0.1", "formal observation history schema drifted")
    expected_failed = (
        ("FORMAL-MILESTONES-001", "milestones", "r1-lspg-impl-requal-milestones"),
        ("FORMAL-MILESTONES-002", "milestones-2", "r1-lspg-impl-requal-milestones-2"),
    )
    require(len(formal_history["observations"]) == len(expected_failed), "formal observation history scope drifted")
    failed_sessions: set[str] = set()
    failed_plan_ids: set[str] = set()
    failed_plan_digests: set[str] = set()
    for failed, (identity, directory, plan_id) in zip(formal_history["observations"], expected_failed, strict=True):
        require(
            failed["id"] == identity
            and failed["plan_id"] == plan_id
            and failed["classification"] == "POST_OBSERVATION_SUMMARY_PATH_LIMIT_ERROR"
            and failed["qualification_result"] == "ERROR"
            and failed["result"] == "ERROR"
            and failed["formal_plan_created"] is True
            and failed["formal_session_created"] is True
            and failed["product_observation"] is True
            and failed["summary_created"] is False
            and failed["target_commit_sha"] == SHA
            and failed["target_label"] == "MILESTONES",
            "formal failed observation identity drifted",
        )
        failed_root = ROOT / directory
        failed_plan = read_json(ROOT / "sealed-input-plans" / f"{directory}.json")
        failed_report = read_json(failed_root / "acceptance-bundle" / "acceptance-report.json")
        failed_render = read_json(failed_root / "github-public-render.json")
        require(failed_plan["plan_id"] == failed["plan_id"], "failed Plan identity drifted")
        require(failed_plan["seal"]["digest"] == failed["plan_digest"], "failed Plan digest drifted")
        require(
            failed_render["metadata"]["veritrail_observation"]["collection_session_id"]
            == failed["session_id"],
            "failed session identity drifted",
        )
        require(
            failed_report["verdict"] == failed["core_report_verdict"] == "PASS"
            and failed_report["execution_status"] == failed["core_execution_status"] == "COMPLETED",
            "failed observation Core result drifted",
        )
        require(not (failed_root / SUMMARY).exists(), "failed observation unexpectedly gained a final summary")
        failed_log = (ASSET_ROOT / failed["error_log"]).read_bytes()
        require(
            hashlib.sha256(failed_log).hexdigest() == failed["error_log_sha256"],
            "failed observation error log drifted",
        )
        require(failed["session_id"] not in failed_sessions, "failed session identity was reused")
        require(failed["plan_id"] not in failed_plan_ids, "failed Plan identity was reused")
        require(failed["plan_digest"] not in failed_plan_digests, "failed Plan digest was reused")
        failed_sessions.add(failed["session_id"])
        failed_plan_ids.add(failed["plan_id"])
        failed_plan_digests.add(failed["plan_digest"])
    require(git("rev-parse", "HEAD") == SHA, "worktree SHA drifted")
    require(git("status", "--porcelain") == "", "worktree is not clean")
    require(
        git("rev-list", "--parents", "-n", "1", "HEAD").split()
        == [SHA, BASE_SHA, CONTRACT_HEAD],
        "implementation-freeze requalification merge ancestry drifted",
    )
    require(git("rev-parse", "HEAD^{tree}") == TREE, "implementation-freeze requalification merge tree drifted")
    require(git("rev-parse", f"{CONTRACT_HEAD}^{{tree}}") == TREE, "implementation-freeze requalification head tree drifted")
    require(
        git("diff", "--name-only", f"{BASE_SHA}..HEAD").splitlines()
        == list(PRESENTATION_FILES),
        "implementation-freeze requalification changed-file scope drifted",
    )
    require(
        git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.dot")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.dot")
        and git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.svg")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.svg"),
        "architecture assets changed without a topology claim",
    )

    rows: list[dict[str, Any]] = []
    sessions: set[str] = set()
    plan_ids: set[str] = set()
    plan_digests: set[str] = set()
    for target in TARGETS:
        row, _ = verify_target(*target)
        require(row["collection_session_id"] not in failed_sessions, f"{target[0]} reused a failed session")
        require(row["plan_id"] not in failed_plan_ids, f"{target[0]} reused a failed Plan id")
        require(row["plan_digest"] not in failed_plan_digests, f"{target[0]} reused a failed Plan digest")
        require(row["collection_session_id"] not in sessions, f"{target[0]} session was reused")
        require(row["plan_id"] not in plan_ids, f"{target[0]} Plan id was reused")
        require(row["plan_digest"] not in plan_digests, f"{target[0]} Plan digest was reused")
        sessions.add(row["collection_session_id"])
        plan_ids.add(row["plan_id"])
        plan_digests.add(row["plan_digest"])
        rows.append(row)

    expected_wheels = {
        "veritrail-0.13.0-py3-none-any.whl": "95cb00c08fa4a29c21c798c7ca5a8200bb83f71cd11b31b1dea01c19ec5a8a04",
        "veritrail_github_evidence-0.1.0-py3-none-any.whl": "dcb788ec00eaf29c76e7b4a61d039a85e5fee0497703f8b97e4535ecf5a54caf",
    }
    asset_rows = []
    for name in ASSET_FILES:
        data = (ASSET_ROOT / name).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if name in expected_wheels:
            require(digest == expected_wheels[name], f"{name} identity drifted")
        asset_rows.append({"name": name, "bytes": len(data), "sha256": digest})

    file_rows = []
    for relative in PRESENTATION_FILES:
        data = (WORKTREE / relative).read_bytes()
        actual_blob = blob_sha1(data)
        require(actual_blob == git("rev-parse", f"HEAD:{relative}"), f"{relative} bytes drifted")
        file_rows.append(
            {
                "path": relative,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "git_blob_sha1": actual_blob,
            }
        )

    for target in TARGETS:
        retained = read_json(ROOT / "sealed-input-plans" / (target[1] + ".json"))
        bundled = read_json(ROOT / target[1] / "acceptance-bundle" / "sealed-acceptance-plan.json")
        require(retained == bundled, "Plan saved before observation differs from consumed Plan")
    raw_rows = read_json(ASSET_ROOT / "public-bytes-check.json")
    require(raw_rows["target_commit_sha"] == SHA, "raw-source SHA drifted")
    require(len(raw_rows["files"]) == len(PRESENTATION_FILES), "raw-source scope drifted")
    for row in raw_rows["files"]:
        require(row["path"] in PRESENTATION_FILES, "unexpected raw-source path")
        data = (ASSET_ROOT / "public-bytes" / row["path"]).read_bytes()
        require(hashlib.sha256(data).hexdigest() == row["sha256"], "raw-source bytes drifted")
        require(blob_sha1(data) == git("rev-parse", f"{SHA}:{row['path']}"), "public-source bytes differ from exact Git blob")

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_FREEZE_REQUALIFICATION_READBACK",
        "boundary": "ANONYMOUS_EXACT_SHA_INSTALLED_PRODUCT",
        "parse_gate_projection_implementation_freeze_requalification": {
            "pull_request": CONFIG["pull_request"],
            "base": BASE_SHA,
            "head": CONTRACT_HEAD,
            "merge": SHA,
            "tree": TREE,
            "qualifying_public_ci": {
                "run_id": CONFIG["pr_ci"],
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_public_ci": {
                "run_id": CONFIG["main_ci"],
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_browser_smoke": {
                "run_id": CONFIG["browser_ci"],
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "formal_observation_history": formal_history,
        "readbacks": rows,
        "public_source_bytes": raw_rows,
        "core_reports_independently_recomputed": True,
        "presentation_files": file_rows,
        "assets": asset_rows,
        "architecture_assets_unchanged": True,
        "result": "PASS",
    }
    raw = canonical_json_bytes(manifest) + b"\n"
    output = ROOT / MANIFEST
    output.write_bytes(raw)
    result = {
        "manifest_path": str(output),
        "sha256_json": sha256_json(manifest),
        "sha256_bytes": hashlib.sha256(raw).hexdigest(),
        "readbacks": len(rows),
        "result": "PASS",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
