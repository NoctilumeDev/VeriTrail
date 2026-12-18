from __future__ import annotations

import copy
import json
import os
import sys
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import seal_acceptance_plan, verify_sealed_acceptance_plan
from veritrail.acceptance_reporting import create_acceptance_bundle_from_imported
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.collector import GitHubCollector
from veritrail_github.contracts import derive_observation_request
from veritrail_github.handoff import import_verified_handoff_evidence, publish_handoff_manifest
from veritrail_github.handoff_contracts import handoff_manifest_digest
from veritrail_github.paired_collection import PairedCollectionCoordinator
from veritrail_github.public_render_collector import PublicRenderCollector
from veritrail_github.public_render_contracts import derive_public_render_request
from veritrail_github.transport import UrllibTransport


TARGET_SHA = "a940259a4c286f64d39a92854397eea25c442e0f"
MARKER = "R1_DERIVATION_EVIDENCE_SCHEMA_CORRECTION_FREEZE_CANDIDATE"
ACCEPTANCE_KIND = "R1_DERIVATION_EVIDENCE_SCHEMA_CORRECTION_FREEZE_CANDIDATE_READBACK"
CASES = (
    {
        "name": "readme",
        "template": "readme/acceptance-bundle/sealed-acceptance-plan.json",
        "repository_path": "README.md",
        "viewport": "DESKTOP_1365X768",
    },
    {
        "name": "candidate142",
        "template": "contract140/acceptance-bundle/sealed-acceptance-plan.json",
        "repository_path": "docs/142-r1-derivation-evidence-schema-correction-implementation-freeze-candidate.md",
        "viewport": "NARROW_390X844",
    },
    {
        "name": "milestones",
        "template": "milestones/acceptance-bundle/sealed-acceptance-plan.json",
        "repository_path": "docs/milestones.md",
        "viewport": "NARROW_390X844",
    },
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def build_plan(template_path: Path, case: dict[str, str]) -> dict[str, Any]:
    plan = copy.deepcopy(json.loads(template_path.read_text(encoding="utf-8")))
    plan.pop("seal", None)
    plan["plan_id"] = f"r1-evidence-schema-correction-candidate-{case['name']}"
    plan["question"] = (
        "Does the exact protected-main public rendering retain the declared "
        "R1 DerivationEvidence schema-correction freeze-candidate state?"
    )
    plan["change_scope"]["owner"] = "r1-evidence-schema-correction-candidate"
    plan["governance"]["drafter_ref"] = "operator:r1-evidence-schema-correction-candidate"
    plan["subject"]["version"] = TARGET_SHA
    plan["reproduction_steps"] = [
        "Run the bounded anonymous P1 to P2 installed-product readback for the R1 DerivationEvidence schema-correction freeze candidate."
    ]
    api_spec, render_spec = plan["observation_specs"]
    api_spec["coordinates"]["target_commit_sha"] = TARGET_SHA
    render_spec["coordinates"].update(
        {
            "literal_markers": [MARKER],
            "repository_path": case["repository_path"],
            "target_commit_sha": TARGET_SHA,
            "viewport_profile": case["viewport"],
        }
    )
    requested_path = f"/NoctilumeDev/VeriTrail/blob/{TARGET_SHA}/{case['repository_path']}"
    plan["assertions"][0]["right"] = TARGET_SHA
    plan["assertions"][1]["right"] = requested_path
    return seal_acceptance_plan(plan)


def coordinator() -> PairedCollectionCoordinator:
    return PairedCollectionCoordinator(
        api_collector_factory=lambda session_factory: GitHubCollector(
            UrllibTransport(), token=None, session_id_factory=session_factory
        ),
        render_collector_factory=lambda session_factory: PublicRenderCollector(
            session_id_factory=session_factory
        ),
    )


def run_case(*, output_root: Path, case: dict[str, str], plan: dict[str, Any]) -> dict[str, Any]:
    name = case["name"]
    output = output_root / name
    api_request = derive_observation_request(plan, "github-api", f"{name}-api")
    render_request = derive_public_render_request(plan, "github-public-render", f"{name}-render")
    result = coordinator().collect_and_publish(
        plan,
        api_request,
        render_request,
        api_output_path=output / "github-api.json",
        render_output_path=output / "github-public-render.json",
    )
    require(tuple(result.collection_order) == ("github-api", "github-public-render"), f"{name}: collection order")
    for side in (result.api, result.render):
        require(side.state == "PUBLISHED", f"{name} {side.collector_role}: {side.state}/{side.error_code}")
        require(side.coverage == "COMPLETE", f"{name} {side.collector_role}: {side.coverage}")

    handoff_path = output / "github-evidence-handoff.json"
    handoff = publish_handoff_manifest(handoff_path, result)
    artifacts = import_verified_handoff_evidence(handoff_path)
    require(len(artifacts) == 2, f"{name}: expected two Evidence snapshots")
    by_role = {
        artifact.document["metadata"]["veritrail_observation"]["collector_role"]: artifact
        for artifact in artifacts
    }
    require(set(by_role) == {"github-api", "github-public-render"}, f"{name}: roles")
    api_artifact = by_role["github-api"]
    render_artifact = by_role["github-public-render"]
    observations = [artifact.document["metadata"]["veritrail_observation"] for artifact in artifacts]
    require(
        {item["collection_session_id"] for item in observations} == {result.collection_session_id},
        f"{name}: session identity drift",
    )
    require(
        {item["plan_digest"] for item in observations} == {plan["seal"]["digest"]},
        f"{name}: plan identity drift",
    )
    require(
        len({item["request_seal_digest"] for item in observations}) == 2,
        f"{name}: request identities collapsed",
    )
    require(api_artifact.document["facts"]["commit"]["sha"] == TARGET_SHA, f"{name}: API SHA")

    facts = render_artifact.document["facts"]
    requested_path = f"/NoctilumeDev/VeriTrail/blob/{TARGET_SHA}/{case['repository_path']}"
    navigation = facts["navigation"]
    require(navigation["top_level_http_status"] == 200, f"{name}: HTTP status")
    require(navigation["requested_url"]["path"] == requested_path, f"{name}: requested URL")
    require(navigation["final_url"]["path"] == requested_path, f"{name}: final URL")
    scope = facts["content"]["scope"]
    require(scope["usable"] is True and scope["observed_count"] == 1, f"{name}: scope")
    window = facts["content"]["window"]
    sample_digests = window["sample_digests"]
    require(
        window["samples_stable"] is True
        and len(sample_digests) == 3
        and len(set(sample_digests)) == 1,
        f"{name}: unstable samples",
    )
    markers = window["stable_facts"]["literal_markers"]
    require(
        len(markers) == 1
        and markers[0]["literal"] == MARKER
        and markers[0]["rendered_text_occurrences"] >= 1,
        f"{name}: marker",
    )
    require(not facts["conflicts"], f"{name}: conflicts")
    collection = render_artifact.document["metadata"]["github_public_render_collection"]
    require(collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT", f"{name}: access mode")
    require(not collection["errors"], f"{name}: errors")
    require(not collection["cleanup_errors"], f"{name}: cleanup errors")
    require(not collection["coverage_reasons"], f"{name}: coverage reasons")
    require(collection["response_body_observation"]["active_streams"] == 0, f"{name}: active streams")

    report = create_acceptance_bundle_from_imported(
        plan=plan,
        imported_evidence=list(artifacts),
        output=output / "acceptance-bundle",
        acceptance_id=f"r1-evidence-schema-correction-candidate-{name}",
        execution_status="COMPLETED",
    )
    require(report["verdict"] == "PASS", f"{name}: expected PASS")
    return {
        "name": name,
        "repository_path": case["repository_path"],
        "viewport": case["viewport"],
        "marker": MARKER,
        "marker_occurrences": markers[0]["rendered_text_occurrences"],
        "plan_digest": plan["seal"]["digest"],
        "collection_session_id": result.collection_session_id,
        "collection_order": list(result.collection_order),
        "handoff_digest": handoff_manifest_digest(handoff),
        "api_evidence_sha256": api_artifact.sha256,
        "render_facts_digest": render_artifact.document["metadata"]["veritrail_observation"]["facts_digest"],
        "render_evidence_sha256": render_artifact.sha256,
        "sample_digest": sample_digests[0],
        "verdict": report["verdict"],
        "report_sha256": sha256_json(report),
    }


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    require(len(argv) == 2, "usage: script TEMPLATE_ROOT OUTPUT_ROOT")
    template_root = Path(argv[0]).resolve()
    output_root = Path(argv[1]).resolve()
    require(not output_root.exists(), f"refusing to overwrite: {output_root}")
    require(not os.environ.get("PYTHONPATH"), "PYTHONPATH must be unset")
    for name in ("GITHUB_TOKEN", "GH_TOKEN", "VERITRAIL_GITHUB_TOKEN"):
        require(not os.environ.get(name), f"{name} must be unset")
    plans = [build_plan(template_root / case["template"], case) for case in CASES]
    for plan in plans:
        verify_sealed_acceptance_plan(plan)
    output_root.mkdir(parents=True)
    results = [
        run_case(output_root=output_root, case=case, plan=plan)
        for case, plan in zip(CASES, plans, strict=True)
    ]
    summary = {
        "schema_version": "0.1",
        "acceptance_kind": ACCEPTANCE_KIND,
        "target_commit_sha": TARGET_SHA,
        "trust_boundary": "ONE_GITHUB_TRUST_DOMAIN_THREE_INDEPENDENT_PAIRED_SESSIONS",
        "temporal_semantics": "EACH_PAIR_SERIAL_NOT_ATOMIC_THREE_PAIRS_INDEPENDENT",
        "cases": results,
    }
    envelope = {**summary, "summary_digest": sha256_json(summary)}
    (output_root / "summary.json").write_bytes(canonical_json_bytes(envelope) + b"\n")
    print(json.dumps(envelope, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
