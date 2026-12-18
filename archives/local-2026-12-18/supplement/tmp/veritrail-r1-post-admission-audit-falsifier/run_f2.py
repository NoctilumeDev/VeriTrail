from __future__ import annotations
import copy, hashlib, importlib.util, json, shutil, sys
from pathlib import Path
if len(sys.argv)!=3: raise SystemExit('usage: run_f2.py REPO_ROOT OUTPUT_ROOT')
root=Path(sys.argv[1]); out=Path(sys.argv[2]); src=root/'tests/fixtures/review-r1-schema-0.1/valid-complete'
if out.exists(): shutil.rmtree(out)
shutil.copytree(src,out)
def c14n(x): return json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(',',':'),sort_keys=True).encode()
def sem(d,p): return hashlib.sha256(c14n({'domain':d,'payload':p})).hexdigest()
def load(n): return json.loads((out/n).read_text(encoding='utf-8'))
def write(n,x): (out/n).write_bytes(c14n(x)+b'\n')
slices=load('review-slices.json'); removed=copy.deepcopy(slices['slices']); slices['slices']=[]
slices['slice_set_digest']=sem('veritrail.review.slice-set/0.1',{k:slices[k] for k in ('source_snapshot_digest','analysis_scope_digest','slice_policy_digest','derivation_profile_digest','fact_set_digest','relation_set_digest','slices')}); write('review-slices.json',slices)
ledger=load('coverage-ledger.json'); stage=next(s for s in ledger['stages'] if s['stage']=='SLICE_DERIVATION'); old_refs=copy.deepcopy(stage['denominator']['item_refs']); stage['denominator']['item_refs']=[]; stage['denominator']['source_digest']=sem('veritrail.review.coverage-denominator/0.1',{'stage':'SLICE_DERIVATION','item_refs':[]}); stage['eligible']=[]; stage['completed']=[]; stage['coverage_status']='COMPLETE'; stage['reason_codes']=[]; ledger['slice_set_digest']=slices['slice_set_digest']; ledger['coverage_ledger_digest']=sem('veritrail.review.coverage-ledger/0.1',{k:v for k,v in ledger.items() if k!='coverage_ledger_digest'}); write('coverage-ledger.json',ledger)
manifest=load('manifest.json')
for e in manifest['files']:
    if e['path'] in {'review-slices.json','coverage-ledger.json'}:
        doc=slices if e['path']=='review-slices.json' else ledger; field='slice_set_digest' if e['path']=='review-slices.json' else 'coverage_ledger_digest'; b=(out/e['path']).read_bytes(); e.update(size_bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),semantic_digest=doc[field])
write('manifest.json',manifest)
spec=importlib.util.spec_from_file_location('r1payload',root/'tests/test_review_r1_schema_payload.py'); mod=importlib.util.module_from_spec(spec); sys.modules['r1payload']=mod; spec.loader.exec_module(mod); mod.VALID_ROOT=out; T=mod.ReviewR1SchemaPayloadTests; T.setUpClass(); t=T(methodName='runTest')
checks=['test_valid_complete_bundle_matches_all_root_schemas','test_valid_artifact_files_are_exact_canonical_bytes','test_manifest_binds_exact_file_and_semantic_identities','test_cross_artifact_references_order_and_coverage_equations','test_policy_ordering_and_python_identifier_rules_are_conformant','test_anchor_bounds_and_import_literal_alignment_are_conformant','test_execution_time_and_manifest_outcome_require_cross_artifact_conformance','test_all_artifact_semantic_digests_recompute_from_frozen_projections']
for name in checks: getattr(t,name)()
policy=T.artifacts['review-policy.json']; facts=T.artifacts['fact-set.json']; eligible=[f['fact_id'] for f in facts['facts'] if f['fact_kind'] in policy['slice_policy']['anchor_fact_kinds']]
report={'exact_main':'54046c7a6c3fdea257d27e011aba77f1a74714c7','falsifier':'F2_SHRUNK_SLICE_DENOMINATOR','eligible_anchor_fact_ids':eligible,'removed_slice_ids':[s['slice_id'] for s in removed],'removed_slice_spec_refs':old_refs,'remaining_slices':0,'reported_slice_denominator_items':[],'coverage_stage_claim':stage['coverage_status'],'coverage_partition_equations_pass':all(mod.stage_partition_is_conformant(s) for s in ledger['stages']),'new_slice_set_digest':slices['slice_set_digest'],'new_coverage_ledger_digest':ledger['coverage_ledger_digest'],'selected_existing_checks_passed':checks}
(out/'falsifier-result.json').write_bytes(c14n(report)+b'\n'); print(hashlib.sha256(c14n(report)).hexdigest())
