from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

from veritrail.acceptance_evaluation import evaluate_acceptance
from veritrail_github.handoff import import_verified_handoff_evidence
from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff_contracts import handoff_manifest_digest


ASSET_ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ASSET_ROOT / "source.json").read_bytes())
ROOT = ASSET_ROOT / "observations"
WORKTREE = Path(CONFIG["worktree"])
SHA = CONFIG["merge"]
BASE_SHA = CONFIG["base"]
CONTRACT_HEAD = CONFIG["head"]
TREE = CONFIG["tree"]
KIND = "R1_LANGUAGE_SUPPORT_FREEZE_PAIRED_READBACK"
SUMMARY = "r1-language-support-freeze-paired-readback-summary.json"
MANIFEST = "r1-language-support-freeze-readback-manifest.json"
TARGETS = (
    ("README", "readme", "r1-ls-freeze-readme", "README.md", "R1_LANGUAGE_SUPPORT_QUALIFICATION_CONTRACT_FROZEN"),
    ("DOCUMENT_198", "doc198", "r1-ls-freeze-doc198", "docs/198-r1-language-support-qualification-contract.md", "R1 Language Support Qualification 最小合同 0.1"),
    ("DOCUMENT_199", "doc199", "r1-ls-freeze-doc199", "docs/199-r1-language-support-qualification-contract-freeze-publication.md", "R1 Language Support Qualification 合同冻结发布"),
    ("MILESTONES", "milestones", "r1-ls-freeze-milestones", "docs/milestones.md", "R1_LANGUAGE_SUPPORT_QUALIFICATION_CONTRACT_FROZEN"),
)
PRESENTATION_FILES = (
    "AGENTS.md", "README.md",
    "docs/198-r1-language-support-qualification-contract.md",
    "docs/199-r1-language-support-qualification-contract-freeze-publication.md",
    "docs/milestones.md",
)
ASSET_FILES = (
    "veritrail-0.13.0-py3-none-any.whl", "veritrail_github_evidence-0.1.0-py3-none-any.whl",
    "run_readback.py", "verify_readbacks.py", "check_public_bytes.py",
    "candidate-manifest.json", "source.json", "public-bytes-check.json", "installed-environment.json",
    f"ci-{CONFIG['pr_ci']}.json", f"ci-{CONFIG['main_ci']}.json", f"ci-{CONFIG['browser_ci']}.json",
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


def blob_sha1(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def verify_target(
    label: str,
    directory: str,
    plan_id: str,
    repository_path: str,
    marker: str,
) -> tuple[dict[str, Any], bytes]:
    root = ROOT / directory
    raw = (root / SUMMARY).read_bytes()
    summary = json.loads(raw)
    require(raw == canonical_json_bytes(summary) + b"\n", f"{label} summary is not canonical")

    plan = read_json(root / "acceptance-bundle" / "sealed-acceptance-plan.json")
    report = read_json(root / "acceptance-bundle" / "acceptance-report.json")
    api = read_json(root / "github-api.json")
    render = read_json(root / "github-public-render.json")
    handoff = read_json(root / "github-evidence-handoff.json")
    verify_sealed_acceptance_plan(plan)

    require(plan["plan_id"] == plan_id, f"{label} Plan identity drifted")
    require(summary["plan_id"] == plan_id, f"{label} summary Plan identity drifted")
    require(plan["seal"]["digest"] == summary["plan_digest"], f"{label} Plan digest drifted")
    require(sha256_json(api) == summary["api_evidence_sha256"], f"{label} API digest drifted")
    require(sha256_json(render) == summary["render_evidence_sha256"], f"{label} Render digest drifted")
    require(sha256_json(report) == summary["report_sha256"], f"{label} report digest drifted")
    require(handoff_manifest_digest(handoff) == summary["handoff_digest"], f"{label} handoff digest drifted")
    recomputed = evaluate_acceptance(plan, list(import_verified_handoff_evidence(root / "github-evidence-handoff.json")), report["execution_status"])
    for key, value in recomputed.items():
        require(value == report[key], f"{label} Core recomputation drifted: {key}")
    require(report["acceptance_id"] == plan_id, f"{label} report identity drifted")
    require(report["verdict"] == "PASS", f"{label} report is not PASS")
    require(report["execution_status"] == "COMPLETED", f"{label} execution is not complete")
    require(report["missing_evidence"] == [], f"{label} retains missing Evidence")
    require(all(item["status"] == "PASS" for item in report["rule_results"]), f"{label} retains a non-PASS rule")

    require(summary["acceptance_kind"] == KIND, f"{label} acceptance kind drifted")
    require(summary["boundary"] == "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT", f"{label} boundary drifted")
    require(summary["target_label"] == label, f"{label} label drifted")
    require(summary["target_commit_sha"] == SHA, f"{label} exact SHA drifted")
    require(summary["repository_path"] == repository_path, f"{label} path drifted")
    require(summary["literal_marker"] == marker, f"{label} marker drifted")
    require(summary["marker_occurrences"] == 1, f"{label} marker is absent or non-unique")
    require(summary["viewport_profile"] == "DESKTOP_1365X768", f"{label} viewport drifted")
    require(summary["top_level_http_status"] == 200, f"{label} HTTP status drifted")
    require(summary["requested_equals_final"] is True, f"{label} requested/final URL drifted")
    require(summary["samples_stable"] is True, f"{label} samples are unstable")
    require(summary["api_coverage"] == summary["render_coverage"] == "COMPLETE", f"{label} coverage is not complete")
    require(
        all(summary[key] == 0 for key in ("active_streams", "cleanup_errors", "coverage_reasons", "conflicts")),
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

    require(api_collection["access_mode"] == "ANONYMOUS", f"{label} API was not anonymous")
    require(api_collection["visibility"] == "PUBLIC", f"{label} API visibility drifted")
    require(api_collection["errors"] == [], f"{label} API retains errors")
    require(
        all(probe["http_status"] == 200 and probe["outcome"] == "SUCCESS" for probe in api_collection["probes"]),
        f"{label} API retains an unsuccessful probe",
    )
    require(api["facts"]["commit"]["sha"] == SHA, f"{label} API commit drifted")
    require(api["facts"]["conflicts"] == [], f"{label} API retains conflicts")
    require(render_collection["access_mode"] == "ANONYMOUS_FRESH_CONTEXT", f"{label} Render was not fresh anonymous")
    require(render_collection["errors"] == [], f"{label} Render retains errors")
    require(render_collection["coverage_reasons"] == [], f"{label} Render retains coverage reasons")
    require(render_collection["cleanup_errors"] == [], f"{label} Render retains cleanup errors")
    require(render["facts"]["target"]["source_coordinates"]["target_commit_sha"] == SHA, f"{label} Render commit drifted")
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
        and len(set(window["sample_digests"])) == 1
        and window["truncations"] == [],
        f"{label} samples drifted",
    )
    require(
        window["stable_facts"]["literal_markers"]
        == [{"literal": marker, "rendered_text_occurrences": 1}],
        f"{label} marker observation drifted",
    )
    require(body["failure"] is None, f"{label} response-body observation failed")
    require(body["active_streams"] == 0, f"{label} retains active streams")
    require(body["delivered_response_body_bytes"] == body["total_response_body_bytes"], f"{label} response byte accounting drifted")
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
    require(api_observation["coverage"] == render_observation["coverage"] == "COMPLETE", f"{label} Evidence coverage drifted")

    return (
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
            "summary_sha256_bytes": hashlib.sha256(raw).hexdigest(),
            "api_facts_digest": api_observation["facts_digest"],
            "render_facts_digest": render_observation["facts_digest"],
            "sample_digests": window["sample_digests"],
            "verdict": "PASS",
        },
        raw,
    )


def main() -> int:
    for run_id, expected_sha, jobs in (
        (CONFIG["pr_ci"], CONTRACT_HEAD, 11),
        (CONFIG["main_ci"], SHA, 11),
        (CONFIG["browser_ci"], SHA, 1),
    ):
        ci = read_json(ASSET_ROOT / f"ci-{run_id}.json")
        require(ci["databaseId"] == run_id and ci["headSha"] == expected_sha, "CI source identity drifted")
        require(ci["attempt"] == 1 and ci["status"] == "completed" and ci["conclusion"] == "success", "CI not original successful observation")
        require(len(ci["jobs"]) == jobs and all(job["conclusion"] == "success" for job in ci["jobs"]), "CI jobs not successful")
    require(git("rev-parse", "HEAD") == SHA, "worktree SHA drifted")
    require(git("status", "--porcelain") == "", "worktree is not clean")
    require(
        git("rev-list", "--parents", "-n", "1", "HEAD").split()
        == [SHA, BASE_SHA, CONTRACT_HEAD],
        "contract-candidate merge ancestry drifted",
    )
    require(git("rev-parse", "HEAD^{tree}") == TREE, "contract-candidate merge tree drifted")
    require(git("rev-parse", f"{CONTRACT_HEAD}^{{tree}}") == TREE, "contract-candidate head tree drifted")
    require(
        git("diff", "--name-only", f"{BASE_SHA}..HEAD").splitlines()
        == list(PRESENTATION_FILES),
        "contract-candidate changed-file scope drifted",
    )
    require(
        git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.dot")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.dot")
        and git("rev-parse", f"{BASE_SHA}:docs/assets/veritrail-architecture.svg")
        == git("rev-parse", "HEAD:docs/assets/veritrail-architecture.svg"),
        "architecture assets changed without a topology claim",
    )

    rows: list[dict[str, Any]] = []
    sessions: set[str] = set()
    plan_ids: set[str] = set()
    plan_digests: set[str] = set()
    for target in TARGETS:
        row, _ = verify_target(*target)
        require(row["collection_session_id"] not in sessions, f"{target[0]} session was reused")
        require(row["plan_id"] not in plan_ids, f"{target[0]} Plan id was reused")
        require(row["plan_digest"] not in plan_digests, f"{target[0]} Plan digest was reused")
        sessions.add(row["collection_session_id"])
        plan_ids.add(row["plan_id"])
        plan_digests.add(row["plan_digest"])
        rows.append(row)

    expected_wheels = {
        "veritrail-0.13.0-py3-none-any.whl": "95cb00c08fa4a29c21c798c7ca5a8200bb83f71cd11b31b1dea01c19ec5a8a04",
        "veritrail_github_evidence-0.1.0-py3-none-any.whl": "dcb788ec00eaf29c76e7b4a61d039a85e5fee0497703f8b97e4535ecf5a54caf",
    }
    asset_rows = []
    for name in ASSET_FILES:
        data = (ASSET_ROOT / name).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if name in expected_wheels:
            require(digest == expected_wheels[name], f"{name} identity drifted")
        asset_rows.append({"name": name, "bytes": len(data), "sha256": digest})

    file_rows = []
    for relative in PRESENTATION_FILES:
        data = (WORKTREE / relative).read_bytes()
        actual_blob = blob_sha1(data)
        require(actual_blob == git("rev-parse", f"HEAD:{relative}"), f"{relative} bytes drifted")
        file_rows.append(
            {
                "path": relative,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "git_blob_sha1": actual_blob,
            }
        )

    candidate_manifest = read_json(ASSET_ROOT / "candidate-manifest.json")
    require(sha256_json(candidate_manifest) == "285d72da03869e77e850a752912629acaa3455d56f200231946ed1c1970260f1", "candidate history drifted")
    for candidate_row in candidate_manifest["readbacks"]:
        require(candidate_row["collection_session_id"] not in sessions, "candidate session reused in publication")
        require(candidate_row["plan_digest"] not in plan_digests, "candidate Plan reused in publication")
    failure = candidate_manifest["preserved_formal_error"]
    require(failure["api_coverage"] == "ERROR" and failure["collection_session_id"] not in sessions, "candidate ERROR history drifted")
    for name, expected in failure["artifact_sha256_bytes"].items():
        require(hashlib.sha256((ASSET_ROOT / "candidate-first-error" / name).read_bytes()).hexdigest() == expected, "candidate first error bytes changed")
    for target in TARGETS:
        retained = read_json(ROOT / "sealed-input-plans" / (target[1] + ".json"))
        bundled = read_json(ROOT / target[1] / "acceptance-bundle" / "sealed-acceptance-plan.json")
        require(retained == bundled, "Plan saved before observation differs from consumed Plan")
    prior_contract = subprocess.check_output(["git", "-C", str(WORKTREE), "show", f"{BASE_SHA}:docs/198-r1-language-support-qualification-contract.md"]).decode("utf-8")
    current_contract = (WORKTREE / "docs/198-r1-language-support-qualification-contract.md").read_text(encoding="utf-8")
    require(prior_contract[prior_contract.index("## 1."):prior_contract.index("## 13.")] == current_contract[current_contract.index("## 1."):current_contract.index("## 13.")], "contract semantic sections changed")
    raw_rows = read_json(ASSET_ROOT / "public-bytes-check.json")
    require(raw_rows["target_commit_sha"] == SHA, "raw-source SHA drifted")
    require(len(raw_rows["files"]) == len(PRESENTATION_FILES), "raw-source scope drifted")
    for row in raw_rows["files"]:
        require(row["path"] in PRESENTATION_FILES, "unexpected raw-source path")
        data = (ASSET_ROOT / "public-bytes" / row["path"]).read_bytes()
        require(hashlib.sha256(data).hexdigest() == row["sha256"], "raw-source bytes drifted")
        require(blob_sha1(data) == git("rev-parse", f"{SHA}:{row['path']}"), "public-source bytes differ from exact Git blob")

    manifest = {
        "schema_version": "0.1",
        "manifest_kind": "R1_LANGUAGE_SUPPORT_FREEZE_READBACK",
        "boundary": "ANONYMOUS_EXACT_SHA_INSTALLED_PRODUCT",
        "freeze_publication": {
            "pull_request": 210,
            "base": BASE_SHA,
            "head": CONTRACT_HEAD,
            "merge": SHA,
            "tree": TREE,
            "qualifying_public_ci": {
                "run_id": CONFIG["pr_ci"],
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_public_ci": {
                "run_id": CONFIG["main_ci"],
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "11/11",
            },
            "exact_main_browser_smoke": {
                "run_id": CONFIG["browser_ci"],
                "attempt": 1,
                "result": "SUCCESS",
                "jobs": "1/1",
            },
        },
        "readbacks": rows,
        "preserved_candidate_formal_error": failure,
        "candidate_manifest_sha256_json": sha256_json(candidate_manifest),
        "contract_sections_1_12_unchanged": True,
        "public_source_bytes": raw_rows,
        "core_reports_independently_recomputed": True,
        "presentation_files": file_rows,
        "assets": asset_rows,
        "architecture_assets_unchanged": True,
        "result": "PASS",
    }
    raw = canonical_json_bytes(manifest) + b"\n"
    output = ROOT / MANIFEST
    output.write_bytes(raw)
    result = {
        "manifest_path": str(output),
        "sha256_json": sha256_json(manifest),
        "sha256_bytes": hashlib.sha256(raw).hexdigest(),
        "readbacks": len(rows),
        "result": "PASS",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
