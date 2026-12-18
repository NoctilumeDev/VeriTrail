from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff_contracts import handoff_manifest_digest


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-post-admission-readme-status-sync-readback-output-0c2ab31"
)
WORKTREE = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-post-admission-readme-status-sync-readback-0c2ab31"
)
ASSET_ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-post-admission-readme-status-sync-readback-assets-0c2ab31"
)

SHA = "0c2ab31671a89b7c96fb5a44c390c85e7820c8c5"
BASE_SHA = "67814636e71247d2ac0ba9b3e11e2a484c4aca9c"
PATCH_HEAD = "c314d0f8a707a31f2e8393d20bd0bdec1af92295"
TREE = "ccc8a8f49aec2c976c9996c952542b25015a4565"
PLAN_ID = "r1-post-admission-readme-status-sync-readback"
MARKER = (
    "R1_POST_ADMISSION_REVIEW_SLICE_INPUT_OBLIGATION_CLOSURE_PRECONTRACT_AUDITED / "
    "R1_REVIEW_SLICE_INPUT_OBLIGATION_CLOSURE_CONTRACT_NOT_STARTED"
)
KIND = "R1_POST_ADMISSION_README_STATUS_SYNC_PAIRED_READBACK"
SUMMARY = "r1-post-admission-readme-status-sync-paired-readback-summary.json"
MANIFEST = "r1-post-admission-readme-status-sync-readback-manifest.json"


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


