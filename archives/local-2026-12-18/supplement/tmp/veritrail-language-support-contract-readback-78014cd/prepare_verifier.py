from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
old = root.parent / 'veritrail-r1-review-slice-input-obligation-contract-readback-assets-adbf2e5' / 'verify_r1_review_slice_input_obligation_contract_readbacks.py'
s = old.read_text(encoding='utf-8')
replacements = {
    'veritrail-r1-review-slice-input-obligation-contract-readback-output-adbf2e5': 'veritrail-language-support-contract-readback-78014cd/observations',
    'veritrail-r1-review-slice-input-obligation-contract-readback-adbf2e5': 'veritrail-r1-language-support-contract',
    'veritrail-r1-review-slice-input-obligation-contract-readback-assets-adbf2e5': 'veritrail-language-support-contract-readback-78014cd',
    'adbf2e50ee4cadb2b94e2b79e297c60f1c40a28b': '78014cd32cf539c3141ae066f6a7c40c0ac707ab',
    '0c2ab31671a89b7c96fb5a44c390c85e7820c8c5': 'de4eee7e953a0b95d52b973bee35a033e3901254',
    'c73f4007e6a7ffd8dffa0ba1a0d1d58167c85a9e': '8ce697cc2e60e3b784d69dd213c3bfc4e1ea2971',
    'dc05964476fbd856d1f26e0ea9f71fddeda50da2': 'cda0ee14fcc64349c634e4bba83c79cdce1df15c',
    'R1_REVIEW_SLICE_INPUT_OBLIGATION_CONTRACT': 'R1_LANGUAGE_SUPPORT_CONTRACT',
    'r1-review-slice-input-obligation-contract': 'r1-language-support-contract',
    'r1-language-support-contract-readback-readme': 'r1-ls-contract-readme-02',
    'r1-language-support-contract-readback-doc189': 'r1-ls-contract-doc198',
    'r1-language-support-contract-readback-milestones': 'r1-ls-contract-milestones',
    '"readme",': '"readme-02",',
    'DOCUMENT_189': 'DOCUMENT_198',
    '"doc189",': '"doc198",',
    'docs/189-r1-review-slice-admitted-graph-input-and-obligation-closure-contract.md': 'docs/198-r1-language-support-qualification-contract.md',
    'R1_REVIEW_SLICE_INPUT_OBLIGATION_CLOSURE_CONTRACT_CANDIDATE': 'R1_LANGUAGE_SUPPORT_QUALIFICATION_CONTRACT_CANDIDATE',
    'R1 ReviewSlice Admitted-Graph Input / Anchor-Spec Obligation Closure 合同 0.1': 'R1 Language Support Qualification 最小合同 0.1 候选',
    'run_r1_review_slice_input_obligation_contract_readback.py': 'run_readback.py',
    'verify_r1_review_slice_input_obligation_contract_readbacks.py': 'verify_readbacks.py',
    '"pull_request": 179': '"pull_request": 209',
    '35818391398': '36195619550',
    '35819851821': '36197451442',
    '35819851827': '36197451327',
}
for a,b in replacements.items():
    if a not in s:
        raise RuntimeError(f'missing replacement: {a}')
    s=s.replace(a,b)
s=s.replace('    "README.md",\n    "docs/198-', '    "README.md",\n    "docs/197-r1-language-support-qualification-precontract-audit.md",\n    "docs/198-')
s=s.replace('from veritrail.acceptance_plan import', 'from veritrail.acceptance_evaluation import evaluate_acceptance\nfrom veritrail_github.handoff import import_verified_handoff_evidence\nfrom veritrail.acceptance_plan import')
s=s.replace('    require(report["acceptance_id"] == plan_id,', '    recomputed = evaluate_acceptance(plan, list(import_verified_handoff_evidence(root / "github-evidence-handoff.json")), report["execution_status"])\n    for key, value in recomputed.items():\n        require(value == report[key], f"{label} Core recomputation drifted: {key}")\n    require(report["acceptance_id"] == plan_id,')
s=s.replace('    manifest = {', '''    failure = read_json(ASSET_ROOT / "formal-observation-01-error.json")
    require(failure["api_coverage"] == "ERROR", "first error was rewritten")
    require(failure["collection_session_id"] not in sessions, "first failure session reused")
    for name, expected in failure["artifact_sha256_bytes"].items():
        require(hashlib.sha256((ROOT / "readme" / name).read_bytes()).hexdigest() == expected, "first failure bytes changed")
    raw_rows = read_json(ASSET_ROOT / "public-bytes-check.json")
    require(raw_rows["target_commit_sha"] == SHA, "raw-source SHA drifted")
    require(len(raw_rows["files"]) == len(PRESENTATION_FILES), "raw-source scope drifted")
    for row in raw_rows["files"]:
        require(row["path"] in PRESENTATION_FILES, "unexpected raw-source path")
        data = (ASSET_ROOT / "public-bytes" / row["path"]).read_bytes()
        require(hashlib.sha256(data).hexdigest() == row["sha256"], "raw-source bytes drifted")
        require(blob_sha1(data) == git("rev-parse", f"{SHA}:{row['path']}"), "public-source bytes differ from exact Git blob")

    manifest = {''')
s=s.replace('        "readbacks": rows,', '        "readbacks": rows,\n        "preserved_formal_error": failure,\n        "public_source_bytes": raw_rows,\n        "core_reports_independently_recomputed": True,')
(root/'verify_readbacks.py').write_text(s,encoding='utf-8',newline='\n')

api=json.loads((root/'observations/readme/github-api.json').read_bytes())
render=json.loads((root/'observations/readme/github-public-render.json').read_bytes())
obs=api['metadata']['veritrail_observation']
collection=api['metadata']['github_collection']
failure={
    'identity':'formal README observation 1',
    'target_commit_sha':'78014cd32cf539c3141ae066f6a7c40c0ac707ab',
    'plan_id':'r1-ls-contract-readme',
    'plan_digest':obs['plan_digest'],
    'collection_session_id':obs['collection_session_id'],
    'api_coverage':obs['coverage'],
    'render_coverage':render['metadata']['veritrail_observation']['coverage'],
    'observed_errors':collection['errors'],
    'rate_limit_metadata':collection['probes'][0]['rate_limit_metadata_if_available'],
    'classification':'FORMAL_OBSERVATION_ERROR_ANONYMOUS_API_RATE_LIMIT_EXHAUSTED',
    'core_report_created':False,
    'handoff_created':False,
    'runner_sha256_bytes':hashlib.sha256((root/'run_readback.py').read_bytes()).hexdigest(),
    'artifact_sha256_bytes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((root/'observations/readme').iterdir()) if p.is_file()},
}
with (root/'formal-observation-01-error.json').open('x',encoding='utf-8',newline='\n') as f:
    json.dump(failure,f,ensure_ascii=False,sort_keys=True,separators=(',',':'));f.write('\n')
print('Prepared verifier; retained formal observation 1 as ERROR, no Core verdict.')
