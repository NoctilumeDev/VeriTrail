from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp"
    r"\veritrail-language-support-parse-gate-freeze-readback-e099726"
)
WORKTREE = (
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp"
    r"\veritrail-r1-language-support-contract"
)

source = {
    "base": "f4d531bd49de330bd7a186633699262997e949f4",
    "browser_ci": 36285210222,
    "head": "6034854f65ba787d0555c9be8b33ea747dd3f62e",
    "main_ci": 36285210239,
    "merge": "e0997266bb485b3f49bf1076d4fda6b9dbd46dc7",
    "pr_ci": 36284127218,
    "pull_request": 222,
    "tree": "63927dcdfe8a628a662e9562cc0c0688f1144793",
    "worktree": WORKTREE,
}
(ROOT / "source.json").write_text(
    json.dumps(source, sort_keys=True, separators=(",", ":")) + "\n",
    encoding="utf-8",
    newline="\n",
)
(ROOT / "setup-history.json").write_text(
    json.dumps(
        {
            "schema_version": "0.1",
            "observations": [],
        },
        sort_keys=True,
        separators=(",", ":"),
    )
    + "\n",
    encoding="utf-8",
    newline="\n",
)


def replace_required(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise RuntimeError(f"replacement source missing in {path.name}: {old}")
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


replace_required(
    ROOT / "run_readback.py",
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE_READBACK",
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_FREEZE_READBACK",
)
replace_required(ROOT / "run_readback.py", "contract-candidate", "contract-freeze")
replace_required(
    ROOT / "prepare_environment_evidence.py",
    "VeriTrail-parse-gate-contract-readback-preflight",
    "VeriTrail-parse-gate-freeze-readback-preflight",
)

check_path = ROOT / "check_public_bytes.py"
check_text = check_path.read_text(encoding="utf-8")
old_paths = "paths=['AGENTS.md','README.md','docs/208-r1-language-support-eligible-operation-projection-contract.md','docs/milestones.md']"
new_paths = "paths=['AGENTS.md','README.md','docs/208-r1-language-support-eligible-operation-projection-contract.md','docs/209-r1-language-support-eligible-operation-projection-contract-freeze-publication.md','docs/milestones.md']"
if old_paths not in check_text:
    raise RuntimeError("public-byte path list source missing")
old_result = "print('4/4 anonymous exact-SHA public files equal Git blob bytes')"
new_result = "print('5/5 anonymous exact-SHA public files equal Git blob bytes')"
if old_result not in check_text:
    raise RuntimeError("public-byte result-count source missing")
check_path.write_text(
    check_text.replace(old_paths, new_paths).replace(old_result, new_result),
    encoding="utf-8",
    newline="\n",
)

verify_path = ROOT / "verify_readbacks.py"
verify_text = verify_path.read_text(encoding="utf-8")
for old, new in {
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE_READBACK":
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_FREEZE_READBACK",
    "contract-candidate": "contract-freeze",
    "contract_candidate": "contract_freeze",
}.items():
    if old not in verify_text:
        raise RuntimeError(f"verify_readbacks replacement source missing: {old}")
    verify_text = verify_text.replace(old, new)

start = verify_text.index("TARGETS = (")
end = verify_text.index("ASSET_FILES = (")
target_block = '''TARGETS = (
    ("README", "readme", "r1-lspg-freeze-readme", "README.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_FROZEN"),
    ("DOCUMENT_208", "doc208", "r1-lspg-freeze-doc208", "docs/208-r1-language-support-eligible-operation-projection-contract.md", "R1 Language Support eligible operation projection / same-attempt gate 最小合同 0.1"),
    ("DOCUMENT_209", "doc209", "r1-lspg-freeze-doc209", "docs/209-r1-language-support-eligible-operation-projection-contract-freeze-publication.md", "R1 Language Support eligible operation projection / same-attempt gate 合同冻结发布"),
    ("MILESTONES", "milestones", "r1-lspg-freeze-milestones", "docs/milestones.md", "R1 Language Support eligible operation projection / same-attempt gate 合同冻结发布（条件状态）"),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/208-r1-language-support-eligible-operation-projection-contract.md",
    "docs/209-r1-language-support-eligible-operation-projection-contract-freeze-publication.md",
    "docs/milestones.md",
)
'''
verify_text = verify_text[:start] + target_block + verify_text[end:]

asset_start = verify_text.index("ASSET_FILES = (")
asset_end = verify_text.index("\n\ndef require", asset_start)
asset_block = '''ASSET_FILES = (
    "veritrail-0.13.0-py3-none-any.whl",
    "veritrail_github_evidence-0.1.0-py3-none-any.whl",
    "run_readback.py",
    "verify_readbacks.py",
    "check_public_bytes.py",
    "prepare_environment_evidence.py",
    "source.json",
    "adapt_final_readback_assets.py",
    "api-preflight.json",
    "setup-history.json",
    "public-bytes-check.json",
    "installed-environment.json",
    f"ci-{CONFIG['pr_ci']}.json",
    f"ci-{CONFIG['main_ci']}.json",
    f"ci-{CONFIG['browser_ci']}.json",
)'''
verify_text = verify_text[:asset_start] + asset_block + verify_text[asset_end:]
verify_path.write_text(verify_text, encoding="utf-8", newline="\n")

for name in (
    "run_readback.py",
    "verify_readbacks.py",
    "check_public_bytes.py",
    "prepare_environment_evidence.py",
    "source.json",
    "setup-history.json",
    "adapt_final_readback_assets.py",
):
    data = (ROOT / name).read_bytes()
    if data.startswith(b"\xef\xbb\xbf") or b"\r" in data or not data.endswith(b"\n"):
        raise RuntimeError(f"non-canonical text bytes: {name}")

print("adapted final contract-freeze readback assets")
