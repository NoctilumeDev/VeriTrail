from __future__ import annotations

import json
import sys
from pathlib import Path

from veritrail.canonical import canonical_json_bytes, sha256_json


TARGET_SHA = "eb75d360b828fd45007be9f94892e4101af27e50"
ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-relation-readback-gate-eb75d36"
)
OUT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-relation-readback-assets-eb75d36\candidate-gate-manifest.json"
)
PAGES = (
    ("README", "readme", "README.md", "R1_RELATION_DERIVATION_FREEZE_CANDIDATE"),
    (
        "doc-171",
        "doc-171",
        "docs/171-r1-relation-derivation-implementation-freeze-candidate.md",
        "R1 Relation Derivation 实现冻结候选",
    ),
    (
        "milestones",
        "milestones",
        "docs/milestones.md",
        "R1_RELATION_DERIVATION_FREEZE_CANDIDATE",
    ),
)


def require(value: object, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def main() -> int:
    records = []
    for label, directory, repository_path, marker in PAGES:
        root = ROOT / directory
        summary = json.loads((root / "r1-relation-candidate-summary.json").read_text("utf-8"))
        api = json.loads((root / "github-api.json").read_text("utf-8"))
        render = json.loads((root / "github-public-render.json").read_text("utf-8"))
        api_observation = api["metadata"]["veritrail_observation"]
        render_observation = render["metadata"]["veritrail_observation"]
        collection = render["metadata"]["github_public_render_collection"]
        facts = render["facts"]
        window = facts["content"]["window"]
        literal_markers = window["stable_facts"]["literal_markers"]
        expected_path = f"/NoctilumeDev/VeriTrail/blob/{TARGET_SHA}/{repository_path}"

        require(summary["target_commit_sha"] == TARGET_SHA, f"{label}: summary SHA drift")
        require(summary["verdict"] == "PASS", f"{label}: Core verdict drift")
        require(api_observation["coverage"] == "COMPLETE", f"{label}: P1 incomplete")
        require(render_observation["coverage"] == "COMPLETE", f"{label}: P2 incomplete")
        require(
            api_observation["collection_session_id"]
            == render_observation["collection_session_id"]
            == summary["collection_session_id"],
            f"{label}: session drift",
        )
        require(facts["navigation"]["top_level_http_status"] == 200, f"{label}: HTTP status")
        require(facts["navigation"]["requested_url"]["path"] == expected_path, f"{label}: requested path")
        require(facts["navigation"]["final_url"]["path"] == expected_path, f"{label}: final path")
        require(facts["content"]["scope"]["observed_count"] == 1, f"{label}: scope count")
        require(facts["content"]["scope"]["usable"] is True, f"{label}: scope unusable")
        require(window["samples_stable"] is True, f"{label}: unstable samples")
        require(len(window["sample_digests"]) == 3, f"{label}: sample count")
        require(len(set(window["sample_digests"])) == 1, f"{label}: sample drift")
        require(
            literal_markers
            == [{"literal": marker, "rendered_text_occurrences": 1}],
            f"{label}: marker drift",
        )
        require(facts["conflicts"] == [], f"{label}: conflicts")
        require(collection["errors"] == [], f"{label}: errors")
        require(collection["cleanup_errors"] == [], f"{label}: cleanup errors")
        require(collection["coverage_reasons"] == [], f"{label}: coverage reasons")
        require(collection["network_summary"]["affects_coverage_count"] == 0, f"{label}: network coverage")
        require(collection["response_body_observation"]["failure"] is None, f"{label}: body failure")
        require(collection["response_body_observation"]["active_streams"] == 0, f"{label}: active streams")

        records.append(
            {
                "label": label,
                "repository_path": repository_path,
                "marker": marker,
                "summary": summary,
                "render_facts_digest": render_observation["facts_digest"],
                "sample_digest": window["sample_digests"][0],
            }
        )

    manifest = {
        "schema_version": "r1-relation-candidate-readback-manifest/0.1",
        "target_commit_sha": TARGET_SHA,
        "readbacks": records,
    }
    OUT.write_bytes(canonical_json_bytes(manifest) + b"\n")
    print(json.dumps({"manifest_sha256": sha256_json(manifest), **manifest}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
