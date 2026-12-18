from __future__ import annotations

import json
import shutil
from pathlib import Path


PROJECTS = Path(r"C:\Users\lenovo\Desktop\GitHubProjects")
SOURCE = PROJECTS / "tmp" / "veritrail-language-support-parse-gate-implementation-candidate-readback-e69ff64"
ROOT = PROJECTS / "tmp" / "veritrail-language-support-parse-gate-implementation-freeze-requalification-readback-0c82c55"
WORKTREE = PROJECTS / "tmp" / "veritrail-r1-language-support-contract"


def write_text(path: Path, value: str) -> None:
    path.write_text(value, encoding="utf-8", newline="\n")


if ROOT.exists():
    raise RuntimeError(f"readback root already exists: {ROOT}")
ROOT.mkdir(parents=True)

for name in (
    "veritrail-0.13.0-py3-none-any.whl",
    "veritrail_github_evidence-0.1.0-py3-none-any.whl",
):
    shutil.copyfile(SOURCE / name, ROOT / name)

source = {
    "base": "df7f3d5a190d317a47c0fc1fb9405419e6b76828",
    "browser_ci": 36354589265,
    "head": "ced2984fcf79c9b391bbbea681b8ba658f2a68dd",
    "main_ci": 36354589236,
    "merge": "0c82c55a521750698c969b26221bf776530aec16",
    "pr_ci": 36353138086,
    "pull_request": 233,
    "tree": "5ca3bb0952360ec05c9c4a3ba1ee8e46cfe6843d",
    "worktree": str(WORKTREE),
}
write_text(
    ROOT / "source.json",
    json.dumps(source, sort_keys=True, separators=(",", ":")) + "\n",
)

runner = (SOURCE / "run_readback.py").read_text(encoding="utf-8")
for old, new in (
    (
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_CANDIDATE_READBACK",
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_FREEZE_REQUALIFICATION_READBACK",
    ),
    (
        "r1-language-support-parse-gate-projection-implementation-candidate-readback-summary.json",
        "r1-language-support-parse-gate-projection-implementation-freeze-requalification-readback-summary.json",
    ),
    (
        "private implementation-freeze candidate target",
        "private implementation-freeze requalification target",
    ),
    (
        "r1-language-support-parse-gate-projection-implementation-candidate",
        "r1-language-support-parse-gate-projection-implementation-freeze-requalification",
    ),
    (
        "Parse-gate implementation-candidate exact-main SHA",
        "Parse-gate implementation-freeze requalification exact-main SHA",
    ),
    (
        "Language Support Parse-gate implementation-candidate readback",
        "Language Support Parse-gate implementation-freeze requalification readback",
    ),
):
    if old not in runner:
        raise RuntimeError(f"runner template drifted: {old}")
    runner = runner.replace(old, new)
write_text(ROOT / "run_readback.py", runner)

raw = (SOURCE / "check_public_bytes.py").read_text(encoding="utf-8")
old_paths = (
    "paths=['AGENTS.md','README.md',"
    "'docs/210-r1-language-support-eligible-operation-projection-implementation-freeze-candidate.md',"
    "'docs/milestones.md']"
)
new_paths = (
    "paths=['AGENTS.md','README.md',"
    "'docs/212-r1-language-support-eligible-operation-projection-implementation-freeze-requalification.md',"
    "'docs/milestones.md']"
)
if old_paths not in raw:
    raise RuntimeError("raw-source path template drifted")
raw = raw.replace(old_paths, new_paths)
write_text(ROOT / "check_public_bytes.py", raw)

environment = (SOURCE / "prepare_environment_evidence.py").read_text(encoding="utf-8")
environment = environment.replace(
    "VeriTrail-parse-gate-implementation-candidate-readback-preflight",
    "VeriTrail-parse-gate-implementation-freeze-requalification-readback-preflight",
)
write_text(ROOT / "prepare_environment_evidence.py", environment)

verifier = (SOURCE / "verify_readbacks.py").read_text(encoding="utf-8")
start = verifier.index("ASSET_ROOT =")
end = verifier.index("\ndef require(", start)
header = '''ASSET_ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ASSET_ROOT / "source.json").read_bytes())
ROOT = ASSET_ROOT / "observations"
WORKTREE = Path(CONFIG["worktree"])
SHA = CONFIG["merge"]
BASE_SHA = CONFIG["base"]
CONTRACT_HEAD = CONFIG["head"]
TREE = CONFIG["tree"]
KIND = "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_FREEZE_REQUALIFICATION_READBACK"
SUMMARY = "r1-language-support-parse-gate-projection-implementation-freeze-requalification-readback-summary.json"
MANIFEST = "r1-language-support-parse-gate-projection-implementation-freeze-requalification-readback-manifest.json"
TARGETS = (
    ("README", "readme", "r1-lspg-impl-requal-readme", "README.md", "main@df7f3d5a190d317a47c0fc1fb9405419e6b76828"),
    ("DOCUMENT_212", "doc212", "r1-lspg-impl-requal-doc212", "docs/212-r1-language-support-eligible-operation-projection-implementation-freeze-requalification.md", "R1 Language Support eligible operation projection / same-attempt gate 实现冻结重新资格化发布"),
    ("MILESTONES", "milestones", "r1-lspg-impl-requal-milestones", "docs/milestones.md", "R1 Language Support eligible operation projection / same-attempt gate 实现冻结重新资格化发布（条件状态）"),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/212-r1-language-support-eligible-operation-projection-implementation-freeze-requalification.md",
    "docs/milestones.md",
)
ASSET_FILES = (
    "veritrail-0.13.0-py3-none-any.whl",
    "veritrail_github_evidence-0.1.0-py3-none-any.whl",
    "run_readback.py",
    "verify_readbacks.py",
    "check_public_bytes.py",
    "prepare_environment_evidence.py",
    "prepare_lspg_impl_requalification_readback.py",
    "source.json",
    "api-preflight.json",
    "setup-history.json",
    "public-bytes-check.json",
    "installed-environment.json",
    f"ci-{CONFIG['pr_ci']}.json",
    f"ci-{CONFIG['main_ci']}.json",
    f"ci-{CONFIG['browser_ci']}.json",
)
'''
verifier = verifier[:start] + header + verifier[end:]
verifier = verifier.replace(
    "implementation-freeze candidate merge ancestry drifted",
    "implementation-freeze requalification merge ancestry drifted",
)
verifier = verifier.replace(
    "implementation-freeze candidate merge tree drifted",
    "implementation-freeze requalification merge tree drifted",
)
verifier = verifier.replace(
    "implementation-freeze candidate head tree drifted",
    "implementation-freeze requalification head tree drifted",
)
verifier = verifier.replace(
    "implementation-freeze candidate changed-file scope drifted",
    "implementation-freeze requalification changed-file scope drifted",
)
verifier = verifier.replace(
    '"manifest_kind": "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_CANDIDATE_READBACK"',
    '"manifest_kind": "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_FREEZE_REQUALIFICATION_READBACK"',
)
verifier = verifier.replace(
    '"parse_gate_projection_implementation_freeze_candidate": {',
    '"parse_gate_projection_implementation_freeze_requalification": {',
)
write_text(ROOT / "verify_readbacks.py", verifier)

shutil.copyfile(Path(__file__), ROOT / "prepare_lspg_impl_requalification_readback.py")
write_text(
    ROOT / "setup-history.json",
    json.dumps({"schema_version": "0.1", "observations": []}, sort_keys=True, separators=(",", ":")) + "\n",
)

print(ROOT)
