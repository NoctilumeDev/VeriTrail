from __future__ import annotations

import hashlib
import json
import os
import subprocess
import urllib.request
from pathlib import Path


ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract")
OUT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-language-support-classifier-readback-c3f8a07")
SHA = "c3f8a0762e5fecfeb3ed7b6d492d67773a44ab84"
TREE = "c75855d78ea00d061bac1234533dd536c9e44c33"
BASE = "ad52dbbd361872b2d8de1fbb35d5be152d4e03f1"
HEAD = "dac2892a173844c4cb288e6381895577e0b46f33"
PATHS = (
    "plugins/review-attention/src/veritrail_review/_language_support.py",
    "plugins/review-attention/src/veritrail_review/_language_support_values.py",
    "plugins/review-attention/tests/test_language_support.py",
)


def run(*args: str) -> bytes:
    return subprocess.check_output(args, cwd=ROOT)


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def main() -> None:
    if os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"):
        raise RuntimeError("anonymous readback requires GitHub tokens to be absent")
    commit_lines = run("git", "cat-file", "-p", SHA).decode("utf-8").splitlines()
    actual_tree = next(line.split()[1] for line in commit_lines if line.startswith("tree "))
    parents = [line.split()[1] for line in commit_lines if line.startswith("parent ")]
    if actual_tree != TREE or parents != [BASE, HEAD]:
        raise RuntimeError("merge identity mismatch")

    pr = json.loads((OUT / "pr.json").read_text(encoding="utf-8"))
    public_ci = json.loads((OUT / "public-ci.json").read_text(encoding="utf-8"))
    browser = json.loads((OUT / "browser-smoke.json").read_text(encoding="utf-8"))
    if (
        pr["state"] != "MERGED"
        or pr["mergeCommit"]["oid"] != SHA
        or pr["baseRefOid"] != BASE
        or pr["headRefOid"] != HEAD
    ):
        raise RuntimeError("PR identity mismatch")
    for name, record in (("Public CI", public_ci), ("Browser Smoke", browser)):
        if (
            record["headSha"] != SHA
            or record["attempt"] != 1
            or record["status"] != "completed"
            or record["conclusion"] != "success"
        ):
            raise RuntimeError(f"{name} qualification mismatch")

    files: list[dict[str, object]] = []
    for path in PATHS:
        local = run("git", "show", f"{SHA}:{path}")
        url = f"https://raw.githubusercontent.com/NoctilumeDev/VeriTrail/{SHA}/{path}"
        request = urllib.request.Request(url, headers={"User-Agent": "VeriTrail-readback/0.1"})
        with urllib.request.urlopen(request, timeout=60) as response:
            remote = response.read()
            status = response.status
            final_url = response.geturl()
        if status != 200 or final_url != url or remote != local:
            raise RuntimeError(f"anonymous exact-SHA readback mismatch: {path}")
        remote_path = OUT / "raw" / path
        remote_path.parent.mkdir(parents=True, exist_ok=True)
        remote_path.write_bytes(remote)
        files.append(
            {
                "path": path,
                "url": url,
                "final_url": final_url,
                "http_status": status,
                "size_bytes": len(remote),
                "sha256": digest(remote),
                "equals_exact_git_blob_bytes": True,
            }
        )

    manifest = {
        "kind": "R1_LANGUAGE_SUPPORT_PRIVATE_CLASSIFIER_EXACT_MAIN_SOURCE_READBACK",
        "boundary": "ANONYMOUS_PUBLIC_RAW_EXACT_SHA",
        "repository": "NoctilumeDev/VeriTrail",
        "merge_sha": SHA,
        "tree_sha": TREE,
        "merge_parents": [BASE, HEAD],
        "pull_request": 217,
        "public_ci": {"run": 36264888477, "attempt": 1, "conclusion": "SUCCESS"},
        "browser_smoke": {"run": 36264888553, "attempt": 1, "conclusion": "SUCCESS"},
        "files": files,
        "claims": {
            "implementation_correctness_proven_by_readback": False,
            "public_api_or_parse_authority_created": False,
            "persistence_route_selected": False,
        },
    }
    canonical = json.dumps(manifest, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n"
    manifest_path = OUT / "r1-language-support-private-classifier-exact-main-readback.json"
    manifest_path.write_bytes(canonical)
    print(json.dumps({"manifest": str(manifest_path), "sha256_bytes": digest(canonical), "files": files}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
