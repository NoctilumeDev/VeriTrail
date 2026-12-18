from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-relation-observation-qualification-freeze-readback-output-672a1c1"
)
SHA = "672a1c121aa3f2fb4cd89cb211b9acc7569f479f"
KIND = (
    "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_"
    "FREEZE_PUBLICATION_READBACK"
)
SUMMARY = (
    "r1-relation-observation-composition-qualification-"
    "freeze-publication-summary.json"
)
TARGETS = (
    (
        "README",
        "readme",
        "r1-roq-freeze-publication-readback-readme",
        "README.md",
        "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FROZEN",
    ),
    (
        "DOCUMENT_179",
        "doc179",
        "r1-roq-freeze-publication-readback-doc179",
        "docs/179-r1-relation-observation-composition-qualification-freeze-publication.md",
        "R1 Relation Observation / Composition Qualification 实现冻结发布",
    ),
    (
        "MILESTONES",
        "milestones",
        "r1-roq-freeze-publication-readback-milestones",
        "docs/milestones.md",
        "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FROZEN",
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
            sha256_json(api) == summary["api_evidence_sha256"],
            f"{label} API Evidence digest drifted",
        )
        require(
            sha256_json(render) == summary["render_evidence_sha256"],
            f"{label} Render Evidence digest drifted",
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
        require(summary["repository_path"] == repository_path, f"{label} path drifted")
        require(summary["literal_marker"] == marker, f"{label} marker drifted")
        require(summary["marker_occurrences"] == 1, f"{label} marker is not unique")
        require(summary["viewport_profile"] == "DESKTOP_1365X768", f"{label} viewport drifted")
        require(summary["top_level_http_status"] == 200, f"{label} HTTP status drifted")
        require(summary["requested_equals_final"] is True, f"{label} URL drifted")
        require(summary["samples_stable"] is True, f"{label} samples are unstable")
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
            render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA,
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
        require(render_collection["coverage_reasons"] == [], f"{label} retains coverage reasons")
        require(render_collection["cleanup_errors"] == [], f"{label} retains cleanup errors")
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

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": KIND,
        "candidate_proof_reference": {
            "candidate_exact_main": "49b7cbc877049377f78f2c845db75ad89ec189a1",
            "candidate_readback_manifest_sha256_json": (
                "8017762ce4e975dea0da8f71fa9c8388176d794a73f3c4bc2cdb1934b4798220"
            ),
        },
        "publication": {
            "pull_request": 168,
            "head": "1a27ca44b526372637fb0a7a67a54fa0182c446f",
            "qualifying_public_ci": {
                "run_id": 35590710044,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main": SHA,
            "public_ci": {
                "run_id": 35592499950,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "browser_smoke": {
                "run_id": 35592499949,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "ordered_targets": rows,
        "combined_summary_sha256": hashlib.sha256(b"".join(summary_bytes)).hexdigest(),
        "result": "PASS",
        "effective_state": [
            "R1_RELATION_DERIVATION_FROZEN",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_PRECONTRACT_AUDITED",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_CONTRACT_FROZEN",
            "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FROZEN",
            "R1_RELATION_SET_SLICE_COVERAGE_IMPLEMENTATION_NOT_STARTED",
        ],
    }
    output = ROOT / (
        "r1-relation-observation-composition-qualification-"
        "freeze-publication-readback-manifest.json"
    )
    digest_path = ROOT / (
        "r1-relation-observation-composition-qualification-"
        "freeze-publication-readback-manifest.sha256"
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
                "combined_summary_sha256": manifest["combined_summary_sha256"],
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
