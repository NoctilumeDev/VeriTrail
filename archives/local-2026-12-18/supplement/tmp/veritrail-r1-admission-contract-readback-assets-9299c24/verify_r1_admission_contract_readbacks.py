from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff_contracts import handoff_manifest_digest


ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-admission-contract-readback-output-9299c24")
WORKTREE = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-admission-contract-readback-9299c24")
SHA = "9299c24fdde489957cb39dfc687296ea3dc59718"
BASE_SHA = "f4aec949258ed16830b2e8dd828273435498764b"
PAIRED_KIND = "R1_RELATION_SET_ADMISSION_CONTRACT_PAIRED_READBACK"
RENDER_KIND = "R1_RELATION_SET_ADMISSION_CONTRACT_PUBLIC_PRESENTATION_READBACK"
PAIRED_SUMMARY = "r1-admission-contract-paired-readback-summary.json"
RENDER_SUMMARY = "r1-admission-contract-public-presentation-readback-summary.json"

PAIRED_TARGETS = (
    (
        "README",
        "readme-v2",
        "r1-admission-contract-readback-readme-v2",
        "README.md",
        "候选保持 RelationSet 0.1 与八文件 Manifest 0.1 不变",
    ),
    (
        "DOCUMENT_183",
        "doc183",
        "r1-admission-contract-readback-doc183",
        "docs/183-r1-relation-set-admission-and-public-qualification-binding-contract.md",
        "Same semantic content may be re-observed; admission authority must be independently established for each",
    ),
    (
        "MILESTONES",
        "milestones",
        "r1-admission-contract-readback-milestones",
        "docs/milestones.md",
        "RelationSet 0.1 content identity 和八文件 Manifest 0.1 不变",
    ),
)

RENDER_TARGET = (
    "SYSTEM_MAP_114",
    "system-map-render",
    "r1-admission-contract-render-system-map",
    "docs/114-capability-boundary-and-system-map.md",
    "选择保持 RelationSet 0.1 与 Manifest 0.1 不变",
)

PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/114-capability-boundary-and-system-map.md",
    "docs/182-r1-post-qualification-relation-set-admission-and-evidence-binding-system-audit.md",
    "docs/183-r1-relation-set-admission-and-public-qualification-binding-contract.md",
    "docs/184-m10-descendant-readiness-fixture-observation-correction.md",
    "docs/assets/veritrail-architecture.dot",
    "docs/assets/veritrail-architecture.svg",
    "docs/milestones.md",
)


def require(condition: object, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_bytes())
    require(isinstance(value, dict), f"{path} is not an object")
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


def verify_failed_first_session() -> dict[str, Any]:
    root = ROOT / "readme"
    api = read_json(root / "github-api.json")
    render = read_json(root / "github-public-render.json")
    api_observation = api["metadata"]["veritrail_observation"]
    api_collection = api["metadata"]["github_collection"]
    render_observation = render["metadata"]["veritrail_observation"]
    render_collection = render["metadata"]["github_public_render_collection"]
    require(api_observation["coverage"] == "ERROR", "first README P1 did not retain ERROR")
    require(api_collection["access_mode"] == "ANONYMOUS", "first README P1 was not anonymous")
    require(api_collection["errors"] == [{"code": "COLLECTION_BUDGET_EXHAUSTED", "http_status": 403, "probe_id": "repository"}], "first README P1 failure drifted")
    probe = api_collection["probes"][0]
    rate = probe["rate_limit_metadata_if_available"]
    require(probe["outcome"] == "COLLECTION_BUDGET_EXHAUSTED" and probe["http_status"] == 403, "first README P1 outcome drifted")
    require(rate["limit"] == 60 and rate["used"] == 60 and rate["remaining"] == 0, "first README quota facts drifted")
    require(rate["reset_epoch_seconds"] == 1790019794, "first README reset coordinate drifted")
    require(api_observation["collection_session_id"] == render_observation["collection_session_id"] == "github-paired-a3adeade779149f489fd67ffae4c80a3", "first README session drifted")
    require(render_observation["coverage"] == "COMPLETE", "first README P2 did not retain COMPLETE")
    require(render_collection["errors"] == [] and render_collection["cleanup_errors"] == [], "first README P2 retained an error")
    facts = api["facts"]
    require(facts["conflicts"] == [], "first README exhausted P1 retained conflicts")
    require(
        all(value is None for key, value in facts.items() if key != "conflicts"),
        "first README exhausted P1 unexpectedly retained positive facts",
    )
    require(render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, "first README P2 SHA drifted")
    return {
        "plan_digest": api_observation["plan_digest"],
        "collection_session_id": api_observation["collection_session_id"],
        "api_evidence_sha256": sha256_json(api),
        "render_evidence_sha256": sha256_json(render),
        "api_coverage": "ERROR",
        "render_coverage": "COMPLETE",
        "reason": "COLLECTION_BUDGET_EXHAUSTED",
        "http_status": 403,
        "rate_limit": rate,
        "qualification": "NONE",
    }


