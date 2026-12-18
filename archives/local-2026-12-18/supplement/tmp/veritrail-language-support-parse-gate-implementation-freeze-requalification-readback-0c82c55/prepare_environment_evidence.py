from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
from urllib.request import Request, urlopen

import veritrail
import veritrail_github
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parent
SHA = json.loads((ROOT / "source.json").read_bytes())["merge"]


def write_canonical(path: Path, value: object) -> None:
    path.write_text(
        json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def main() -> int:
    imports = {
        "veritrail": str(Path(veritrail.__file__).resolve()),
        "veritrail_github": str(Path(veritrail_github.__file__).resolve()),
    }
    venv = ROOT / "venv313"
    if not all(Path(path).is_relative_to(venv) for path in imports.values()):
        raise RuntimeError("installed-product import escaped final readback venv")
    with sync_playwright() as playwright:
        browser_path = Path(playwright.chromium.executable_path).resolve()
    if not browser_path.is_file():
        raise RuntimeError("matching Chromium executable is missing")
    installed = {
        "executable": sys.executable,
        "imports": imports,
        "python": sys.version,
        "versions": {
            "playwright": version("playwright"),
            "veritrail": version("veritrail"),
            "veritrail-github-evidence": version("veritrail-github-evidence"),
        },
        "chromium_executable": str(browser_path),
    }
    write_canonical(ROOT / "installed-environment.json", installed)

    url = f"https://api.github.com/repos/NoctilumeDev/VeriTrail/commits/{SHA}"
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "VeriTrail-parse-gate-implementation-freeze-requalification-readback-preflight",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urlopen(request, timeout=30) as response:
        body = response.read(2_000_001)
        status = response.status
        final_url = response.url
        headers = dict(response.headers.items())
    if status != 200 or final_url != url or len(body) > 2_000_000:
        raise RuntimeError("anonymous preflight failed boundary")
    payload = json.loads(body)
    if payload.get("sha") != SHA:
        raise RuntimeError("anonymous preflight exact SHA drifted")
    preflight = {
        "kind": "ANONYMOUS_API_PREFLIGHT_DIAGNOSTIC_NON_QUALIFYING",
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "url": url,
        "final_url": final_url,
        "http_status": status,
        "target_commit_sha": payload["sha"],
        "response_bytes": len(body),
        "response_sha256": hashlib.sha256(body).hexdigest(),
        "rate_limit": {
            "limit": headers.get("X-RateLimit-Limit"),
            "remaining": headers.get("X-RateLimit-Remaining"),
            "reset": headers.get("X-RateLimit-Reset"),
            "resource": headers.get("X-RateLimit-Resource"),
        },
    }
    write_canonical(ROOT / "api-preflight.json", preflight)
    print(json.dumps({"installed": installed, "preflight": preflight}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
