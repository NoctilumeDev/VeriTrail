from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff_contracts import handoff_manifest_digest


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-review-slice-contract-freeze-readback-output-85ea4be"
)
WORKTREE = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-review-slice-contract-freeze-readback-85ea4be"
)
ASSET_ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-review-slice-contract-freeze-readback-assets-85ea4be"
)

SHA = "85ea4becee2ff7ae37747bb0771d46e91e6f80f4"
BASE_SHA = "adbf2e50ee4cadb2b94e2b79e297c60f1c40a28b"
PUBLICATION_HEAD = "49b93da0d32613c0215a5a8dd8c1fee472111ee1"
TREE = "224352c03609f6469c1df5a20cd8981dec36c194"
KIND = "R1_REVIEW_SLICE_INPUT_OBLIGATION_CONTRACT_FREEZE_PAIRED_READBACK"
SUMMARY = "r1-review-slice-input-obligation-contract-freeze-paired-readback-summary.json"
MANIFEST = "r1-review-slice-input-obligation-contract-freeze-readback-manifest.json"

TARGETS = (
    (
        "README",
        "readme-2",
        "r1-slice-input-contract-freeze-readback-readme-2",
        "README.md",
        "R1_REVIEW_SLICE_INPUT_OBLIGATION_CLOSURE_CONTRACT_FROZEN",
    ),
    (
        "DOCUMENT_190",
        "doc190",
        "r1-slice-input-contract-freeze-readback-doc190",
        "docs/190-r1-review-slice-input-obligation-closure-contract-freeze-publication.md",
        "R1 ReviewSlice Input / Obligation Closure 合同冻结发布",
    ),
    (
        "MILESTONES",
        "milestones",
        "r1-slice-input-contract-freeze-readback-milestones",
        "docs/milestones.md",
        "R1_REVIEW_SLICE_INPUT_OBLIGATION_CLOSURE_CONTRACT_FROZEN",
    ),
)

PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/189-r1-review-slice-admitted-graph-input-and-obligation-closure-contract.md",
    "docs/190-r1-review-slice-input-obligation-closure-contract-freeze-publication.md",
    "docs/milestones.md",
)

ASSET_FILES = (
    "veritrail-0.13.0-py3-none-any.whl",
    "veritrail_github_evidence-0.1.0-py3-none-any.whl",
    "run_r1_review_slice_input_obligation_contract_freeze_readback.py",
    "run_r1_review_slice_contract_freeze_render_diagnostic.py",
    "verify_r1_review_slice_input_obligation_contract_freeze_readbacks.py",
)

FIRST_FORMAL_FAILURE_DIRECTORY = "readme"
FIRST_FORMAL_FAILURE_SESSION = "github-paired-7e33a250d0bc4cc2a5ff0cb1f92d53d7"
FIRST_FORMAL_FAILURE_PLAN_DIGEST = "93e6add05dfa393732e8e87bd88e9832286cecfcc021b75b49299ee09bc66f15"
DIAGNOSTIC_DIRECTORY = "diagnostic-readme-render"
DIAGNOSTIC_PLAN_ID = "r1-review-slice-contract-freeze-render-diagnostic-readme"
DIAGNOSTIC_SESSION = "github-render-732cc86340864a02a76f2cdeb34e4704"
DIAGNOSTIC_SUMMARY = "r1-review-slice-input-obligation-contract-freeze-render-diagnostic-summary.json"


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


def read_canonical_json(path: Path) -> tuple[dict[str, Any], bytes]:
    raw = path.read_bytes()
    value = json.loads(raw)
    require(isinstance(value, dict), f"{path} is not a JSON object")
    require(raw == canonical_json_bytes(value) + b"\n", f"{path} is not canonical")
    return value, raw


