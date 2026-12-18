from __future__ import annotations

import json
import shutil
from pathlib import Path


PROJECTS = Path(r"C:\Users\lenovo\Desktop\GitHubProjects")
SOURCE = PROJECTS / "tmp" / "veritrail-language-support-parse-gate-freeze-readback-e099726"
ROOT = PROJECTS / "tmp" / "veritrail-language-support-parse-gate-implementation-candidate-readback-e69ff64"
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
    "base": "b69527ec3a4c3037be730144c29b0ce2468940fc",
    "browser_ci": 36335678884,
    "head": "91cda857de363ea82b5866d9870f49cc8e58ab46",
    "main_ci": 36335678882,
    "merge": "e69ff64333300fc01bd89eb3dfbe69f447048b40",
    "pr_ci": 36334206045,
    "pull_request": 230,
    "tree": "cbf4e9597e1e719f7388080d788c5e40afc0f8e9",
    "worktree": str(WORKTREE),
}
write_text(
    ROOT / "source.json",
    json.dumps(source, sort_keys=True, separators=(",", ":")) + "\n",
)

runner = (SOURCE / "run_readback.py").read_text(encoding="utf-8")
for old, new in (
    (
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_FREEZE_READBACK",
        "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_CANDIDATE_READBACK",
    ),
    (
        "r1-language-support-parse-gate-projection-contract-freeze-readback-summary.json",
        "r1-language-support-parse-gate-projection-implementation-candidate-readback-summary.json",
    ),
    ("contract-freeze target", "private implementation-freeze candidate target"),
    (
        "r1-language-support-parse-gate-projection-contract-freeze",
        "r1-language-support-parse-gate-projection-implementation-candidate",
    ),
    (
        "Parse-gate contract-freeze exact-main SHA",
        "Parse-gate implementation-candidate exact-main SHA",
    ),
    (
        "Language Support Parse-gate contract-freeze readback",
        "Language Support Parse-gate implementation-candidate readback",
    ),
):
    if old not in runner:
        raise RuntimeError(f"runner template drifted: {old}")
    runner = runner.replace(old, new)
write_text(ROOT / "run_readback.py", runner)

raw = (SOURCE / "check_public_bytes.py").read_text(encoding="utf-8")
old_paths = (
    "paths=['AGENTS.md','README.md',"
    "'docs/208-r1-language-support-eligible-operation-projection-contract.md',"
    "'docs/209-r1-language-support-eligible-operation-projection-contract-freeze-publication.md',"
    "'docs/milestones.md']"
)
new_paths = (
    "paths=['AGENTS.md','README.md',"
    "'docs/210-r1-language-support-eligible-operation-projection-implementation-freeze-candidate.md',"
    "'docs/milestones.md']"
)
if old_paths not in raw:
    raise RuntimeError("raw-source path template drifted")
raw = raw.replace(old_paths, new_paths)
raw = raw.replace(
    "5/5 anonymous exact-SHA public files equal Git blob bytes",
    "4/4 anonymous exact-SHA public files equal Git blob bytes",
)
write_text(ROOT / "check_public_bytes.py", raw)

environment = (SOURCE / "prepare_environment_evidence.py").read_text(encoding="utf-8")
environment = environment.replace(
    "VeriTrail-parse-gate-freeze-readback-preflight",
    "VeriTrail-parse-gate-implementation-candidate-readback-preflight",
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
KIND = "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_CANDIDATE_READBACK"
SUMMARY = "r1-language-support-parse-gate-projection-implementation-candidate-readback-summary.json"
MANIFEST = "r1-language-support-parse-gate-projection-implementation-candidate-readback-manifest.json"
TARGETS = (
    ("README", "readme", "r1-lspg-impl-cand-readme", "README.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRIVATE_IMPLEMENTATION_FREEZE_CANDIDATE"),
    ("DOCUMENT_210", "doc210", "r1-lspg-impl-cand-doc210", "docs/210-r1-language-support-eligible-operation-projection-implementation-freeze-candidate.md", "R1 Language Support eligible operation projection / same-attempt gate 实现冻结候选"),
    ("MILESTONES", "milestones", "r1-lspg-impl-cand-milestones", "docs/milestones.md", "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_PRIVATE_IMPLEMENTATION_FREEZE_CANDIDATE"),
)
PRESENTATION_FILES = (
    "AGENTS.md",
    "README.md",
    "docs/210-r1-language-support-eligible-operation-projection-implementation-freeze-candidate.md",
    "docs/milestones.md",
)
ASSET_FILES = (
    "veritrail-0.13.0-py3-none-any.whl",
    "veritrail_github_evidence-0.1.0-py3-none-any.whl",
    "run_readback.py",
    "verify_readbacks.py",
    "check_public_bytes.py",
    "prepare_environment_evidence.py",
    "prepare_lspg_impl_candidate_readback.py",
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
    "contract-freeze publication merge ancestry drifted",
    "implementation-freeze candidate merge ancestry drifted",
)
verifier = verifier.replace(
    "contract-freeze publication merge tree drifted",
    "implementation-freeze candidate merge tree drifted",
)
verifier = verifier.replace(
    "contract-freeze publication head tree drifted",
    "implementation-freeze candidate head tree drifted",
)
verifier = verifier.replace(
    "contract-freeze publication changed-file scope drifted",
    "implementation-freeze candidate changed-file scope drifted",
)
verifier = verifier.replace(
    '"manifest_kind": "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_CONTRACT_FREEZE_READBACK"',
    '"manifest_kind": "R1_LANGUAGE_SUPPORT_PARSE_GATE_PROJECTION_IMPLEMENTATION_CANDIDATE_READBACK"',
)
verifier = verifier.replace(
    '"parse_gate_projection_contract_freeze_publication": {',
    '"parse_gate_projection_implementation_freeze_candidate": {',
)
write_text(ROOT / "verify_readbacks.py", verifier)

shutil.copyfile(Path(__file__), ROOT / "prepare_lspg_impl_candidate_readback.py")
write_text(
    ROOT / "setup-history.json",
    json.dumps({"schema_version": "0.1", "observations": []}, sort_keys=True, separators=(",", ":")) + "\n",
)

print(ROOT)
