from __future__ import annotations

import json
import sys
from hashlib import sha256
from pathlib import Path
from typing import Any

from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff import import_verified_handoff_evidence
from veritrail_github.handoff_contracts import handoff_manifest_digest


TARGET_COMMIT = "d54ee43170779f54ec88b9839ad80d48056aa033"
ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-relation-freeze-readback-output-d54ee43"
)
TARGETS = (
    ("README", "readme", "README.md", "R1_RELATION_DERIVATION_FROZEN"),
    (
        "DOCUMENT_172",
        "doc-172-session-2",
        "docs/172-r1-relation-derivation-freeze-publication.md",
        "R1 Relation Derivation 实现冻结发布",
    ),
    ("MILESTONES", "milestones", "docs/milestones.md", "VeriTrail 里程碑冻结历史"),
)


def require(condition: object, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), f"{path} is not a JSON object")
    return value


def file_sha256(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def verify_bundle(root: Path, summary: dict[str, Any]) -> None:
    bundle = root / "acceptance-bundle"
    manifest = read_json(bundle / "acceptance-bundle-manifest.json")
    declared = {item["path"]: item for item in manifest["files"]}
    actual = {
        path.relative_to(bundle).as_posix()
        for path in bundle.rglob("*")
        if path.is_file() and path.name != "acceptance-bundle-manifest.json"
    }
    require(actual == set(declared), "acceptance bundle file set drifted")
    for relative, entry in declared.items():
        path = bundle / relative
        require(path.stat().st_size == entry["size"], f"bundle size drifted: {relative}")
        require(file_sha256(path) == entry["sha256"], f"bundle digest drifted: {relative}")

    evidence_manifest = read_json(bundle / "acceptance-evidence-manifest.json")
    entries = {item["source_name"]: item for item in evidence_manifest["artifacts"]}
    require(set(entries) == {"github-api.json", "github-public-render.json"}, "Evidence set drifted")
    require(entries["github-api.json"]["sha256"] == summary["api_evidence_sha256"], "API Evidence digest drifted")
    require(
        entries["github-public-render.json"]["sha256"] == summary["render_evidence_sha256"],
        "Render Evidence digest drifted",
    )

    report = read_json(bundle / "acceptance-report.json")
    require(sha256_json(report) == summary["report_sha256"], "report digest drifted")
    require(report["verdict"] == "PASS", "report verdict is not PASS")
    require(report["execution_status"] == "COMPLETED", "report execution is not complete")
    require(report["missing_evidence"] == [], "report retains missing Evidence")
    require(all(item["status"] == "PASS" for item in report["rule_results"]), "report retains a non-PASS rule")

    plan = read_json(bundle / "sealed-acceptance-plan.json")
    require(plan["seal"]["digest"] == summary["plan_digest"], "sealed Plan digest drifted")
    require(plan["subject"]["version"] == TARGET_COMMIT, "sealed Plan target drifted")


def verify_success(
    label: str,
    directory: str,
    repository_path: str,
    literal_marker: str,
) -> dict[str, Any]:
    root = ROOT / directory
    summary_path = root / "r1-relation-freeze-summary.json"
    summary = read_json(summary_path)
    require(
        summary_path.read_bytes() == canonical_json_bytes(summary) + b"\n",
        f"{label} summary is not canonical",
    )
    require(summary["schema_version"] == "0.1", f"{label} summary schema drifted")
    require(
        summary["acceptance_kind"] == "R1_RELATION_DERIVATION_FREEZE_PUBLICATION_READBACK",
        f"{label} acceptance kind drifted",
    )
    require(summary["target_commit_sha"] == TARGET_COMMIT, f"{label} target drifted")
    require(summary["verdict"] == "PASS", f"{label} verdict is not PASS")
    require(
        summary["boundary"] == "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT",
        f"{label} boundary drifted",
    )
    require(
        summary["installed_versions"]
        == {"veritrail": "0.13.0", "veritrail-github-evidence": "0.1.0"},
        f"{label} installed versions drifted",
    )
    require(
        summary["collection_order"] == ["github-api", "github-public-render"],
        f"{label} collection order drifted",
    )

    api = read_json(root / "github-api.json")
    render = read_json(root / "github-public-render.json")
    api_observation = api["metadata"]["veritrail_observation"]
    render_observation = render["metadata"]["veritrail_observation"]
    require(api_observation["collector_role"] == "github-api", f"{label} API role drifted")
    require(render_observation["collector_role"] == "github-public-render", f"{label} Render role drifted")
    require(api_observation["coverage"] == "COMPLETE", f"{label} API coverage is not COMPLETE")
    require(render_observation["coverage"] == "COMPLETE", f"{label} Render coverage is not COMPLETE")
    require(
        api_observation["collection_session_id"]
        == render_observation["collection_session_id"]
        == summary["collection_session_id"],
        f"{label} paired session drifted",
    )
    require(
        api_observation["plan_digest"]
        == render_observation["plan_digest"]
        == summary["plan_digest"],
        f"{label} Plan binding drifted",
    )
    require(api["facts"]["commit"]["sha"] == TARGET_COMMIT, f"{label} API commit drifted")
    require(api["facts"]["conflicts"] == [], f"{label} API retains conflicts")
    api_collection = api["metadata"]["github_collection"]
    require(api_collection["access_mode"] == "ANONYMOUS", f"{label} API was not anonymous")
    require(api_collection["errors"] == [], f"{label} API retains collection errors")
    require(
        all(probe["http_status"] == 200 and probe["outcome"] == "SUCCESS" for probe in api_collection["probes"]),
        f"{label} API retains an unsuccessful probe",
    )

    coordinates = render["facts"]["target"]["source_coordinates"]
    require(coordinates["target_commit_sha"] == TARGET_COMMIT, f"{label} Render commit drifted")
    require(coordinates["repository_path"] == repository_path, f"{label} repository path drifted")
    require(coordinates["literal_markers"] == [literal_marker], f"{label} declared marker drifted")
    exact_path = f"/NoctilumeDev/VeriTrail/blob/{TARGET_COMMIT}/{repository_path}"
    navigation = render["facts"]["navigation"]
    require(navigation["top_level_http_status"] == 200, f"{label} top-level HTTP status drifted")
    require(navigation["requested_url"]["path"] == exact_path, f"{label} requested URL drifted")
    require(navigation["final_url"]["path"] == exact_path, f"{label} final URL drifted")
    require(render["facts"]["conflicts"] == [], f"{label} Render retains conflicts")
    content = render["facts"]["content"]
    require(content["scope"] == {"observed_count": 1, "profile": "GITHUB_MARKDOWN_FILE", "usable": True}, f"{label} scope drifted")
    window = content["window"]
    require(window["samples_stable"] is True, f"{label} samples are not stable")
    require(len(window["sample_digests"]) == 3 and len(set(window["sample_digests"])) == 1, f"{label} sample digests drifted")
    require(window["truncations"] == [], f"{label} retains truncations")
    require(
        window["stable_facts"]["literal_markers"]
        == [{"literal": literal_marker, "rendered_text_occurrences": 1}],
        f"{label} marker is absent or non-unique",
    )
    render_collection = render["metadata"]["github_public_render_collection"]
    require(render_collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT", f"{label} Render was not fresh anonymous")
    require(render_collection["errors"] == [], f"{label} Render retains errors")
    require(render_collection["coverage_reasons"] == [], f"{label} Render retains coverage reasons")
    require(render_collection["cleanup_errors"] == [], f"{label} Render retains cleanup errors")
    body = render_collection["response_body_observation"]
    require(body["failure"] is None, f"{label} response-body observation failed")
    require(body["active_streams"] == 0, f"{label} retains active streams")
    require(body["delivered_response_body_bytes"] == body["total_response_body_bytes"], f"{label} response byte accounting drifted")

    handoff_path = root / "github-evidence-handoff.json"
    handoff = read_json(handoff_path)
    require(handoff_manifest_digest(handoff) == summary["handoff_digest"], f"{label} handoff digest drifted")
    imported = import_verified_handoff_evidence(handoff_path)
    imported_by_role = {
        item.document["metadata"]["veritrail_observation"]["collector_role"]: item
        for item in imported
    }
    require(set(imported_by_role) == {"github-api", "github-public-render"}, f"{label} imported role set drifted")
    require(imported_by_role["github-api"].sha256 == summary["api_evidence_sha256"], f"{label} imported API identity drifted")
    require(imported_by_role["github-public-render"].sha256 == summary["render_evidence_sha256"], f"{label} imported Render identity drifted")
    verify_bundle(root, summary)

    return {
        "label": label,
        "repository_path": repository_path,
        "literal_marker": literal_marker,
        "summary": summary,
        "render_facts_digest": render_observation["facts_digest"],
        "sample_digests": window["sample_digests"],
    }


def verify_preserved_failure() -> dict[str, Any]:
    root = ROOT / "doc-172"
    require(root.is_dir(), "preserved first failure is missing")
    require(not (root / "r1-relation-freeze-summary.json").exists(), "failed attempt unexpectedly has a qualifying summary")
    require(not (root / "github-evidence-handoff.json").exists(), "failed attempt unexpectedly has a handoff")
    require(not (root / "acceptance-bundle").exists(), "failed attempt unexpectedly has an Acceptance bundle")
    api = read_json(root / "github-api.json")
    render = read_json(root / "github-public-render.json")
    api_observation = api["metadata"]["veritrail_observation"]
    render_observation = render["metadata"]["veritrail_observation"]
    require(api_observation["coverage"] == "ERROR", "preserved failure API coverage drifted")
    require(render_observation["coverage"] == "COMPLETE", "preserved failure Render coverage drifted")
    require(
        api_observation["collection_session_id"]
        == render_observation["collection_session_id"]
        == "github-paired-f7f093cb2fe848189798e51f73de8c25",
        "preserved failure session drifted",
    )
    errors = api["metadata"]["github_collection"]["errors"]
    require(
        errors == [{"code": "COLLECTION_BUDGET_EXHAUSTED", "http_status": 403, "probe_id": "commit"}],
        "preserved failure classification drifted",
    )
    commit_probe = next(item for item in api["metadata"]["github_collection"]["probes"] if item["probe_id"] == "commit")
    rate = commit_probe["rate_limit_metadata_if_available"]
    require(commit_probe["outcome"] == "COLLECTION_BUDGET_EXHAUSTED", "preserved failure outcome drifted")
    require(rate["remaining"] == 0, "preserved failure no longer records exhausted quota")
    return {
        "label": "DOCUMENT_172_FIRST_FORMAL_ATTEMPT",
        "collection_session_id": api_observation["collection_session_id"],
        "api_coverage": api_observation["coverage"],
        "render_coverage": render_observation["coverage"],
        "error_code": errors[0]["code"],
        "http_status": errors[0]["http_status"],
        "rate_limit_remaining": rate["remaining"],
        "rate_limit_reset_epoch_seconds": rate["reset_epoch_seconds"],
        "qualification": "EXCLUDED",
    }


def main() -> int:
    targets = [verify_success(*target) for target in TARGETS]
    require(len({item["summary"]["collection_session_id"] for item in targets}) == 3, "successful sessions were reused")
    require(len({item["summary"]["plan_digest"] for item in targets}) == 3, "successful target Plans are not distinct")
    require(len({item["repository_path"] for item in targets}) == 3, "successful target paths are not distinct")
    preserved_failure = verify_preserved_failure()
    require(
        preserved_failure["collection_session_id"]
        not in {item["summary"]["collection_session_id"] for item in targets},
        "failed session was reused by a successful target",
    )

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": "R1_RELATION_DERIVATION_FINAL_FREEZE_READBACK",
        "publication": {
            "pull_request": 158,
            "publication_head": "8614f73c7eb56844b3d56fae4d71d8ebe138b8f5",
            "exact_main": TARGET_COMMIT,
            "tree": "ae91fd3ef62a7589c1a7d70d77dde9cd257fab83",
            "public_ci": {"run_id": 35519502156, "attempt": 1, "result": "SUCCESS", "jobs": "11/11"},
            "browser_smoke": {"run_id": 35519502146, "attempt": 1, "result": "SUCCESS", "jobs": "1/1"},
        },
        "target_order": [item["label"] for item in targets],
        "targets": targets,
        "preserved_nonqualifying_attempts": [preserved_failure],
        "result": "PASS",
        "effective_state": [
            "R1_RELATION_DERIVATION_FROZEN",
            "R1_RELATION_SET_SLICE_COVERAGE_IMPLEMENTATION_NOT_STARTED",
        ],
    }
    output = ROOT / "r1-relation-final-freeze-readback-manifest.json"
    digest_path = ROOT / "r1-relation-final-freeze-readback-manifest.sha256"
    require(not output.exists(), "final readback manifest already exists")
    require(not digest_path.exists(), "final readback manifest digest already exists")
    digest = sha256_json(manifest)
    output.write_bytes(canonical_json_bytes(manifest) + b"\n")
    digest_path.write_text(f"{digest}  {output.name}\n", encoding="ascii", newline="\n")
    print(json.dumps({"manifest": str(output), "sha256_json": digest, "result": "PASS"}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