def verify_paired() -> tuple[list[dict[str, Any]], list[bytes]]:
    rows: list[dict[str, Any]] = []
    summary_bytes: list[bytes] = []
    sessions: set[str] = set()
    plan_ids: set[str] = set()
    plan_digests: set[str] = set()
    for label, directory, plan_id, repository_path, marker in PAIRED_TARGETS:
        root = ROOT / directory
        raw = (root / PAIRED_SUMMARY).read_bytes()
        summary = json.loads(raw)
        require(raw == canonical_json_bytes(summary) + b"\n", f"{label} summary not canonical")
        plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
        report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
        api = read_json(root / "github-api.json")
        render = read_json(root / "github-public-render.json")
        handoff = read_json(root / "github-evidence-handoff.json")
        verify_sealed_acceptance_plan(plan)
        require(plan["plan_id"] == plan_id and summary["target_commit_sha"] == SHA, f"{label} identity drifted")
        require(plan["seal"]["digest"] == summary["plan_digest"], f"{label} plan digest drifted")
        require(sha256_json(api) == summary["api_evidence_sha256"], f"{label} API digest drifted")
        require(sha256_json(render) == summary["render_evidence_sha256"], f"{label} render digest drifted")
        require(sha256_json(report) == summary["report_sha256"], f"{label} report digest drifted")
        require(handoff_manifest_digest(handoff) == summary["handoff_digest"], f"{label} handoff digest drifted")
        require(summary["acceptance_kind"] == PAIRED_KIND, f"{label} kind drifted")
        require(summary["boundary"] == "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT", f"{label} boundary drifted")
        require(summary["repository_path"] == repository_path and summary["literal_marker"] == marker, f"{label} target drifted")
        require(summary["marker_occurrences"] == 1 and summary["verdict"] == "PASS", f"{label} verdict/marker drifted")
        require(summary["api_coverage"] == summary["render_coverage"] == "COMPLETE", f"{label} coverage drifted")
        require(summary["top_level_http_status"] == 200 and summary["requested_equals_final"] is True, f"{label} navigation drifted")
        require(summary["samples_stable"] is True, f"{label} samples unstable")
        require(all(summary[key] == 0 for key in ("active_streams", "cleanup_errors", "coverage_reasons", "conflicts")), f"{label} retained defect")
        require(summary["installed_versions"] == {"veritrail": "0.13.0", "veritrail-github-evidence": "0.1.0"}, f"{label} versions drifted")
        require(report["acceptance_id"] == plan_id and report["verdict"] == "PASS" and report["execution_status"] == "COMPLETED", f"{label} report drifted")
        require(report["missing_evidence"] == [] and all(item["status"] == "PASS" for item in report["rule_results"]), f"{label} report incomplete")
        api_observation = api["metadata"]["veritrail_observation"]
        render_observation = render["metadata"]["veritrail_observation"]
        api_collection = api["metadata"]["github_collection"]
        render_collection = render["metadata"]["github_public_render_collection"]
        require(api_collection["access_mode"] == "ANONYMOUS" and api_collection["visibility"] == "PUBLIC" and api_collection["errors"] == [], f"{label} API not anonymous clean public")
        require(render_collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT" and render_collection["errors"] == [] and render_collection["coverage_reasons"] == [] and render_collection["cleanup_errors"] == [], f"{label} render not fresh clean anonymous")
        require(api["facts"]["commit"]["sha"] == SHA, f"{label} API commit drifted")
        require(render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, f"{label} render commit drifted")
        exact_path = f"/NoctilumeDev/VeriTrail/blob/{SHA}/{repository_path}"
        navigation = render["facts"]["navigation"]
        window = render["facts"]["content"]["window"]
        body = render_collection["response_body_observation"]
        require(navigation["requested_url"]["path"] == exact_path and navigation["final_url"]["path"] == exact_path, f"{label} URL drifted")
        require(window["stable_facts"]["literal_markers"] == [{"literal": marker, "rendered_text_occurrences": 1}], f"{label} marker drifted")
        require(len(window["sample_digests"]) == 3 and len(set(window["sample_digests"])) == 1 and window["truncations"] == [], f"{label} samples drifted")
        require(body["failure"] is None and body["active_streams"] == 0, f"{label} response body failed")
        require(body["delivered_response_body_bytes"] == body["total_response_body_bytes"], f"{label} response byte accounting drifted")
        require(api_observation["collection_session_id"] == render_observation["collection_session_id"] == summary["collection_session_id"], f"{label} paired session drifted")
        require(api_observation["plan_digest"] == render_observation["plan_digest"] == summary["plan_digest"], f"{label} plan binding drifted")
        require(summary["collection_session_id"] not in sessions and plan_id not in plan_ids and summary["plan_digest"] not in plan_digests, f"{label} identity reused")
        sessions.add(summary["collection_session_id"])
        plan_ids.add(plan_id)
        plan_digests.add(summary["plan_digest"])
        summary_bytes.append(raw)
        rows.append({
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
            "summary_sha256": hashlib.sha256(raw).hexdigest(),
            "api_facts_digest": api_observation["facts_digest"],
            "render_facts_digest": render_observation["facts_digest"],
            "sample_digests": window["sample_digests"],
            "verdict": "PASS",
        })
    return rows, summary_bytes


def verify_render() -> tuple[dict[str, Any], bytes]:
    label, directory, plan_id, repository_path, marker = RENDER_TARGET
    root = ROOT / directory
    raw = (root / RENDER_SUMMARY).read_bytes()
    summary = json.loads(raw)
    require(raw == canonical_json_bytes(summary) + b"\n", "system-map summary not canonical")
    plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
    report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
    render = read_json(root / "github-public-render.json")
    verify_sealed_acceptance_plan(plan)
    require(summary["acceptance_kind"] == RENDER_KIND and summary["boundary"] == "ANONYMOUS_PUBLIC_RENDER_EXACT_SHA_INSTALLED_PRODUCT", "system-map kind/boundary drifted")
    require(summary["target_commit_sha"] == SHA and summary["plan_id"] == plan_id, "system-map identity drifted")
    require(summary["repository_path"] == repository_path and summary["literal_marker"] == marker, "system-map target drifted")
    require(summary["marker_occurrences"] == 1 and summary["verdict"] == "PASS" and summary["render_coverage"] == "COMPLETE", "system-map readback did not qualify")
    require(summary["top_level_http_status"] == 200 and summary["requested_equals_final"] is True and summary["samples_stable"] is True, "system-map navigation/sample drifted")
    require(all(summary[key] == 0 for key in ("active_streams", "cleanup_errors", "coverage_reasons", "conflicts")), "system-map retained defect")
    require(plan["seal"]["digest"] == summary["plan_digest"], "system-map plan digest drifted")
    require(sha256_json(render) == summary["render_evidence_sha256"] and sha256_json(report) == summary["report_sha256"], "system-map artifact digest drifted")
    collection = render["metadata"]["github_public_render_collection"]
    observation = render["metadata"]["veritrail_observation"]
    navigation = render["facts"]["navigation"]
    window = render["facts"]["content"]["window"]
    body = collection["response_body_observation"]
    exact_path = f"/NoctilumeDev/VeriTrail/blob/{SHA}/{repository_path}"
    require(collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT" and collection["errors"] == [] and collection["coverage_reasons"] == [] and collection["cleanup_errors"] == [], "system-map render not fresh clean anonymous")
    require(observation["coverage"] == "COMPLETE" and render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, "system-map source coordinate drifted")
    require(navigation["requested_url"]["path"] == exact_path and navigation["final_url"]["path"] == exact_path, "system-map URL drifted")
    require(window["stable_facts"]["literal_markers"] == [{"literal": marker, "rendered_text_occurrences": 1}], "system-map marker drifted")
    require(len(window["sample_digests"]) == 3 and len(set(window["sample_digests"])) == 1 and window["truncations"] == [], "system-map samples drifted")
    require(body["failure"] is None and body["active_streams"] == 0 and body["delivered_response_body_bytes"] == body["total_response_body_bytes"], "system-map response body drifted")
    return ({
        "label": label,
        "repository_path": repository_path,
        "literal_marker": marker,
        "plan_id": plan_id,
        "collection_session_id": summary["collection_session_id"],
        "plan_digest": summary["plan_digest"],
        "render_evidence_sha256": summary["render_evidence_sha256"],
        "report_sha256": summary["report_sha256"],
        "summary_sha256": hashlib.sha256(raw).hexdigest(),
        "render_facts_digest": observation["facts_digest"],
        "sample_digests": window["sample_digests"],
        "verdict": "PASS",
    }, raw)


def main() -> int:
    require(git("rev-parse", "HEAD") == SHA, "worktree SHA drifted")
    require(git("status", "--porcelain") == "", "worktree is not clean")
    first_failure = verify_failed_first_session()
    paired_rows, summary_bytes = verify_paired()
    render_row, render_bytes = verify_render()

    file_rows = []
    for relative in PRESENTATION_FILES:
        data = (WORKTREE / relative).read_bytes()
        actual = blob_sha1(data)
        expected = git("rev-parse", f"HEAD:{relative}")
        require(actual == expected, f"{relative} bytes drifted")
        file_rows.append({"path": relative, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "git_blob_sha1": actual})

    dot_same = git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.dot") == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.dot")
    svg_same = git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.svg") == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.svg")
    require(dot_same and svg_same, "architecture asset changed without audit")

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": "R1_RELATION_SET_ADMISSION_CONTRACT_READBACK",
        "boundary": "ANONYMOUS_EXACT_SHA_INSTALLED_PRODUCT",
        "publication": {
            "pull_request": 171,
            "original_head": "cffd64d941b76bdae746fab4190d5c56c1d33366",
            "original_failure": {"run_id": 35629971691, "attempt": 1, "result": "FAILURE", "exact_root_cause": "UNKNOWN"},
            "maintenance_pull_request": 172,
            "maintenance_qualified_main": BASE_SHA,
            "requalified_head": "53d4b9991e0df4a3c0328e7426f9c7de23c31d67",
            "qualifying_public_ci": {"run_id": 35639609448, "attempt": 1, "result": "SUCCESS", "jobs": "11/11"},
            "same_head_metadata_refresh_public_ci": {"run_id": 35641735161, "attempt": 1, "result": "SUCCESS", "jobs": "11/11"},
            "merge": SHA,
            "exact_main_public_ci": {"run_id": 35643852734, "attempt": 1, "result": "SUCCESS", "jobs": "11/11"},
            "exact_main_browser_smoke": {"run_id": 35643852850, "attempt": 1, "result": "SUCCESS", "jobs": "1/1"},
        },
        "preserved_first_readback_failure": first_failure,
        "ordered_paired_targets": paired_rows,
        "render_only_navigation_target": render_row,
        "presentation_file_identities": file_rows,
        "architecture_asset_continuity": {
            "baseline_exact_main": BASE_SHA,
            "dot_blob_unchanged": dot_same,
            "svg_blob_unchanged": svg_same,
            "topology_change_claimed": False,
        },
        "combined_success_summary_sha256": hashlib.sha256(b"".join(summary_bytes) + render_bytes).hexdigest(),
        "result": "PASS",
        "effective_state": [
            "R1_RELATION_DERIVATION_FROZEN",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FROZEN",
            "R1_POST_QUALIFICATION_RELATION_SET_ADMISSION_EVIDENCE_BINDING_PRECONTRACT_AUDITED",
            "R1_RELATION_SET_ADMISSION_EVIDENCE_BINDING_CONTRACT_CANDIDATE",
            "R1_RELATION_SET_ADMISSION_EVIDENCE_BINDING_IMPLEMENTATION_NOT_STARTED",
            "R1_RELATION_SET_SLICE_COVERAGE_IMPLEMENTATION_NOT_STARTED",
        ],
    }
    output = ROOT / "r1-admission-contract-readback-manifest.json"
    digest_path = ROOT / "r1-admission-contract-readback-manifest.sha256"
    require(not output.exists() and not digest_path.exists(), "manifest output already exists")
    digest = sha256_json(manifest)
    output.write_bytes(canonical_json_bytes(manifest) + b"\n")
    digest_path.write_text(f"{digest}  {output.name}\n", encoding="ascii", newline="\n")
    print(json.dumps({
        "manifest": str(output),
        "sha256_json": digest,
        "combined_success_summary_sha256": manifest["combined_success_summary_sha256"],
        "paired_targets": len(paired_rows),
        "render_only_targets": 1,
        "presentation_files": len(file_rows),
        "preserved_first_failure": first_failure["reason"],
        "architecture_assets_unchanged": dot_same and svg_same,
        "result": "PASS",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