def verify_first_formal_failure() -> dict[str, Any]:
    root = ROOT / FIRST_FORMAL_FAILURE_DIRECTORY
    require(
        sorted(path.name for path in root.iterdir()) == ["github-api.json", "github-public-render.json"],
        "first formal README failure file set drifted",
    )
    api, api_raw = read_canonical_json(root / "github-api.json")
    render, render_raw = read_canonical_json(root / "github-public-render.json")

    api_observation = api["metadata"]["veritrail_observation"]
    render_observation = render["metadata"]["veritrail_observation"]
    api_collection = api["metadata"]["github_collection"]
    render_collection = render["metadata"]["github_public_render_collection"]
    body = render_collection["response_body_observation"]
    network = render_collection["network_summary"]

    require(api["facts"]["commit"]["sha"] == SHA, "first formal failure API commit drifted")
    require(api["facts"]["conflicts"] == [], "first formal failure API retains conflicts")
    require(api_collection["access_mode"] == "ANONYMOUS", "first formal failure API was not anonymous")
    require(api_collection["errors"] == [], "first formal failure API retains errors")
    require(api_observation["coverage"] == "COMPLETE", "first formal failure API coverage drifted")
    require(render_observation["coverage"] == "ERROR", "first formal failure Render coverage drifted")
    require(
        api_observation["collection_session_id"]
        == render_observation["collection_session_id"]
        == FIRST_FORMAL_FAILURE_SESSION,
        "first formal failure session drifted",
    )
    require(
        api_observation["plan_digest"]
        == render_observation["plan_digest"]
        == FIRST_FORMAL_FAILURE_PLAN_DIGEST,
        "first formal failure Plan binding drifted",
    )
    require(
        render_collection["errors"]
        == [{"code": "RENDER_NAVIGATION_FAILED", "fatal": True, "phase": "navigation"}],
        "first formal failure error classification drifted",
    )
    require(
        render_collection["coverage_reasons"]
        == [
            "NAVIGATION_NOT_OBSERVED",
            "NAVIGATION_PROJECTION_MISSING",
            "RENDER_NAVIGATION_FAILED",
            "RESPONSE_BODY_OBSERVATION_FAILED",
        ],
        "first formal failure coverage reasons drifted",
    )
    require(render_collection["cleanup_errors"] == [], "first formal failure retains cleanup errors")
    require(render["facts"]["navigation"] is None, "first formal failure unexpectedly has navigation")
    require(render["facts"]["content"] == {"scope": None, "window": None}, "first formal failure content drifted")
    require(render_collection["post_navigation_state"] is None, "first formal failure post-navigation state drifted")
    require(body["failure"] == "PublicRenderNetworkError", "first formal failure class drifted")
    require(body["active_streams"] == 0, "first formal failure retains active streams")
    require(body["delivered_response_body_bytes"] == body["total_response_body_bytes"], "first formal failure response accounting drifted")
    require(
        network
        == {
            "affects_coverage_count": 0,
            "allowed_count": 149,
            "blocked_count": 0,
            "blocked_read_host_count": 0,
            "blocked_websocket_count": 0,
            "blocked_write_count": 0,
            "reason_counts": {},
            "request_count": 149,
        },
        "first formal failure network summary drifted",
    )

    return {
        "target_label": "README",
        "formal_observation_index": 1,
        "collection_session_id": FIRST_FORMAL_FAILURE_SESSION,
        "plan_digest": FIRST_FORMAL_FAILURE_PLAN_DIGEST,
        "api_coverage": "COMPLETE",
        "render_coverage": "ERROR",
        "error": {"code": "RENDER_NAVIGATION_FAILED", "phase": "navigation"},
        "private_failure_class": "PublicRenderNetworkError",
        "root_cause": "UNKNOWN",
        "qualification_effect": "NON_QUALIFYING_RETAINED",
        "api_evidence_sha256_json": sha256_json(api),
        "api_evidence_sha256_bytes": hashlib.sha256(api_raw).hexdigest(),
        "render_evidence_sha256_json": sha256_json(render),
        "render_evidence_sha256_bytes": hashlib.sha256(render_raw).hexdigest(),
    }


