from __future__ import annotations

import argparse
import copy
import importlib.util
import json
from importlib.metadata import version
from pathlib import Path
from typing import Any

import veritrail
import veritrail_github
from veritrail.acceptance_plan import seal_acceptance_plan
from veritrail.acceptance_reporting import create_acceptance_bundle_from_imported
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.public_render_collector import PublicRenderCollector
from veritrail_github.public_render_conformance import verify_public_render_evidence
from veritrail_github.public_render_contracts import derive_public_render_request
from veritrail_github.publisher import publish_evidence


CORE_VERSION = "0.13.0"
PLUGIN_VERSION = "0.1.0"
ACCEPTANCE_KIND = "R1_REVIEW_SLICE_INPUT_OBLIGATION_CONTRACT_FREEZE_RENDER_DIAGNOSTIC"
BOUNDARY = "ANONYMOUS_PUBLIC_RENDER_EXACT_SHA_INSTALLED_PRODUCT"
SUMMARY_NAME = "r1-review-slice-input-obligation-contract-freeze-render-diagnostic-summary.json"


def require(condition: object, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def load_probe(path: Path) -> Any:
    spec = importlib.util.spec_from_file_location("_exact_main_public_probe", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load exact-main public probe")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def render_only_plan(
    original: Any,
    *,
    plan_id: str,
    target_label: str,
    **kwargs: Any,
) -> dict[str, Any]:
    sealed = original(**kwargs)
    draft = copy.deepcopy(sealed)
    draft.pop("seal", None)
    draft["plan_id"] = plan_id
    draft["question"] = (
        "Does a fresh anonymous installed-product public-render observation retain "
        f"the predeclared exact presentation fact for {target_label}?"
    )
    draft["governance"]["drafter_ref"] = f"probe:{plan_id}"
    draft["observation_specs"] = [
        item
        for item in draft["observation_specs"]
        if item["id"] == "github-public-render"
    ]
    draft["evidence_requirements"] = [
        item
        for item in draft["evidence_requirements"]
        if item["id"] == "github-render-evidence"
    ]
    draft["sufficiency_rules"] = [
        item
        for item in draft["sufficiency_rules"]
        if item["id"] == "render-coverage-complete"
    ]
    draft["integrity_rules"] = []
    draft["assertions"] = [
        item
        for item in draft["assertions"]
        if item["id"] in {"render-requested-url-retained", "readme-marker-retained"}
    ]
    draft["assertions"][1]["id"] = "literal-marker-retained"
    draft["change_scope"] = {
        "level": "L0_DOCUMENTATION_ONLY",
        "owner": "r1-review-slice-input-obligation-contract-freeze-diagnostic",
        "consumers": ["public-presentation"],
    }
    draft["reproduction_steps"] = [
        "Install the frozen public Core and GitHub Evidence wheels.",
        "Preinstall the matching Chromium for Playwright 1.62.0.",
        "Run a fresh anonymous public-render observation at the exact main SHA.",
    ]
    return seal_acceptance_plan(draft)


def run(args: argparse.Namespace) -> dict[str, Any]:
    require(not args.output.exists(), "public-render readback output already exists")
    probe = load_probe(args.probe.resolve())
    repository_root = args.probe.resolve().parents[1]
    for module, label in (
        (veritrail, "Core"),
        (veritrail_github, "GitHub Evidence plugin"),
    ):
        module_path = Path(module.__file__).resolve()
        require(
            not module_path.is_relative_to(repository_root),
            f"{label} was imported from the checkout instead of an installed artifact",
        )
    require(version("veritrail") == CORE_VERSION, "installed Core version drifted")
    require(
        version("veritrail-github-evidence") == PLUGIN_VERSION,
        "installed plugin version drifted",
    )

    plan = render_only_plan(
        probe.release_acceptance_plan,
        plan_id=args.plan_id,
        target_label=args.target_label,
        owner="NoctilumeDev",
        repository="VeriTrail",
        target_commit_sha=args.target_commit,
        repository_path=args.repository_path,
        literal_marker=args.literal_marker,
    )
    request = derive_public_render_request(
        plan,
        "github-public-render",
        f"{args.plan_id}-render",
    )
    result = PublicRenderCollector().collect(plan, request)
    verify_public_render_evidence(plan, request, result.artifact)
    args.output.mkdir(parents=True)
    artifact_path = args.output / "github-public-render.json"
    publish_evidence(artifact_path, result.artifact)
    report = create_acceptance_bundle_from_imported(
        plan=plan,
        imported_evidence=[result.artifact],
        output=args.output / "acceptance-bundle",
        acceptance_id=args.plan_id,
        execution_status="COMPLETED",
    )

    document = result.artifact.document
    observation = document["metadata"]["veritrail_observation"]
    collection = document["metadata"]["github_public_render_collection"]
    navigation = document["facts"]["navigation"]
    window = document["facts"]["content"]["window"]
    marker = window["stable_facts"]["literal_markers"][0]
    body = collection["response_body_observation"]

    require(report["verdict"] == "PASS", "public-render readback did not PASS")
    require(
        all(item["status"] == "PASS" for item in report["rule_results"]),
        "public-render readback retained a non-PASS rule",
    )
    require(observation["coverage"] == "COMPLETE", "render coverage is not complete")
    require(marker["rendered_text_occurrences"] == 1, "marker is not unique")
    require(collection["errors"] == [], "render collection retained errors")
    require(collection["coverage_reasons"] == [], "render retained coverage reasons")
    require(collection["cleanup_errors"] == [], "render retained cleanup errors")
    require(body["failure"] is None, "response-body observation failed")
    require(body["active_streams"] == 0, "render retained active streams")

    summary = {
        "schema_version": "0.1",
        "acceptance_kind": ACCEPTANCE_KIND,
        "boundary": BOUNDARY,
        "target_label": args.target_label,
        "plan_id": args.plan_id,
        "target_commit_sha": args.target_commit,
        "repository_path": args.repository_path,
        "literal_marker": args.literal_marker,
        "marker_occurrences": marker["rendered_text_occurrences"],
        "viewport_profile": document["facts"]["target"]["source_coordinates"][
            "viewport_profile"
        ],
        "top_level_http_status": navigation["top_level_http_status"],
        "requested_equals_final": navigation["requested_url"] == navigation["final_url"],
        "samples_stable": window["samples_stable"],
        "render_coverage": observation["coverage"],
        "active_streams": body["active_streams"],
        "cleanup_errors": len(collection["cleanup_errors"]),
        "coverage_reasons": len(collection["coverage_reasons"]),
        "conflicts": len(document["facts"]["conflicts"]),
        "plan_digest": plan["seal"]["digest"],
        "collection_session_id": observation["collection_session_id"],
        "render_evidence_sha256": result.artifact.sha256,
        "report_sha256": sha256_json(report),
        "verdict": report["verdict"],
        "installed_versions": {
            "veritrail": CORE_VERSION,
            "veritrail-github-evidence": PLUGIN_VERSION,
        },
    }
    summary_path = args.output / SUMMARY_NAME
    summary_path.write_bytes(canonical_json_bytes(summary) + b"\n")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--plan-id", required=True)
    parser.add_argument("--target-label", required=True)
    parser.add_argument("--target-commit", required=True)
    parser.add_argument("--repository-path", required=True)
    parser.add_argument("--literal-marker", required=True)
    args = parser.parse_args()
    print(json.dumps(run(args), ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
