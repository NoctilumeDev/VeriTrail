from __future__ import annotations

import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-o0-t0-readback-output-de0fdc6"
)
WORKTREE = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-o0-t0-readback-de0fdc6"
)
SHA = "de0fdc6f01e1c99ae74259abd77640ad39d28038"
KIND = "O0_T0_PUBLIC_PRESENTATION_READBACK"
SUMMARY = "o0-t0-public-presentation-readback-summary.json"
TARGETS = (
    (
        "README",
        "readme",
        "o0-t0-readback-readme",
        "README.md",
        "O0_OPERATIONS_EVIDENCE_CANDIDATE_DIRECTION",
    ),
    (
        "DOCUMENT_180",
        "doc180",
        "o0-t0-readback-doc180",
        "docs/180-o0-operations-evidence-problem-framing.md",
        "O / Operations Evidence O0：运行事实观察的问题定位",
    ),
    (
        "DOCUMENT_181",
        "doc181",
        "o0-t0-readback-doc181",
        "docs/181-t0-test-evidence-problem-framing.md",
        "T / Test Evidence T0：测试事实观察的问题定位",
    ),
    (
        "SYSTEM_MAP_114",
        "system-map",
        "o0-t0-readback-system-map",
        "docs/114-capability-boundary-and-system-map.md",
        "Core 当前没有被前端、后端或数据库名词封闭",
    ),
    (
        "MILESTONES",
        "milestones",
        "o0-t0-readback-milestones",
        "docs/milestones.md",
        "当前串行坐标在本支线关闭后返回 R 的 post-freeze system audit。",
    ),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/114-capability-boundary-and-system-map.md",
    "docs/180-o0-operations-evidence-problem-framing.md",
    "docs/181-t0-test-evidence-problem-framing.md",
    "docs/assets/veritrail-architecture.dot",
    "docs/assets/veritrail-architecture.svg",
    "docs/milestones.md",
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


def git_blob_sha1(data: bytes) -> str:
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def main() -> int:
    require(git("rev-parse", "HEAD") == SHA, "readback worktree SHA drifted")
    require(git("status", "--porcelain") == "", "readback worktree is not clean")

    dot = (WORKTREE / "docs/assets/veritrail-architecture.dot").read_text(
        encoding="utf-8"
    )
    svg_path = WORKTREE / "docs/assets/veritrail-architecture.svg"
    svg = svg_path.read_text(encoding="utf-8")
    ET.parse(svg_path)
    require("bounded runners · read-only plugins" in dot, "DOT label drifted")
    require(
        "bounded runners · read&#45;only plugins" in svg,
        "SVG label drifted",
    )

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
        plan = read_json(root / "acceptance-bundle/sealed-acceptance-plan.json")
        report = read_json(root / "acceptance-bundle/acceptance-report.json")
        render = read_json(root / "github-public-render.json")
        verify_sealed_acceptance_plan(plan)

        require(plan["plan_id"] == plan_id, f"{label} Plan identity drifted")
        require(summary["plan_id"] == plan_id, f"{label} summary Plan drifted")
        require(
            plan["seal"]["digest"] == summary["plan_digest"],
            f"{label} Plan digest drifted",
        )
        require(
            sha256_json(render) == summary["render_evidence_sha256"],
            f"{label} Render Evidence digest drifted",
        )
        require(
            sha256_json(report) == summary["report_sha256"],
            f"{label} report digest drifted",
        )
        require(report["acceptance_id"] == plan_id, f"{label} report id drifted")
        require(report["verdict"] == "PASS", f"{label} report is not PASS")
        require(report["execution_status"] == "COMPLETED", f"{label} not complete")
        require(report["missing_evidence"] == [], f"{label} missing Evidence")
        require(
            all(item["status"] == "PASS" for item in report["rule_results"]),
            f"{label} retained a non-PASS rule",
        )

        require(summary["acceptance_kind"] == KIND, f"{label} kind drifted")
        require(
            summary["boundary"]
            == "ANONYMOUS_PUBLIC_RENDER_EXACT_SHA_INSTALLED_PRODUCT",
            f"{label} boundary drifted",
        )
        require(summary["target_label"] == label, f"{label} target drifted")
        require(summary["target_commit_sha"] == SHA, f"{label} SHA drifted")
        require(summary["repository_path"] == repository_path, f"{label} path drifted")
        require(summary["literal_marker"] == marker, f"{label} marker bytes drifted")
        require(summary["marker_occurrences"] == 1, f"{label} marker is not unique")
        require(summary["viewport_profile"] == "DESKTOP_1365X768", f"{label} viewport drifted")
        require(summary["top_level_http_status"] == 200, f"{label} HTTP drifted")
        require(summary["requested_equals_final"] is True, f"{label} URL drifted")
        require(summary["samples_stable"] is True, f"{label} samples unstable")
        require(summary["render_coverage"] == "COMPLETE", f"{label} incomplete")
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
            f"{label} retained an observation defect",
        )
        require(
            summary["installed_versions"]
            == {"veritrail": "0.13.0", "veritrail-github-evidence": "0.1.0"},
            f"{label} installed versions drifted",
        )

        observation = render["metadata"]["veritrail_observation"]
        collection = render["metadata"]["github_public_render_collection"]
        navigation = render["facts"]["navigation"]
        window = render["facts"]["content"]["window"]
        body = collection["response_body_observation"]
        exact_path = f"/NoctilumeDev/VeriTrail/blob/{SHA}/{repository_path}"
        require(
            render["facts"]["target"]["source_coordinates"]["target_commit_sha"]
            == SHA,
            f"{label} Render commit drifted",
        )
        require(navigation["requested_url"]["path"] == exact_path, f"{label} requested path drifted")
        require(navigation["final_url"]["path"] == exact_path, f"{label} final path drifted")
        require(render["facts"]["conflicts"] == [], f"{label} conflicts retained")
        require(
            len(window["sample_digests"]) == 3
            and len(set(window["sample_digests"])) == 1,
            f"{label} sample digests drifted",
        )
        require(window["truncations"] == [], f"{label} truncations retained")
        require(
            window["stable_facts"]["literal_markers"]
            == [{"literal": marker, "rendered_text_occurrences": 1}],
            f"{label} rendered marker drifted",
        )
        require(
            collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT",
            f"{label} was not fresh anonymous",
        )
        require(collection["errors"] == [], f"{label} errors retained")
        require(collection["coverage_reasons"] == [], f"{label} coverage reasons retained")
        require(collection["cleanup_errors"] == [], f"{label} cleanup errors retained")
        require(body["failure"] is None, f"{label} body observation failed")
        require(body["active_streams"] == 0, f"{label} active streams retained")
        require(
            body["delivered_response_body_bytes"] == body["total_response_body_bytes"],
            f"{label} response byte accounting drifted",
        )
        require(
            observation["plan_digest"] == summary["plan_digest"],
            f"{label} Plan binding drifted",
        )
        require(
            observation["collection_session_id"] == summary["collection_session_id"],
            f"{label} session binding drifted",
        )
        require(summary["collection_session_id"] not in sessions, f"{label} session reused")
        require(plan_id not in plan_ids, f"{label} Plan id reused")
        require(summary["plan_digest"] not in plan_digests, f"{label} Plan digest reused")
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
                "render_evidence_sha256": summary["render_evidence_sha256"],
                "report_sha256": summary["report_sha256"],
                "summary_sha256": hashlib.sha256(raw).hexdigest(),
                "render_facts_digest": observation["facts_digest"],
                "sample_digests": window["sample_digests"],
                "verdict": summary["verdict"],
            }
        )

    file_rows: list[dict[str, str | int]] = []
    for relative in PRESENTATION_FILES:
        data = (WORKTREE / relative).read_bytes()
        expected_blob = git("rev-parse", f"HEAD:{relative}")
        actual_blob = git_blob_sha1(data)
        require(actual_blob == expected_blob, f"{relative} worktree bytes drifted")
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
        "manifest_kind": KIND,
        "boundary": "PUBLIC_PRESENTATION_ONLY",
        "publication": {
            "pull_request": 169,
            "head": "23898e78043dc70cd26ee5969bb85862621af2c4",
            "qualifying_public_ci": {
                "run_id": 35596301514,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main": SHA,
            "public_ci": {
                "run_id": 35598180537,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "browser_smoke": {
                "run_id": 35598180549,
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "paired_api_readback": {
            "status": "NOT_RUN",
            "reason": "ANONYMOUS_CORE_QUOTA_INSUFFICIENT_BEFORE_ATTEMPT",
            "observed_remaining": 2,
            "required_independent_targets": len(TARGETS),
            "claim_excluded": "PAIRED_API_RENDER_QUALIFICATION",
        },
        "ordered_render_targets": rows,
        "presentation_file_identities": file_rows,
        "architecture_checks": {
            "svg_xml": "PASS",
            "dot_svg_label_sync": "PASS",
            "visual_inspection": "PASS",
        },
        "combined_summary_sha256": hashlib.sha256(b"".join(summary_bytes)).hexdigest(),
        "result": "PASS",
        "effective_state": [
            "O0_OPERATIONS_EVIDENCE_CANDIDATE_DIRECTION",
            "T0_TEST_EVIDENCE_CANDIDATE_DIRECTION",
            "PRECONSTRUCTION_NOTE",
            "NO_IMPLEMENTATION_AUTHORITY",
            "R_POST_FREEZE_SYSTEM_AUDIT_IS_CURRENT_SERIAL_COORDINATE",
        ],
    }
    output = ROOT / "o0-t0-public-presentation-readback-manifest.json"
    digest_path = ROOT / "o0-t0-public-presentation-readback-manifest.sha256"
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
                "render_targets": len(rows),
                "presentation_files": len(file_rows),
                "paired_api_status": manifest["paired_api_readback"]["status"],
                "result": "PASS",
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
