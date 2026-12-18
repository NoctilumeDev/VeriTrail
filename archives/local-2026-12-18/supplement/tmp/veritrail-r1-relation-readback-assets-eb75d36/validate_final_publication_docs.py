from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-relation-final-freeze-eb75d36"
)
EXPECTED = {
    "AGENTS.md",
    "README.md",
    "docs/172-r1-relation-derivation-freeze-publication.md",
    "docs/milestones.md",
}


def require(value: object, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def main() -> int:
    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=ROOT,
        check=True,
        text=True,
        encoding="utf-8",
        capture_output=True,
    ).stdout.splitlines()
    observed = {line[3:].replace("\\", "/") for line in status if line.strip()}
    require(observed == EXPECTED, f"scope drift: {sorted(observed)}")

    link_pattern = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
    checked_links = 0
    for relative in sorted(EXPECTED):
        path = ROOT / relative
        text = path.read_text(encoding="utf-8")
        require(text.count("```") % 2 == 0, f"unbalanced fence: {relative}")
        for raw_target in link_pattern.findall(text):
            target = raw_target.strip().strip("<>").split("#", 1)[0]
            if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            checked_links += 1
            require((path.parent / target).resolve().exists(), f"missing link: {relative} -> {target}")

    publication = (ROOT / "docs/172-r1-relation-derivation-freeze-publication.md").read_text("utf-8")
    headings = [line for line in publication.splitlines() if line.startswith("#")]
    require(len(headings) == len(set(headings)), "duplicate publication heading")
    require(publication.count("# R1 Relation Derivation 实现冻结发布") == 1, "publication title marker drift")
    require((ROOT / "README.md").read_text("utf-8").count("R1_RELATION_DERIVATION_FROZEN") == 1, "README status marker drift")
    require((ROOT / "docs/milestones.md").read_text("utf-8").count("R1_RELATION_DERIVATION_FROZEN") == 1, "milestones status marker drift")
    require((ROOT / "AGENTS.md").read_text("utf-8").count("R1_RELATION_DERIVATION_FROZEN") == 1, "AGENTS status marker drift")

    diff = subprocess.run(
        ["git", "diff", "--no-ext-diff", "--", "AGENTS.md", "README.md", "docs/milestones.md"],
        cwd=ROOT,
        check=True,
        text=True,
        encoding="utf-8",
        capture_output=True,
    ).stdout + publication
    for pattern in (r"C:\\Users\\", r"/Users/", r"/home/", r"Authorization:\s*", r"BEGIN (?:RSA |OPENSSH )?PRIVATE KEY"):
        require(re.search(pattern, diff, re.I) is None, f"sensitive/local pattern: {pattern}")

    print(f"PASS scope=4 links={checked_links} headings={len(headings)} markers=4 sensitive=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