def blob_sha1(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def main() -> int:
    require(git("rev-parse", "HEAD") == SHA, "worktree SHA drifted")
    require(git("status", "--porcelain") == "", "worktree is not clean")
    require(
        git("rev-list", "--parents", "-n", "1", "HEAD").split()
        == [SHA, BASE_SHA, PATCH_HEAD],
        "status-sync merge ancestry drifted",
    )
    require(git("rev-parse", "HEAD^{tree}") == TREE, "status-sync merge tree drifted")
    require(git("rev-parse", f"{PATCH_HEAD}^{{tree}}") == TREE, "status-sync head tree drifted")
    require(
        git("diff", "--name-only", f"{BASE_SHA}..HEAD").splitlines() == ["README.md"],
        "status-sync changed-file scope drifted",
    )
    require(
        git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.dot")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.dot")
        and git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.svg")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.svg"),
        "architecture assets changed without a topology claim",
    )

    root = ROOT / "readme"
    summary_raw = (root / SUMMARY).read_bytes()
    summary = json.loads(summary_raw)
    require(
        summary_raw == canonical_json_bytes(summary) + b"\n",
        "readback summary is not canonical",
    )
    plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
    report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
    api = read_json(root / "github-api.json")
    render = read_json(root / "github-public-render.json")
    handoff = read_json(root / "github-evidence-handoff.json")
    verify_sealed_acceptance_plan(plan)

    require(plan["plan_id"] == summary["plan_id"] == PLAN_ID, "Plan identity drifted")
    require(plan["seal"]["digest"] == summary["plan_digest"], "Plan digest drifted")
    require(sha256_json(api) == summary["api_evidence_sha256"], "API digest drifted")
    require(sha256_json(render) == summary["render_evidence_sha256"], "Render digest drifted")
    require(sha256_json(report) == summary["report_sha256"], "report digest drifted")
    require(handoff_manifest_digest(handoff) == summary["handoff_digest"], "handoff digest drifted")
    require(report["acceptance_id"] == PLAN_ID, "report identity drifted")
    require(report["verdict"] == "PASS", "report is not PASS")
    require(report["execution_status"] == "COMPLETED", "execution is not complete")
    require(report["missing_evidence"] == [], "report retains missing Evidence")
    require(all(item["status"] == "PASS" for item in report["rule_results"]), "report retains a non-PASS rule")

    require(summary["acceptance_kind"] == KIND, "acceptance kind drifted")
    require(summary["boundary"] == "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT", "boundary drifted")
    require(summary["target_label"] == "README_CURRENT_STATUS", "target label drifted")
    require(summary["target_commit_sha"] == SHA, "exact SHA drifted")
    require(summary["repository_path"] == "README.md", "repository path drifted")
    require(summary["literal_marker"] == MARKER, "marker drifted")
    require(summary["marker_occurrences"] == 1, "marker is absent or non-unique")
    require(summary["viewport_profile"] == "DESKTOP_1365X768", "viewport drifted")
    require(summary["top_level_http_status"] == 200, "HTTP status drifted")
    require(summary["requested_equals_final"] is True, "requested/final URL drifted")
    require(summary["samples_stable"] is True, "samples are unstable")
    require(summary["api_coverage"] == summary["render_coverage"] == "COMPLETE", "coverage is not complete")
    require(
        all(summary[key] == 0 for key in ("active_streams", "cleanup_errors", "coverage_reasons", "conflicts")),
        "readback retains an observation defect",
    )
    require(summary["verdict"] == "PASS", "summary is not PASS")
    require(
        summary["installed_versions"]
        == {"veritrail": "0.13.0", "veritrail-github-evidence": "0.1.0"},
        "installed versions drifted",
    )

    api_observation = api["metadata"]["veritrail_observation"]
    render_observation = render["metadata"]["veritrail_observation"]
    api_collection = api["metadata"]["github_collection"]
    render_collection = render["metadata"]["github_public_render_collection"]
    navigation = render["facts"]["navigation"]
    window = render["facts"]["content"]["window"]
    body = render_collection["response_body_observation"]
    exact_path = f"/NoctilumeDev/VeriTrail/blob/{SHA}/README.md"

    require(api_collection["access_mode"] == "ANONYMOUS", "API was not anonymous")
    require(api_collection["visibility"] == "PUBLIC", "API visibility drifted")
    require(api_collection["errors"] == [], "API retains errors")
    require(
        all(probe["http_status"] == 200 and probe["outcome"] == "SUCCESS" for probe in api_collection["probes"]),
        "API retains an unsuccessful probe",
    )
    require(api["facts"]["commit"]["sha"] == SHA, "API commit drifted")
    require(api["facts"]["conflicts"] == [], "API retains conflicts")
    require(render_collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT", "Render was not fresh anonymous")
    require(render_collection["errors"] == [], "Render retains errors")
    require(render_collection["coverage_reasons"] == [], "Render retains coverage reasons")
    require(render_collection["cleanup_errors"] == [], "Render retains cleanup errors")
    require(render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, "Render commit drifted")
    require(navigation["requested_url"]["path"] == exact_path, "requested URL drifted")
    require(navigation["final_url"]["path"] == exact_path, "final URL drifted")
    require(render["facts"]["conflicts"] == [], "Render retains conflicts")
    require(
        render["facts"]["content"]["scope"]
        == {"observed_count": 1, "profile": "GITHUB_MARKDOWN_FILE", "usable": True},
        "scope drifted",
    )
    require(
        len(window["sample_digests"]) == 3
        and len(set(window["sample_digests"])) == 1
        and window["truncations"] == [],
        "samples drifted",
    )
    require(
        window["stable_facts"]["literal_markers"]
        == [{"literal": MARKER, "rendered_text_occurrences": 1}],
        "marker observation drifted",
    )
    require(body["failure"] is None, "response-body observation failed")
    require(body["active_streams"] == 0, "response-body observation retains active streams")
    require(body["delivered_response_body_bytes"] == body["total_response_body_bytes"], "response byte accounting drifted")
    require(
        api_observation["plan_digest"]
        == render_observation["plan_digest"]
        == summary["plan_digest"],
        "Plan binding drifted",
    )
    require(
        api_observation["collection_session_id"]
        == render_observation["collection_session_id"]
        == summary["collection_session_id"],
        "session binding drifted",
    )
    require(api_observation["coverage"] == render_observation["coverage"] == "COMPLETE", "Evidence coverage drifted")

    readme = (WORKTREE / "README.md").read_bytes()
    readme_blob = blob_sha1(readme)
    require(readme_blob == git("rev-parse", "HEAD:README.md"), "README bytes drifted")
    expected_wheels = {
        "veritrail-0.13.0-py3-none-any.whl": "95cb00c08fa4a29c21c798c7ca5a8200bb83f71cd11b31b1dea01c19ec5a8a04",
        "veritrail_github_evidence-0.1.0-py3-none-any.whl": "dcb788ec00eaf29c76e7b4a61d039a85e5fee0497703f8b97e4535ecf5a54caf",
    }
    assets = []
    for path in sorted(ASSET_ROOT.iterdir(), key=lambda item: item.name):
        if not path.is_file():
            continue
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if path.name in expected_wheels:
            require(digest == expected_wheels[path.name], f"{path.name} identity drifted")
        assets.append({"name": path.name, "bytes": len(data), "sha256": digest})

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": "R1_POST_ADMISSION_README_STATUS_SYNC_READBACK",
        "boundary": "ANONYMOUS_EXACT_SHA_INSTALLED_PRODUCT",
        "status_sync": {
            "pull_request": 178,
            "base": BASE_SHA,
            "head": PATCH_HEAD,
            "merge": SHA,
            "tree": TREE,
            "qualifying_public_ci": {"run_id": 35697228947, "attempt": 1, "result": "SUCCESS", "jobs": "11/11"},
            "exact_main_public_ci": {"run_id": 35698804924, "attempt": 1, "result": "SUCCESS", "jobs": "11/11"},
            "exact_main_browser_smoke": {"run_id": 35698804901, "attempt": 1, "result": "SUCCESS", "jobs": "1/1"},
        },
        "readback": {
            "plan_id": PLAN_ID,
            "plan_digest": summary["plan_digest"],
            "collection_session_id": summary["collection_session_id"],
            "handoff_digest": summary["handoff_digest"],
            "api_evidence_sha256": summary["api_evidence_sha256"],
            "render_evidence_sha256": summary["render_evidence_sha256"],
            "report_sha256": summary["report_sha256"],
            "summary_sha256_bytes": hashlib.sha256(summary_raw).hexdigest(),
            "marker": MARKER,
            "marker_occurrences": 1,
            "verdict": "PASS",
        },
        "readme": {
            "bytes": len(readme),
            "sha256": hashlib.sha256(readme).hexdigest(),
            "git_blob_sha1": readme_blob,
        },
        "assets": assets,
        "architecture_assets_unchanged": True,
        "result": "PASS",
    }
    raw = canonical_json_bytes(manifest) + b"\n"
    output = ROOT / MANIFEST
    output.write_bytes(raw)
    print(
        json.dumps(
            {
                "manifest_path": str(output),
                "sha256_json": sha256_json(manifest),
                "sha256_bytes": hashlib.sha256(raw).hexdigest(),
                "result": "PASS",
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
