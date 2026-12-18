from __future__ import annotations
import hashlib, json, subprocess
from pathlib import Path
from typing import Any
from veritrail.acceptance_plan import verify_sealed_acceptance_plan
from veritrail.canonical import canonical_json_bytes, sha256_json
from veritrail_github.handoff_contracts import handoff_manifest_digest

ROOT=Path(r'C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-admission-audit-readback-output-1ffc449')
WORKTREE=Path(r'C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-admission-audit-readback-1ffc449')
SHA='1ffc4494dbbb61a056dcc8beed2530e7313f6116'
BASE_SHA='de0fdc6f01e1c99ae74259abd77640ad39d28038'
KIND='R1_POST_QUALIFICATION_ADMISSION_AUDIT_PAIRED_READBACK'
SUMMARY='r1-admission-audit-paired-readback-summary.json'
TARGETS=(
 ('README','readme','r1-admission-audit-readback-readme','README.md','admission witness / public qualification binding \u8fd9\u4e00\u95ee\u9898\u9762'),
 ('DOCUMENT_182','doc182','r1-admission-audit-readback-doc182','docs/182-r1-post-qualification-relation-set-admission-and-evidence-binding-system-audit.md','same semantic RelationSet does not inherit admission authority'),
 ('SYSTEM_MAP_114','system-map','r1-admission-audit-readback-system-map','docs/114-capability-boundary-and-system-map.md','Evidence \u53ea\u662f\u5019\u9009 public encoding \u4f4d\u7f6e'),
 ('MILESTONES','milestones','r1-admission-audit-readback-milestones','docs/milestones.md','Manifest \u53ea\u7ed1\u5b9a\u6587\u4ef6'),
)
PRESENTATION_FILES=(
 'AGENTS.md','README.md','docs/114-capability-boundary-and-system-map.md',
 'docs/182-r1-post-qualification-relation-set-admission-and-evidence-binding-system-audit.md',
 'docs/assets/veritrail-architecture.dot','docs/assets/veritrail-architecture.svg','docs/milestones.md',
)

def require(condition: object, message: str) -> None:
 if not condition: raise RuntimeError(message)

def read_json(path: Path) -> dict[str,Any]:
 value=json.loads(path.read_bytes()); require(isinstance(value,dict),f'{path} is not an object'); return value

