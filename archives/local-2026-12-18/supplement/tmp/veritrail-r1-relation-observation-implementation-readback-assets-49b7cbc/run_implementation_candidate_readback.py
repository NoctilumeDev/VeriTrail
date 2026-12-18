from __future__ import annotations

import argparse
import copy
import importlib.util
import json
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import seal_acceptance_plan
from veritrail.canonical import canonical_json_bytes


ACCEPTANCE_KIND = (
    "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_"
    "IMPLEMENTATION_CANDIDATE_READBACK"
)
BOUNDARY = "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT"
SUMMARY_NAME = (
    "r1-relation-observation-composition-qualification-"
    "implementation-candidate-summary.json"
)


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


def readback_plan(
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
        "Does the fresh anonymous installed-product readback retain the "
        f"predeclared exact R1 Relation observation/composition qualification "
        f"implementation-candidate fact for {target_label}?"
    )
    draft["governance"]["drafter_ref"] = f"probe:{plan_id}"
    draft["reproduction_steps"] = [
        "Install the frozen public Core and GitHub Evidence wheels.",
        "Preinstall the matching Chromium for Playwright 1.62.0.",
        "Run a fresh anonymous paired API and public-render readback at the exact implementation-candidate main SHA.",
    ]
    return seal_acceptance_plan(draft)


def run(args: argparse.Namespace) -> dict[str, Any]:
    probe = load_probe(args.probe.resolve())
    original_plan = probe.release_acceptance_plan
    original_bundle = probe.create_acceptance_bundle_from_imported

    def plan_adapter(**kwargs: Any) -> dict[str, Any]:
        return readback_plan(
            original_plan,
            plan_id=args.plan_id,
            target_label=args.target_label,
            **kwargs,
        )

    def bundle_adapter(**kwargs: Any) -> dict[str, Any]:
        kwargs["acceptance_id"] = args.plan_id
        return original_bundle(**kwargs)

    probe.release_acceptance_plan = plan_adapter
    probe.create_acceptance_bundle_from_imported = bundle_adapter
    raw_summary = probe.run(
        output=args.output.resolve(),
        owner="NoctilumeDev",
        repository="VeriTrail",
        target_commit_sha=args.target_commit,
        repository_path=args.repository_path,
        literal_marker=args.literal_marker,
    )

    root = args.output.resolve()
    render = json.loads((root / "github-public-render.json").read_bytes())
    api = json.loads((root / "github-api.json").read_bytes())
    report = json.loads(
        (root / "acceptance-bundle" / "acceptance-report.json").read_bytes()
    )
    collection = render["metadata"]["github_public_render_collection"]
    render_observation = render["metadata"]["veritrail_observation"]
    api_observation = api["metadata"]["veritrail_observation"]
    navigation = render["facts"]["navigation"]
    marker = render["facts"]["content"]["window"]["stable_facts"][
        "literal_markers"
    ][0]

    require(report["acceptance_id"] == args.plan_id, "acceptance identity drifted")
    require(report["verdict"] == "PASS", "candidate readback did not PASS")
    require(
        raw_summary["plan_digest"] == render_observation["plan_digest"],
        "candidate readback plan identity drifted",
    )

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
        "viewport_profile": render["facts"]["target"]["source_coordinates"][
            "viewport_profile"
        ],
        "top_level_http_status": navigation["top_level_http_status"],
        "requested_equals_final": navigation["requested_url"]
        == navigation["final_url"],
        "samples_stable": render["facts"]["content"]["window"][
            "samples_stable"
        ],
        "api_coverage": api_observation["coverage"],
        "render_coverage": render_observation["coverage"],
        "active_streams": collection["response_body_observation"][
            "active_streams"
        ],
        "cleanup_errors": len(collection["cleanup_errors"]),
        "coverage_reasons": len(collection["coverage_reasons"]),
        "conflicts": len(render["facts"]["conflicts"]),
        "plan_digest": raw_summary["plan_digest"],
        "collection_session_id": raw_summary["collection_session_id"],
        "handoff_digest": raw_summary["handoff_digest"],
        "api_evidence_sha256": raw_summary["api_evidence_sha256"],
        "render_evidence_sha256": raw_summary["render_evidence_sha256"],
        "report_sha256": raw_summary["report_sha256"],
        "verdict": report["verdict"],
        "installed_versions": raw_summary["installed_versions"],
    }
    summary_path = root / SUMMARY_NAME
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
