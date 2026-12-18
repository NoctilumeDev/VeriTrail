from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp"
    r"\veritrail-language-support-parse-gate-contract-readback-f4d531b"
)
WORKTREE = (
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp"
    r"\veritrail-r1-language-support-contract"
)

source = {
    "base": "940b6fc9ad974c4e4afb4f6f3e2f635efe780e1c",
    "browser_ci": 36281621765,
    "head": "63e05d4b8d2715d91d78c1cf2487449c5e70b142",
    "main_ci": 36281621834,
    "merge": "f4d531bd49de330bd7a186633699262997e949f4",
    "pr_ci": 36280563559,
    "pull_request": 221,
    "tree": "74726f76aa0952af65c656de7441bab8c95296c4",
    "worktree": WORKTREE,
}
(ROOT / "source.json").write_text(
    json.dumps(source, sort_keys=True, separators=(",", ":")) + "\n",
    encoding="utf-8",
    newline="\n",
)


def replace_all(path: Path, replacements: dict[str, str]) -> None:
    text = path.read_text(encoding="utf-8")
    for old, new in replacements.items():
        if old not in text:
            raise RuntimeError(f"replacement source missing in {path.name}: {old}")
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8", newline="\n")


replace_all(
    ROOT / "run_readback.py",
    {
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_READBACK":
            "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE_READBACK",
        "r1-language-support-parse-gate-projection-precontract-readback-summary.json":
            "r1-language-support-parse-gate-projection-contract-candidate-readback-summary.json",
        "precontract-audited target for {target_label}?":
            "contract-candidate target for {target_label}?",
        "r1-language-support-parse-gate-projection-precontract":
            "r1-language-support-parse-gate-projection-contract-candidate",
        "Run a fresh anonymous paired API and public-render readback at the Parse-gate precontract-audit exact-main SHA.":
            "Run a fresh anonymous paired API and public-render readback at the Parse-gate contract-candidate exact-main SHA.",
        "Language Support Parse-gate precontract readback did not PASS":
            "Language Support Parse-gate contract-candidate readback did not PASS",
        "Language Support Parse-gate precontract readback Plan identity drifted":
            "Language Support Parse-gate contract-candidate readback Plan identity drifted",
    },
)

verify_path = ROOT / "verify_readbacks.py"
verify_text = verify_path.read_text(encoding="utf-8")
for old, new in {
    "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_READBACK":
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE_READBACK",
    "r1-language-support-parse-gate-projection-precontract-readback-summary.json":
        "r1-language-support-parse-gate-projection-contract-candidate-readback-summary.json",
    "r1-language-support-parse-gate-projection-precontract-readback-manifest.json":
        "r1-language-support-parse-gate-projection-contract-candidate-readback-manifest.json",
    "precontract-audit publication": "contract-candidate publication",
    "parse_gate_projection_precontract_audit_publication":
        "parse_gate_projection_contract_candidate_publication",
}.items():
    if old not in verify_text:
        raise RuntimeError(f"verify_readbacks replacement source missing: {old}")
    verify_text = verify_text.replace(old, new)

start = verify_text.index("TARGETS = (")
end = verify_text.index("ASSET_FILES = (")
replacement_block = '''TARGETS = (
    ("README", "readme", "r1-lspg-contract-readme", "README.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE"),
    ("DOCUMENT_208", "doc208", "r1-lspg-contract-doc208", "docs/208-r1-language-support-eligible-operation-projection-contract.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE"),
    ("MILESTONES", "milestones", "r1-lspg-contract-milestones", "docs/milestones.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_CANDIDATE"),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/208-r1-language-support-eligible-operation-projection-contract.md",
    "docs/milestones.md",
)
'''
verify_text = verify_text[:start] + replacement_block + verify_text[end:]
needle = '    "source.json",\n'
if needle not in verify_text:
    raise RuntimeError("verify_readbacks asset-list source missing")
verify_text = verify_text.replace(
    needle, needle + '    "adapt_readback_assets.py",\n', 1
)
verify_path.write_text(verify_text, encoding="utf-8", newline="\n")

replace_all(
    ROOT / "check_public_bytes.py",
    {
        "docs/207-r1-language-support-eligible-operation-projection-precontract-audit.md":
            "docs/208-r1-language-support-eligible-operation-projection-contract.md",
    },
)
replace_all(
    ROOT / "prepare_environment_evidence.py",
    {
        "VeriTrail-parse-gate-precontract-readback-preflight":
            "VeriTrail-parse-gate-contract-readback-preflight",
    },
)

for name in (
    "run_readback.py",
    "verify_readbacks.py",
    "check_public_bytes.py",
    "prepare_environment_evidence.py",
    "source.json",
    "adapt_readback_assets.py",
):
    data = (ROOT / name).read_bytes()
    if data.startswith(b"\xef\xbb\xbf") or b"\r" in data or not data.endswith(b"\n"):
        raise RuntimeError(f"non-canonical text bytes: {name}")

print("adapted contract-candidate readback assets")