def git(*args: str) -> str:
 r=subprocess.run(['git','-C',str(WORKTREE),*args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8')
 return r.stdout.strip()

def blob_sha1(data: bytes) -> str:
 return hashlib.sha1(f'blob {len(data)}\0'.encode('ascii')+data).hexdigest()

def main() -> int:
 require(git('rev-parse','HEAD')==SHA,'worktree SHA drifted')
 require(git('status','--porcelain')=='','worktree is not clean')
 rows=[]; summary_bytes=[]; sessions=set(); plan_ids=set(); plan_digests=set()
 for label,directory,plan_id,repository_path,marker in TARGETS:
  root=ROOT/directory
  raw=(root/SUMMARY).read_bytes(); summary=json.loads(raw)
  require(raw==canonical_json_bytes(summary)+b'\n',f'{label} summary not canonical')
  plan=read_json(root/'acceptance-bundle/sealed-acceptance-plan.json')
  report=read_json(root/'acceptance-bundle/acceptance-report.json')
  api=read_json(root/'github-api.json'); render=read_json(root/'github-public-render.json')
  handoff=read_json(root/'github-evidence-handoff.json')
  verify_sealed_acceptance_plan(plan)
  require(plan['plan_id']==plan_id and summary['target_commit_sha']==SHA,f'{label} identity drifted')
  require(plan['seal']['digest']==summary['plan_digest'],f'{label} plan digest drifted')
  require(sha256_json(api)==summary['api_evidence_sha256'],f'{label} API digest drifted')
  require(sha256_json(render)==summary['render_evidence_sha256'],f'{label} render digest drifted')
  require(sha256_json(report)==summary['report_sha256'],f'{label} report digest drifted')
  require(handoff_manifest_digest(handoff)==summary['handoff_digest'],f'{label} handoff digest drifted')
  require(summary['acceptance_kind']==KIND,f'{label} kind drifted')
  require(summary['boundary']=='ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT',f'{label} boundary drifted')
  require(summary['repository_path']==repository_path and summary['literal_marker']==marker,f'{label} target drifted')
  require(summary['marker_occurrences']==1 and summary['verdict']=='PASS',f'{label} verdict/marker drifted')
  require(summary['api_coverage']=='COMPLETE' and summary['render_coverage']=='COMPLETE',f'{label} coverage drifted')
  require(summary['top_level_http_status']==200 and summary['requested_equals_final'] is True,f'{label} navigation drifted')
  require(summary['samples_stable'] is True,f'{label} samples unstable')
  require(all(summary[k]==0 for k in ('active_streams','cleanup_errors','coverage_reasons','conflicts')),f'{label} retained defect')
  require(summary['installed_versions']=={'veritrail':'0.13.0','veritrail-github-evidence':'0.1.0'},f'{label} versions drifted')
  require(report['acceptance_id']==plan_id and report['verdict']=='PASS' and report['execution_status']=='COMPLETED',f'{label} report drifted')
  require(report['missing_evidence']==[] and all(x['status']=='PASS' for x in report['rule_results']),f'{label} report incomplete')
  aobs=api['metadata']['veritrail_observation']; robs=render['metadata']['veritrail_observation']
  ac=api['metadata']['github_collection']; rc=render['metadata']['github_public_render_collection']
  require(ac['access_mode']=='ANONYMOUS' and ac['visibility']=='PUBLIC' and ac['errors']==[],f'{label} API not anonymous clean public')
  require(rc['access_mode']=='ANONYMOUS_FRESH_CONTEXT' and rc['errors']==[] and rc['coverage_reasons']==[] and rc['cleanup_errors']==[],f'{label} render not fresh clean anonymous')
  require(api['facts']['commit']['sha']==SHA,f'{label} API commit drifted')
  require(render['facts']['target']['source_coordinates']['target_commit_sha']==SHA,f'{label} render commit drifted')
  exact_path=f'/NoctilumeDev/VeriTrail/blob/{SHA}/{repository_path}'
  nav=render['facts']['navigation']; window=render['facts']['content']['window']; body=rc['response_body_observation']
  require(nav['requested_url']['path']==exact_path and nav['final_url']['path']==exact_path,f'{label} URL drifted')
  require(window['stable_facts']['literal_markers']==[{'literal':marker,'rendered_text_occurrences':1}],f'{label} marker drifted')
  require(len(window['sample_digests'])==3 and len(set(window['sample_digests']))==1 and window['truncations']==[],f'{label} samples drifted')
  require(body['failure'] is None and body['active_streams']==0,f'{label} response body failed')
  require(body['delivered_response_body_bytes']==body['total_response_body_bytes'],f'{label} response byte accounting drifted')
  require(aobs['collection_session_id']==robs['collection_session_id']==summary['collection_session_id'],f'{label} paired session drifted')
  require(aobs['plan_digest']==robs['plan_digest']==summary['plan_digest'],f'{label} plan binding drifted')
  require(summary['collection_session_id'] not in sessions and plan_id not in plan_ids and summary['plan_digest'] not in plan_digests,f'{label} identity reused')
  sessions.add(summary['collection_session_id']); plan_ids.add(plan_id); plan_digests.add(summary['plan_digest']); summary_bytes.append(raw)
  rows.append({'label':label,'repository_path':repository_path,'literal_marker':marker,'plan_id':plan_id,'collection_session_id':summary['collection_session_id'],'plan_digest':summary['plan_digest'],'handoff_digest':summary['handoff_digest'],'api_evidence_sha256':summary['api_evidence_sha256'],'render_evidence_sha256':summary['render_evidence_sha256'],'report_sha256':summary['report_sha256'],'summary_sha256':hashlib.sha256(raw).hexdigest(),'api_facts_digest':aobs['facts_digest'],'render_facts_digest':robs['facts_digest'],'sample_digests':window['sample_digests'],'verdict':'PASS'})
 file_rows=[]
 for relative in PRESENTATION_FILES:
  data=(WORKTREE/relative).read_bytes(); actual=blob_sha1(data); expected=git('rev-parse',f'HEAD:{relative}')
  require(actual==expected,f'{relative} bytes drifted')
  file_rows.append({'path':relative,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'git_blob_sha1':actual})
 dot_same=git('rev-parse',f'{BASE_SHA}:docs/assets/veritrail-architecture.dot')==git('rev-parse','HEAD:docs/assets/veritrail-architecture.dot')
 svg_same=git('rev-parse',f'{BASE_SHA}:docs/assets/veritrail-architecture.svg')==git('rev-parse','HEAD:docs/assets/veritrail-architecture.svg')
 require(dot_same and svg_same,'architecture asset changed without audit')
 manifest={
  'schema_version':'0.1','manifest_kind':KIND,'boundary':'ANONYMOUS_PAIRED_API_RENDER_EXACT_SHA_INSTALLED_PRODUCT',
  'publication':{
   'pull_request':170,'head':'27990acab1bf40ffdda9a67a3b1cdd436b446504',
   'superseded_head_public_ci':{'head':'fb6c236086ffe6ce03662a793c88d47e3782688a','run_id':35612524398,'attempt':1,'result':'SUCCESS','jobs':'11/11'},
   'metadata_edit_dispatch':{'head':'27990acab1bf40ffdda9a67a3b1cdd436b446504','run_id':35615251763,'attempt':1,'result':'CANCELLED_BEFORE_TEST_STEPS','qualification':'NONE'},
   'qualifying_public_ci':{'run_id':35615253902,'attempt':1,'result':'SUCCESS','jobs':'11/11'},
   'exact_main':SHA,'public_ci':{'run_id':35618025910,'attempt':1,'result':'SUCCESS','jobs':'11/11'},
   'browser_smoke':{'run_id':35618026102,'attempt':1,'result':'SUCCESS','jobs':'1/1'},
  },
  'ordered_paired_targets':rows,'presentation_file_identities':file_rows,
  'architecture_asset_continuity':{'baseline_exact_main':BASE_SHA,'dot_blob_unchanged':dot_same,'svg_blob_unchanged':svg_same,'topology_change_claimed':False},
  'combined_summary_sha256':hashlib.sha256(b''.join(summary_bytes)).hexdigest(),'result':'PASS',
  'effective_state':['R1_RELATION_DERIVATION_FROZEN','R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_FROZEN','R1_POST_QUALIFICATION_RELATION_SET_ADMISSION_EVIDENCE_BINDING_PRECONTRACT_AUDITED','R1_RELATION_SET_ADMISSION_EVIDENCE_BINDING_CONTRACT_NOT_STARTED','R1_RELATION_SET_SLICE_COVERAGE_IMPLEMENTATION_NOT_STARTED'],
 }
 out=ROOT/'r1-admission-audit-paired-readback-manifest.json'; dp=ROOT/'r1-admission-audit-paired-readback-manifest.sha256'
 require(not out.exists() and not dp.exists(),'manifest output already exists')
 digest=sha256_json(manifest); out.write_bytes(canonical_json_bytes(manifest)+b'\n'); dp.write_text(f'{digest}  {out.name}\n',encoding='ascii',newline='\n')
 print(json.dumps({'manifest':str(out),'sha256_json':digest,'combined_summary_sha256':manifest['combined_summary_sha256'],'paired_targets':len(rows),'presentation_files':len(file_rows),'architecture_assets_unchanged':dot_same and svg_same,'result':'PASS'},indent=2))
 return 0
if __name__=='__main__': raise SystemExit(main())
