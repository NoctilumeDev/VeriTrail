from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-relation-observation-implementation-readback-output-49b7cbc"
)
SHA = "49b7cbc877049377f78f2c845db75ad89ec189a1"
KIND = (
    "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_"
    "IMPLEMENTATION_CANDIDATE_READBACK"
)
SUMMARY = (
    "r1-relation-observation-composition-qualification-"
    "implementation-candidate-summary.json"
)
TARGETS = (
    (
        "README",
        "readme",
        "r1-roq-impl-candidate-readback-readme",
        "README.md",
        "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FREEZE_CANDIDATE",
    ),
    (
        "DOCUMENT_178",
        "doc-178-v2",
        "r1-roq-impl-candidate-readback-doc178-v2",
        "docs/178-r1-relation-observation-composition-qualification-implementation-freeze-candidate.md",
        "R1 Relation Observation / Composition Qualification 实现冻结候选",
    ),
    (
        "MILESTONES",
        "milestones",
        "r1-roq-impl-candidate-readback-milestones",
        "docs/milestones.md",
        "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FREEZE_CANDIDATE",
    ),
)


def require(condition: object, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_bytes())
    require(isinstance(value, dict), f"{path} is not a JSON object")
    return value


def main() -> int:
    rows: list[dict[str, Any]] = []
    summary_bytes: list[bytes] = []
    sessions: set[str] = set()
    plan_ids: set[str] = set()
    plan_digests: set[str] = set()

    for label, directory, plan_id, repository_path, marker in TARGETS:
        root = ROOT / directory
        raw = (root / SUMMARY).read_bytes()
        summary = json.loads(raw)
        require(
            raw == canonical_json_bytes(summary) + b"\n",
            f"{label} summary is not canonical",
        )

        plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
        report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
        api = read_json(root / "github-api.json")
        render = read_json(root / "github-public-render.json")
        verify_sealed_acceptance_plan(plan)

        require(plan["plan_id"] == plan_id, f"{label} Plan identity drifted")
        require(summary["plan_id"] == plan_id, f"{label} summary Plan identity drifted")
        require(
            plan["seal"]["digest"] == summary["plan_digest"],
            f"{label} Plan digest drifted",
        )
        require(
            sha256_json(report) == summary["report_sha256"],
            f"{label} report digest drifted",
        )
        require(report["acceptance_id"] == plan_id, f"{label} report identity drifted")
        require(report["verdict"] == "PASS", f"{label} report is not PASS")
        require(
            report["execution_status"] == "COMPLETED",
            f"{label} execution is not complete",
        )
        require(report["missing_evidence"] == [], f"{label} retains missing Evidence")
        require(
            all(item["status"] == "PASS" for item in report["rule_results"]),
            f"{label} retains a non-PASS rule",
        )

        require(summary["acceptance_kind"] == KIND, f"{label} acceptance kind drifted")
        require(
            summary["boundary"] == "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT",
            f"{label} boundary drifted",
        )
        require(summary["target_label"] == label, f"{label} target label drifted")
        require(summary["target_commit_sha"] == SHA, f"{label} exact SHA drifted")
        require(summary["repository_path"] == repository_path, f"{label} repository path drifted")
        require(summary["literal_marker"] == marker, f"{label} marker drifted")
        require(summary["marker_occurrences"] == 1, f"{label} marker is absent or non-unique")
        require(summary["viewport_profile"] == "DESKTOP_1365X768", f"{label} viewport drifted")
        require(summary["top_level_http_status"] == 200, f"{label} top-level HTTP status drifted")
        require(summary["requested_equals_final"] is True, f"{label} requested/final URL drifted")
        require(summary["samples_stable"] is True, f"{label} samples are not stable")
        require(
            summary["api_coverage"] == summary["render_coverage"] == "COMPLETE",
            f"{label} coverage is not complete",
        )
        require(
            all(
                summary[key] == 0
                for key in (
                    "active_streams",
                    "cleanup_errors",
                    "coverage_reasons",
                    "conflicts",
                )
            ),
            f"{label} retains an observation defect",
        )
        require(summary["verdict"] == "PASS", f"{label} summary verdict is not PASS")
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

        require(api["facts"]["commit"]["sha"] == SHA, f"{label} API commit drifted")
        require(api["facts"]["conflicts"] == [], f"{label} API retains conflicts")
        require(api_collection["access_mode"] == "ANONYMOUS", f"{label} API was not anonymous")
        require(api_collection["errors"] == [], f"{label} API retains errors")
        require(
            all(
                probe["http_status"] == 200 and probe["outcome"] == "SUCCESS"
                for probe in api_collection["probes"]
            ),
            f"{label} API retains an unsuccessful probe",
        )
        require(
            render["facts"]["target"]["source_coordinates"]["target_commit_sha"]
            == SHA,
            f"{label} Render commit drifted",
        )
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
            and len(set(window["sample_digests"])) == 1,
            f"{label} sample digests drifted",
        )
        require(window["truncations"] == [], f"{label} retains truncations")
        require(
            window["stable_facts"]["literal_markers"]
            == [{"literal": marker, "rendered_text_occurrences": 1}],
            f"{label} marker observation drifted",
        )
        require(
            render_collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT",
            f"{label} Render was not fresh anonymous",
        )
        require(render_collection["errors"] == [], f"{label} Render retains errors")
        require(render_collection["coverage_reasons"] == [], f"{label} Render retains coverage reasons")
        require(render_collection["cleanup_errors"] == [], f"{label} Render retains cleanup errors")
        require(body["failure"] is None, f"{label} response-body observation failed")
        require(body["active_streams"] == 0, f"{label} retains active streams")
        require(
            body["delivered_response_body_bytes"] == body["total_response_body_bytes"],
            f"{label} response byte accounting drifted",
        )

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
        require(
            api_observation["coverage"] == render_observation["coverage"] == "COMPLETE",
            f"{label} Evidence coverage drifted",
        )
        require(summary["collection_session_id"] not in sessions, f"{label} session was reused")
        require(plan_id not in plan_ids, f"{label} Plan id was reused")
        require(summary["plan_digest"] not in plan_digests, f"{label} Plan digest was reused")
        sessions.add(summary["collection_session_id"])
        plan_ids.add(plan_id)
        plan_digests.add(summary["plan_digest"])
        summary_bytes.append(raw)
        rows.append(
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
                "summary_sha256": hashlib.sha256(raw).hexdigest(),
                "render_facts_digest": render_observation["facts_digest"],
                "sample_digests": window["sample_digests"],
                "verdict": summary["verdict"],
            }
        )

    first_failure_root = ROOT / "doc-178"
    first_failure_api_path = first_failure_root / "github-api.json"
    first_failure_render_path = first_failure_root / "github-public-render.json"
    first_failure_api_raw = first_failure_api_path.read_bytes()
    first_failure_render_raw = first_failure_render_path.read_bytes()
    first_failure_api = json.loads(first_failure_api_raw)
    first_failure_render = json.loads(first_failure_render_raw)
    first_failure_api_observation = first_failure_api["metadata"][
        "veritrail_observation"
    ]
    first_failure_render_observation = first_failure_render["metadata"][
        "veritrail_observation"
    ]
    first_failure_collection = first_failure_api["metadata"]["github_collection"]
    first_failure_probe = first_failure_collection["probes"][0]
    require(
        first_failure_api_observation["coverage"] == "ERROR",
        "doc178 first failure API coverage drifted",
    )
    require(
        first_failure_render_observation["coverage"] == "COMPLETE",
        "doc178 first failure Render coverage drifted",
    )
    require(
        first_failure_api_observation["collection_session_id"]
        == first_failure_render_observation["collection_session_id"],
        "doc178 first failure session binding drifted",
    )
    require(
        first_failure_collection["access_mode"] == "ANONYMOUS",
        "doc178 first failure API was not anonymous",
    )
    require(
        first_failure_collection["errors"]
        == [
            {
                "code": "COLLECTION_BUDGET_EXHAUSTED",
                "http_status": 403,
                "probe_id": "repository",
            }
        ],
        "doc178 first failure classification drifted",
    )
    require(
        first_failure_probe["outcome"] == "COLLECTION_BUDGET_EXHAUSTED"
        and first_failure_probe["http_status"] == 403,
        "doc178 first failure probe outcome drifted",
    )
    require(
        first_failure_probe["rate_limit_metadata_if_available"]
        == {
            "limit": 60,
            "remaining": 0,
            "reset_epoch_seconds": 1789986741,
            "resource": "core",
            "used": 60,
        },
        "doc178 first failure anonymous quota metadata drifted",
    )

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": KIND,
        "implementation": {
            "contract_freeze_main": "65bdfa0a05f96693a7df9a1a86e27ecdb503b875",
            "original_head": "015bf8f19ca1269933749c53f67eebe33186bc58",
            "original_failed_public_ci": {
                "run_id": 35569800950,
                "attempt": 1,
                "result": "FAILURE",
                "python_310_collector_error_root_cause": "UNKNOWN",
                "python_313_failure_attribution": "PRE_EXISTING_FIXTURE_RACE",
            },
            "independent_maintenance_pull_request": 166,
            "maintenance_head": "189abdfdf73a6b5b2f9e462b81f1b19b9fae8f94",
            "maintenance_exact_main": "43fd5d3368f962677722d09d962718bced306449",
            "qualification_head": "4bcba01dbdc7fb57c34451d154be8ef8f52bfb87",
            "qualifying_public_ci": {
                "run_id": 35577081157,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "merge_exact_main": "3b4a55cad4e4f093c27dd8e9736d24d3b905dd54",
            "exact_main_public_ci": {
                "run_id": 35578893674,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_browser_smoke": {
                "run_id": 35578893670,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "candidate": {
            "pull_request": 167,
            "head": "8b9dd79e3397b663b90bafae5119d76462951153",
            "qualifying_public_ci": {
                "run_id": 35584243147,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main": SHA,
            "public_ci": {
                "run_id": 35585937377,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "browser_smoke": {
                "run_id": 35585937328,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "readback_harness_history": [
            {
                "target": "README",
                "plan_id": "r1-roq-impl-candidate-readback-readme",
                "collection_session_id": rows[0]["collection_session_id"],
                "wrapper_result": "ERROR",
                "underlying_acceptance_execution_status": "COMPLETED",
                "underlying_acceptance_verdict": "PASS",
                "classification": "HARNESS_POSTPROCESS_CLEANUP_FILENAME_MISMATCH",
                "detail": (
                    "After the canonical implementation-candidate summary was written, "
                    "the wrapper attempted to unlink a legacy intermediate filename that "
                    "the selected immutable probe does not create. The original output was "
                    "preserved, no readback was rerun, and this verifier independently "
                    "revalidates the sealed Plan, session, Evidence, report, and summary."
                ),
            }
        ],
        "readback_first_failures": [
            {
                "target": "DOCUMENT_178",
                "plan_id": "r1-roq-impl-candidate-readback-doc178",
                "plan_digest": first_failure_api_observation["plan_digest"],
                "collection_session_id": first_failure_api_observation[
                    "collection_session_id"
                ],
                "api_coverage": "ERROR",
                "render_coverage": "COMPLETE",
                "classification": "ANONYMOUS_GITHUB_API_COLLECTION_BUDGET_EXHAUSTED",
                "http_status": 403,
                "rate_limit": first_failure_probe[
                    "rate_limit_metadata_if_available"
                ],
                "acceptance_bundle_created": False,
                "api_evidence_sha256": hashlib.sha256(
                    first_failure_api_raw
                ).hexdigest(),
                "render_evidence_sha256": hashlib.sha256(
                    first_failure_render_raw
                ).hexdigest(),
                "retry_policy": (
                    "Preserve this session. After the recorded quota reset, use a new "
                    "Plan id, collection session, and output root. A later PASS does not "
                    "rewrite this failure."
                ),
            }
        ],
        "ordered_targets": rows,
        "combined_summary_sha256": hashlib.sha256(b"".join(summary_bytes)).hexdigest(),
        "result": "PASS",
        "effective_state": [
            "R1_RELATION_DERIVATION_FROZEN",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_PRECONTRACT_AUDITED",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_CONTRACT_FROZEN",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_IMPLEMENTED",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FREEZE_CANDIDATE",
            "R1_RELATION_SET_SLICE_COVERAGE_IMPLEMENTATION_NOT_STARTED",
        ],
    }
    output = ROOT / (
        "r1-relation-observation-composition-qualification-"
        "implementation-candidate-readback-manifest.json"
    )
    digest_path = ROOT / (
        "r1-relation-observation-composition-qualification-"
        "implementation-candidate-readback-manifest.sha256"
    )
    require(not output.exists(), "readback manifest already exists")
    require(not digest_path.exists(), "readback manifest digest already exists")
    digest = sha256_json(manifest)
    output.write_bytes(canonical_json_bytes(manifest) + b"\n")
    digest_path.write_text(
        f"{digest}  {output.name}\n", encoding="ascii", newline="\n"
    )
    print(
        json.dumps(
            {
                "manifest": str(output),
                "sha256_json": digest,
                "result": "PASS",
                "targets": rows,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
