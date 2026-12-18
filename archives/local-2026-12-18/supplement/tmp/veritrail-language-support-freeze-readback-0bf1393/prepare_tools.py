from pathlib import Path
import hashlib,json,shutil

root=Path(__file__).resolve().parent
candidate=root.parent/'veritrail-language-support-contract-readback-78014cd'
runner=(root/'run_readback.py').read_text(encoding='utf-8')
runner=runner.replace('R1_LANGUAGE_SUPPORT_CONTRACT_PAIRED_READBACK','R1_LANGUAGE_SUPPORT_FREEZE_PAIRED_READBACK')
runner=runner.replace('r1-language-support-contract-paired-readback-summary.json','r1-language-support-freeze-paired-readback-summary.json')
runner=runner.replace('semantic contract candidate','contract freeze publication')
runner=runner.replace('contract-candidate exact-main SHA','freeze-publication exact-main SHA')
needle='''        return readback_plan(
            original_plan,
            plan_id=args.plan_id,
            target_label=args.target_label,
            **kwargs,
        )'''
assert needle in runner
runner=runner.replace(needle,'''        sealed = readback_plan(
            original_plan,
            plan_id=args.plan_id,
            target_label=args.target_label,
            **kwargs,
        )
        plan_path = args.output.parent / "sealed-input-plans" / (args.output.name + ".json")
        plan_path.parent.mkdir(parents=True, exist_ok=True)
        with plan_path.open("xb") as stream:
            stream.write(canonical_json_bytes(sealed) + b"\\n")
        return sealed''')
(root/'run_readback.py').write_text(runner,encoding='utf-8',newline='\n')

s=(candidate/'verify_readbacks.py').read_text(encoding='utf-8')
start=s.index('ROOT = Path(');end=s.index('\n\ndef require(',start)
header='''ASSET_ROOT = Path(__file__).resolve().parent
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
)'''
s=s[:start]+header+s[end:]
for old,new in [('36195619550','CONFIG["pr_ci"]'),('36197451442','CONFIG["main_ci"]'),('36197451327','CONFIG["browser_ci"]')]:s=s.replace(old,new)
start=s.index('    failure = read_json(');end=s.index('    raw_rows = read_json(',start)
s=s[:start]+'''    candidate_manifest = read_json(ASSET_ROOT / "candidate-manifest.json")
    require(sha256_json(candidate_manifest) == "285d72da03869e77e850a752912629acaa3455d56f200231946ed1c1970260f1", "candidate history drifted")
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
''' + s[end:]
s=s.replace('"R1_LANGUAGE_SUPPORT_CONTRACT_READBACK"','"R1_LANGUAGE_SUPPORT_FREEZE_READBACK"')
s=s.replace('"contract_candidate": {','"freeze_publication": {')
s=s.replace('"pull_request": 209','"pull_request": 210')
s=s.replace('"preserved_formal_error": failure,','"preserved_candidate_formal_error": failure,\n        "candidate_manifest_sha256_json": sha256_json(candidate_manifest),\n        "contract_sections_1_12_unchanged": True,')
(root/'verify_readbacks.py').write_text(s,encoding='utf-8',newline='\n')

raw=(candidate/'check_public_bytes.py').read_text(encoding='utf-8')
raw=raw.replace("sha='78014cd32cf539c3141ae066f6a7c40c0ac707ab'", "sha=json.loads((root/'source.json').read_bytes())['merge']")
raw=raw.replace('docs/197-r1-language-support-qualification-precontract-audit.md','docs/199-r1-language-support-qualification-contract-freeze-publication.md')
(root/'check_public_bytes.py').write_text(raw,encoding='utf-8',newline='\n')
target=root/'candidate-first-error';target.mkdir()
for p in (candidate/'observations/readme').iterdir():
    if p.is_file():shutil.copyfile(p,target/p.name)
print('Publication tools prepared; pre-observation Plans retained and candidate ERROR preserved.')
