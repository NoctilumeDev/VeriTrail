from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import seal_acceptance_plan, verify_sealed_acceptance_plan
from veritrail.acceptance_reporting import create_acceptance_bundle_from_imported
from veritrail.canonical import sha256_json
from veritrail_github.collector import GitHubCollector
from veritrail_github.contracts import derive_observation_request
from veritrail_github.handoff import import_verified_handoff_evidence, publish_handoff_manifest
from veritrail_github.handoff_contracts import handoff_manifest_digest
from veritrail_github.paired_collection import PairedCollectionCoordinator
from veritrail_github.public_render_collector import PublicRenderCollector
from veritrail_github.public_render_contracts import derive_public_render_request
from veritrail_github.transport import UrllibTransport


TARGET_SHA = "b6ddb5c8a704b464dc9b4d07a0f43b7b93a64a71"
OUTPUT_ROOT = Path(
    os.environ.get(
        "VERITRAIL_READBACK_OUTPUT",
        r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-release-recovery-freeze-readback-b6ddb5c",
    )
)
TARGETS = (
    {
        "name": "readme-desktop",
        "path": "README.md",
        "viewport": "DESKTOP_1365X768",
        "marker": "RELEASE_DOWNLOAD_RECOVERY_FROZEN / P4_RELEASE_NOT_STARTED",
    },
    {
        "name": "recovery-freeze-narrow",
        "path": "docs/98-release-download-recovery-correction.md",
        "viewport": "NARROW_390X844",
        "marker": "availability recovery",
    },
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def build_plan(target: dict[str, str]) -> dict[str, Any]:
    requested_path = f"/NoctilumeDev/VeriTrail/blob/{TARGET_SHA}/{target['path']}"
    unsigned = {
        "plan_kind": "ACCEPTANCE",
        "schema_version": "0.1",
        "plan_id": f"p4-contract-readback-{target['name']}",
        "version": 1,
        "subject": {
            "id": "veritrail",
            "version": TARGET_SHA,
            "source_ref": "github:noctilumedev/veritrail",
        },
        "question": "Does the exact protected-main public rendering satisfy the declared P4 contract readback coordinate?",
        "governance": {
            "claim_owner_ref": "human:owner",
            "drafter_ref": "operator:p4-contract-readback",
            "seal_authority_ref": "human:owner",
            "seal_decision": "CONFIRMED",
        },
        "observation_specs": [
            {
                "id": "github-api",
                "contract": {"id": "github-observation-request", "version": "0.1"},
                "evidence_type": "platform.github.api.snapshot",
                "coordinates": {
                    "owner": "NoctilumeDev",
                    "repository": "VeriTrail",
                    "target_commit_sha": TARGET_SHA,
                    "branch": "main",
                },
                "projections": ["commit.identity"],
                "canonicalization_profile": "veritrail-json-c14n/1",
            },
            {
                "id": "github-public-render",
                "contract": {"id": "github-public-render-request", "version": "0.1"},
                "evidence_type": "platform.github.public-render",
                "coordinates": {
                    "owner": "NoctilumeDev",
                    "repository": "VeriTrail",
                    "target_kind": "GITHUB_MARKDOWN_FILE",
                    "target_commit_sha": TARGET_SHA,
                    "repository_path": target["path"],
                    "viewport_profile": target["viewport"],
                    "literal_markers": [target["marker"]],
                },
                "projections": [
                    "content.literal_markers",
                    "content.rendered_text_signature",
                    "content.scope",
                    "navigation.identity",
                ],
                "canonicalization_profile": "veritrail-json-c14n/1",
            },
        ],
        "evidence_requirements": [
            {
                "id": "github-api-evidence",
                "observation_spec_id": "github-api",
                "cardinality": "EXACTLY_ONE",
            },
            {
                "id": "github-render-evidence",
                "observation_spec_id": "github-public-render",
                "cardinality": "EXACTLY_ONE",
            },
        ],
        "sufficiency_rules": [
            {
                "id": "api-coverage-complete",
                "left": {
                    "requirement_id": "github-api-evidence",
                    "path": "/metadata/veritrail_observation/coverage",
                },
                "operator": "eq",
                "right": "COMPLETE",
            },
            {
                "id": "render-coverage-complete",
                "left": {
                    "requirement_id": "github-render-evidence",
                    "path": "/metadata/veritrail_observation/coverage",
                },
                "operator": "eq",
                "right": "COMPLETE",
            },
        ],
        "integrity_rules": [
            {
                "id": "same-collection-session",
                "left": {
                    "requirement_id": "github-api-evidence",
                    "path": "/metadata/veritrail_observation/collection_session_id",
                },
                "operator": "eq",
                "right": {
                    "requirement_id": "github-render-evidence",
                    "path": "/metadata/veritrail_observation/collection_session_id",
                },
            },
            {
                "id": "same-target-commit",
                "left": {
                    "requirement_id": "github-api-evidence",
                    "path": "/facts/commit/sha",
                },
                "operator": "eq",
                "right": {
                    "requirement_id": "github-render-evidence",
                    "path": "/facts/target/source_coordinates/target_commit_sha",
                },
            },
        ],
        "assertions": [
            {
                "id": "sealed-exact-commit",
                "severity": "HARD",
                "left": {
                    "requirement_id": "github-api-evidence",
                    "path": "/facts/commit/sha",
                },
                "operator": "eq",
                "right": TARGET_SHA,
            },
            {
                "id": "render-requested-url-retained",
                "severity": "HARD",
                "left": {
                    "requirement_id": "github-render-evidence",
                    "path": "/facts/navigation/requested_url/path",
                },
                "operator": "eq",
                "right": requested_path,
            },
            {
                "id": "declared-marker-retained",
                "severity": "HARD",
                "left": {
                    "requirement_id": "github-render-evidence",
                    "path": "/facts/content/window/stable_facts/literal_markers/0/rendered_text_occurrences",
                },
                "operator": "gte",
                "right": 1,
            },
        ],
        "resource_budget": {"network_requests": 512, "max_elapsed_ms": 45000},
        "change_scope": {
            "level": "L1_DOCUMENTATION",
            "owner": "p4-contract-readback",
            "consumers": ["acceptance-core"],
        },
        "reproduction_steps": ["Run the bounded P1 to P2 product readback."],
        "cleanup_steps": ["Retain generated artifacts outside the repository."],
    }
    plan = seal_acceptance_plan(unsigned)
    verify_sealed_acceptance_plan(plan)
    return plan


def coordinator() -> PairedCollectionCoordinator:
    return PairedCollectionCoordinator(
        api_collector_factory=lambda session_factory: GitHubCollector(
            UrllibTransport(), token=None, session_id_factory=session_factory
        ),
        render_collector_factory=lambda session_factory: PublicRenderCollector(
            session_id_factory=session_factory
        ),
    )


def run_target(target: dict[str, str]) -> dict[str, Any]:
    plan = build_plan(target)
    case_root = OUTPUT_ROOT / target["name"]
    require(not case_root.exists(), f"refusing to overwrite {case_root}")
    api_request = derive_observation_request(plan, "github-api", f"p4-{target['name']}-api")
    render_request = derive_public_render_request(
        plan, "github-public-render", f"p4-{target['name']}-render"
    )
    paired = coordinator().collect_and_publish(
        plan,
        api_request,
        render_request,
        api_output_path=case_root / "github-api.json",
        render_output_path=case_root / "github-public-render.json",
    )
    print(
        json.dumps(
            {
                "target": target["name"],
                "api_state": paired.api.state,
                "api_coverage": paired.api.coverage,
                "render_state": paired.render.state,
                "render_coverage": paired.render.coverage,
            },
            ensure_ascii=False,
        ),
        flush=True,
    )
    require(tuple(paired.collection_order) == ("github-api", "github-public-render"), "collection order drift")
    require(paired.api.state == "PUBLISHED" and paired.render.state == "PUBLISHED", "publication incomplete")
    require(paired.api.coverage == "COMPLETE" and paired.render.coverage == "COMPLETE", "coverage incomplete")

    handoff_path = case_root / "github-evidence-handoff.json"
    handoff = publish_handoff_manifest(handoff_path, paired)
    artifacts = import_verified_handoff_evidence(handoff_path)
    require(len(artifacts) == 2, "handoff did not retain two artifacts")
    by_role = {
        artifact.document["metadata"]["veritrail_observation"]["collector_role"]: artifact
        for artifact in artifacts
    }
    require(set(by_role) == {"github-api", "github-public-render"}, "collector role drift")
    api = by_role["github-api"]
    render = by_role["github-public-render"]
    api_observation = api.document["metadata"]["veritrail_observation"]
    render_observation = render.document["metadata"]["veritrail_observation"]
    require(api_observation["collection_session_id"] == render_observation["collection_session_id"], "session drift")
    require(api_observation["request_seal_digest"] != render_observation["request_seal_digest"], "request identities collapsed")

    bundle_root = case_root / "acceptance-bundle"
    report = create_acceptance_bundle_from_imported(
        plan=plan,
        imported_evidence=list(artifacts),
        output=bundle_root,
        acceptance_id=f"p4-contract-readback-{target['name']}",
        execution_status="COMPLETED",
    )
    require(report["verdict"] == "PASS", f"unexpected Core verdict: {report['verdict']}")

    render_collection = render.document["metadata"]["github_public_render_collection"]
    render_facts = render.document["facts"]
    window = render_facts["content"]["window"]
    response_bodies = render_collection["response_body_observation"]
    require(window["samples_stable"] is True, "render samples were not stable")
    require(response_bodies["active_streams"] == 0, "response streams remain active")
    require(not render_collection["errors"], "render collector retained errors")
    require(not render_collection["cleanup_errors"], "render cleanup retained errors")
    require(not render_collection["coverage_reasons"], "render coverage retained reasons")
    require(not render_facts.get("conflicts", []), "render facts retained conflicts")

    return {
        "target": target,
        "plan_digest": plan["seal"]["digest"],
        "collection_session_id": paired.collection_session_id,
        "collection_order": list(paired.collection_order),
        "handoff_digest": handoff_manifest_digest(handoff),
        "api_evidence_sha256": api.sha256,
        "render_evidence_sha256": render.sha256,
        "api_coverage": api_observation["coverage"],
        "render_coverage": render_observation["coverage"],
        "api_commit_sha": api.document["facts"]["commit"]["sha"],
        "requested_url": render_facts["navigation"]["requested_url"],
        "final_url": render_facts["navigation"]["final_url"],
        "marker": window["stable_facts"]["literal_markers"][0],
        "sample_digests": window["sample_digests"],
        "samples_stable": window["samples_stable"],
        "active_streams": response_bodies["active_streams"],
        "cleanup_errors": render_collection["cleanup_errors"],
        "coverage_reasons": render_collection["coverage_reasons"],
        "report_sha256": sha256_json(report),
        "verdict": report["verdict"],
    }


def main() -> int:
    for name in ("GITHUB_TOKEN", "GH_TOKEN", "VERITRAIL_GITHUB_TOKEN"):
        os.environ.pop(name, None)
    require(not OUTPUT_ROOT.exists(), f"output root already exists: {OUTPUT_ROOT}")
    OUTPUT_ROOT.mkdir(parents=True)
    results = [run_target(target) for target in TARGETS]
    summary = {
        "schema_version": "0.1",
        "exact_main": TARGET_SHA,
        "anonymous_credentials_present": False,
        "results": results,
    }
    summary["summary_sha256"] = sha256_json(summary)
    summary_path = OUTPUT_ROOT / "summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
