from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-language-support-parse-gate-precontract-readback-940b6fc")
WORKTREE = r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract"

source = {
    "base": "476fa8c1740e96be80e068265a9af210f860f420",
    "browser_ci": 36278154195,
    "head": "486214c7e42518c1437b991ca5e1fa61227fa9e0",
    "main_ci": 36278154174,
    "merge": "940b6fc9ad974c4e4afb4f6f3e2f635efe780e1c",
    "pr_ci": 36277119012,
    "pull_request": 220,
    "tree": "5af79de7314a8f1c2447d3563b1905c0397eee63",
    "worktree": WORKTREE,
}
(ROOT / "source.json").write_text(json.dumps(source, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")

run_path = ROOT / "run_readback.py"
run_text = run_path.read_text(encoding="utf-8")
replacements = {
    'R1_LANGUAGE_SUPPORT_PRIVATE_CLASSIFIER_FINAL_FREEZE_READBACK': 'R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_READBACK',
    'r1-language-support-private-classifier-final-freeze-readback-summary.json': 'r1-language-support-parse-gate-projection-precontract-readback-summary.json',
    'published R1 Language Support private classifier implementation ': 'published R1 Language Support Parse-gate projection ',
    'final frozen target for {target_label}?': 'precontract-audited target for {target_label}?',
    'r1-language-support-private-classifier-final-freeze': 'r1-language-support-parse-gate-projection-precontract',
    'Run a fresh anonymous paired API and public-render readback at the private-classifier final-freeze exact-main SHA.': 'Run a fresh anonymous paired API and public-render readback at the Parse-gate precontract-audit exact-main SHA.',
    'Language Support final freeze readback did not PASS': 'Language Support Parse-gate precontract readback did not PASS',
    'Language Support contract readback Plan identity drifted': 'Language Support Parse-gate precontract readback Plan identity drifted',
}
for old, new in replacements.items():
    if old not in run_text:
        raise RuntimeError(f"run_readback replacement source missing: {old}")
    run_text = run_text.replace(old, new)
run_path.write_text(run_text, encoding="utf-8", newline="\n")

verify_path = ROOT / "verify_readbacks.py"
verify_text = verify_path.read_text(encoding="utf-8")
verify_replacements = {
    'R1_LANGUAGE_SUPPORT_PRIVATE_CLASSIFIER_FINAL_FREEZE_READBACK': 'R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_READBACK',
    'r1-language-support-private-classifier-final-freeze-readback-summary.json': 'r1-language-support-parse-gate-projection-precontract-readback-summary.json',
    'r1-language-support-private-classifier-final-freeze-readback-manifest.json': 'r1-language-support-parse-gate-projection-precontract-readback-manifest.json',
    'final-freeze publication': 'precontract-audit publication',
    'private_classifier_final_freeze_publication': 'parse_gate_projection_precontract_audit_publication',
}
for old, new in verify_replacements.items():
    if old not in verify_text:
        raise RuntimeError(f"verify_readbacks replacement source missing: {old}")
    verify_text = verify_text.replace(old, new)
start = verify_text.index('TARGETS = (')
end = verify_text.index('ASSET_FILES = (')
replacement_block = '''TARGETS = (
    ("README", "readme", "r1-lspg-precontract-readme", "README.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_AUDITED"),
    ("DOCUMENT_207", "doc207", "r1-lspg-precontract-doc207", "docs/207-r1-language-support-eligible-operation-projection-precontract-audit.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_AUDITED"),
    ("MILESTONES", "milestones", "r1-lspg-precontract-milestones", "docs/milestones.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRECONTRACT_AUDITED"),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/207-r1-language-support-eligible-operation-projection-precontract-audit.md",
    "docs/milestones.md",
)
'''
verify_text = verify_text[:start] + replacement_block + verify_text[end:]
needle = '    "source.json",\n'
if needle not in verify_text:
    raise RuntimeError("verify_readbacks asset-list source missing")
verify_text = verify_text.replace(needle, needle + '    "adapt_readback_assets.py",\n', 1)
verify_path.write_text(verify_text, encoding="utf-8", newline="\n")

bytes_path = ROOT / "check_public_bytes.py"
bytes_text = bytes_path.read_text(encoding="utf-8")
old_paths = "paths=['AGENTS.md','README.md','docs/206-r1-language-support-private-classifier-implementation-freeze-publication.md','docs/milestones.md']"
new_paths = "paths=['AGENTS.md','README.md','docs/207-r1-language-support-eligible-operation-projection-precontract-audit.md','docs/milestones.md']"
if old_paths not in bytes_text:
    raise RuntimeError("check_public_bytes path source missing")
bytes_path.write_text(bytes_text.replace(old_paths, new_paths), encoding="utf-8", newline="\n")

env_path = ROOT / "prepare_environment_evidence.py"
env_text = env_path.read_text(encoding="utf-8")
env_text = env_text.replace("VeriTrail-final-readback-preflight", "VeriTrail-parse-gate-precontract-readback-preflight")
env_path.write_text(env_text, encoding="utf-8", newline="\n")

for name in ("run_readback.py", "verify_readbacks.py", "check_public_bytes.py", "prepare_environment_evidence.py", "source.json"):
    data = (ROOT / name).read_bytes()
    if data.startswith(b"\xef\xbb\xbf") or b"\r" in data or not data.endswith(b"\n"):
        raise RuntimeError(f"non-canonical text bytes: {name}")
print("adapted readback assets")