def verify_diagnostic_render() -> dict[str, Any]:
    root = ROOT / DIAGNOSTIC_DIRECTORY
    summary, summary_raw = read_canonical_json(root / DIAGNOSTIC_SUMMARY)
    plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
    report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
    render = read_json(root / "github-public-render.json")
    verify_sealed_acceptance_plan(plan)

    observation = render["metadata"]["veritrail_observation"]
    collection = render["metadata"]["github_public_render_collection"]
    navigation = render["facts"]["navigation"]
    window = render["facts"]["content"]["window"]
    body = collection["response_body_observation"]
    exact_path = f"/NoctilumeDev/VeriTrail/blob/{SHA}/README.md"

    require(plan["plan_id"] == summary["plan_id"] == DIAGNOSTIC_PLAN_ID, "diagnostic Plan identity drifted")
    require(plan["seal"]["digest"] == summary["plan_digest"], "diagnostic Plan digest drifted")
    require(report["acceptance_id"] == DIAGNOSTIC_PLAN_ID, "diagnostic report identity drifted")
    require(report["verdict"] == "PASS" and report["execution_status"] == "COMPLETED", "diagnostic report is not PASS")
    require(report["missing_evidence"] == [], "diagnostic report retains missing Evidence")
    require(all(item["status"] == "PASS" for item in report["rule_results"]), "diagnostic retains a non-PASS rule")
    require(summary["acceptance_kind"] == "R1_REVIEW_SLICE_INPUT_OBLIGATION_CONTRACT_FREEZE_RENDER_DIAGNOSTIC", "diagnostic kind drifted")
    require(summary["boundary"] == "ANONYMOUS_PUBLIC_RENDER_EXACT_SHA_INSTALLED_PRODUCT", "diagnostic boundary drifted")
    require(summary["target_commit_sha"] == SHA and summary["repository_path"] == "README.md", "diagnostic target drifted")
    require(summary["collection_session_id"] == DIAGNOSTIC_SESSION, "diagnostic summary session drifted")
    require(observation["collection_session_id"] == DIAGNOSTIC_SESSION, "diagnostic Evidence session drifted")
    require(observation["plan_digest"] == summary["plan_digest"], "diagnostic Evidence Plan binding drifted")
    require(observation["coverage"] == summary["render_coverage"] == "COMPLETE", "diagnostic coverage drifted")
    require(sha256_json(render) == summary["render_evidence_sha256"], "diagnostic Render digest drifted")
    require(sha256_json(report) == summary["report_sha256"], "diagnostic report digest drifted")
    require(collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT", "diagnostic Render was not fresh anonymous")
    require(collection["errors"] == collection["coverage_reasons"] == collection["cleanup_errors"] == [], "diagnostic retains observation defects")
    require(render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, "diagnostic Render commit drifted")
    require(navigation["requested_url"]["path"] == navigation["final_url"]["path"] == exact_path, "diagnostic URL drifted")
    require(navigation["top_level_http_status"] == 200, "diagnostic HTTP status drifted")
    require(len(window["sample_digests"]) == 3 and len(set(window["sample_digests"])) == 1, "diagnostic samples drifted")
    require(window["truncations"] == [], "diagnostic sample truncation drifted")
    require(
        window["stable_facts"]["literal_markers"]
        == [{"literal": "R1_REVIEW_SLICE_INPUT_OBLIGATION_CLOSURE_CONTRACT_FROZEN", "rendered_text_occurrences": 1}],
        "diagnostic marker drifted",
    )
    require(body["failure"] is None and body["active_streams"] == 0, "diagnostic response-body observation failed")

    return {
        "target_label": "README_DIAGNOSTIC",
        "collection_session_id": DIAGNOSTIC_SESSION,
        "plan_id": DIAGNOSTIC_PLAN_ID,
        "plan_digest": summary["plan_digest"],
        "render_coverage": "COMPLETE",
        "verdict": "PASS",
        "qualification_effect": "DIAGNOSTIC_ONLY_NON_QUALIFYING",
        "render_evidence_sha256": summary["render_evidence_sha256"],
        "report_sha256": summary["report_sha256"],
        "summary_sha256_bytes": hashlib.sha256(summary_raw).hexdigest(),
    }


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
    require(git("rev-parse", "HEAD") == SHA, "worktree SHA drifted")
    require(git("status", "--porcelain") == "", "worktree is not clean")
    require(
        git("rev-list", "--parents", "-n", "1", "HEAD").split()
        == [SHA, BASE_SHA, PUBLICATION_HEAD],
        "contract-freeze merge ancestry drifted",
    )
    require(git("rev-parse", "HEAD^{tree}") == TREE, "contract-freeze merge tree drifted")
    require(git("rev-parse", f"{PUBLICATION_HEAD}^{{tree}}") == TREE, "contract-freeze head tree drifted")
    require(
        git("diff", "--name-only", f"{BASE_SHA}..HEAD").splitlines()
        == list(PRESENTATION_FILES),
        "contract-freeze changed-file scope drifted",
    )
    require(
        git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.dot")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.dot")
        and git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.svg")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.svg"),
        "architecture assets changed without a topology claim",
    )

    first_formal_failure = verify_first_formal_failure()
    diagnostic_render = verify_diagnostic_render()

    rows: list[dict[str, Any]] = []
    summary_bytes: list[bytes] = []
    sessions: set[str] = set()
    plan_ids: set[str] = set()
    plan_digests: set[str] = set()
    for target in TARGETS:
        row, raw = verify_target(*target)
        require(row["collection_session_id"] not in sessions, f"{target[0]} session was reused")
        require(row["plan_id"] not in plan_ids, f"{target[0]} Plan id was reused")
        require(row["plan_digest"] not in plan_digests, f"{target[0]} Plan digest was reused")
        sessions.add(row["collection_session_id"])
        plan_ids.add(row["plan_id"])
        plan_digests.add(row["plan_digest"])
        rows.append(row)
        summary_bytes.append(raw)

    require(first_formal_failure["collection_session_id"] not in sessions, "first formal failure session was reused")
    require(first_formal_failure["plan_digest"] not in plan_digests, "first formal failure Plan digest was reused")
    require(diagnostic_render["collection_session_id"] not in sessions, "diagnostic session was reused")
    require(diagnostic_render["plan_id"] not in plan_ids, "diagnostic Plan id was reused")
    require(diagnostic_render["plan_digest"] not in plan_digests, "diagnostic Plan digest was reused")
    require(
        first_formal_failure["collection_session_id"] != diagnostic_render["collection_session_id"],
        "first formal failure and diagnostic reused a session",
    )
    require(
        first_formal_failure["plan_digest"] != diagnostic_render["plan_digest"],
        "first formal failure and diagnostic reused a Plan digest",
    )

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

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": "R1_REVIEW_SLICE_INPUT_OBLIGATION_CONTRACT_FREEZE_READBACK",
        "boundary": "ANONYMOUS_EXACT_SHA_INSTALLED_PRODUCT",
        "contract_freeze": {
            "pull_request": 180,
            "base": BASE_SHA,
            "head": PUBLICATION_HEAD,
            "merge": SHA,
            "tree": TREE,
            "qualifying_public_ci": {
                "run_id": 35822648953,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_public_ci": {
                "run_id": 35824045677,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_browser_smoke": {
                "run_id": 35824045699,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "first_formal_failure": first_formal_failure,
        "diagnostic_render": diagnostic_render,
        "readbacks": rows,
        "qualifying_readback_summaries_sha256_bytes": hashlib.sha256(b"".join(summary_bytes)).hexdigest(),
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
        "qualifying_readbacks": len(rows),
        "first_formal_failure_retained": True,
        "diagnostic_is_non_qualifying": True,
        "result": "PASS",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
