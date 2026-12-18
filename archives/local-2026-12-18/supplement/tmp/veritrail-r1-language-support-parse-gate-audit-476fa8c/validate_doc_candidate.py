from __future__ import annotations

import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract")
EXPECTED = {
    "AGENTS.md",
    "README.md",
    "docs/milestones.md",
    "docs/207-r1-language-support-eligible-operation-projection-precontract-audit.md",
}
MARKERS = (
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_AUDITED",
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_NOT_STARTED",
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_NOT_AUTHORIZED",
)

def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, encoding="utf-8")

assert git("rev-parse", "HEAD").strip() == "476fa8c1740e96be80e068265a9af210f860f420"
status = git("status", "--porcelain=v1")
changed = {line[3:].strip().replace("\\", "/") for line in status.splitlines() if line.strip()}
assert changed == EXPECTED, (changed, EXPECTED)
subprocess.run(["git", "diff", "--check"], cwd=ROOT, check=True)

link_count = 0
for rel in sorted(EXPECTED):
    path = ROOT / rel
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM: {rel}"
    text = raw.decode("utf-8")
    assert b"\r" not in raw, f"CR: {rel}"
    assert raw.endswith(b"\n"), f"no final LF: {rel}"
    assert "\x00" not in text, f"NUL: {rel}"
    assert text.count("```") % 2 == 0, f"unbalanced fence: {rel}"
    assert not re.search(r"C:\\\\Users\\|C:\\Users\\|AppData|127\.0\.0\.1:7897", text, re.I), f"local path: {rel}"
    for marker in MARKERS:
        assert text.count(marker) == 1, (rel, marker, text.count(marker))
    for match in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text):
        target = match.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        target = target.split(" ", 1)[0]
        if target.startswith(("http://", "https://", "mailto:", "#", "codex://")):
            continue
        target = unquote(target.split("#", 1)[0].split("?", 1)[0])
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        assert resolved.exists(), f"broken relative link: {rel} -> {target}"
        link_count += 1
print(f"STATIC_DOC_CHECK PASS files={len(EXPECTED)} relative_links={link_count} markers={len(MARKERS)}x{len(EXPECTED)}")
