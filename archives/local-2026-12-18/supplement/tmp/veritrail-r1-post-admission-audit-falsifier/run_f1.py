from __future__ import annotations
import dataclasses, hashlib, inspect, json, sys
from pathlib import Path
if len(sys.argv)!=3: raise SystemExit('usage: run_f1.py REPO_ROOT OUTPUT')
root=Path(sys.argv[1]); output=Path(sys.argv[2]); plugin=root/'plugins/review-attention'; sys.path[:0]=[str(plugin/'src'),str(plugin/'tests')]
import test_relation_observation_qualification as support_module
from veritrail_review import _relation_set_admission as admission
from veritrail_review._relation_set_admission_values import OwnedRelationSetAdmissionState

def c14n(x): return json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(',',':'),sort_keys=True).encode()
S=support_module.RelationObservationQualificationTests; S.setUpClass()
try:
    q1=S.positive
    q2=S._run_with_import_facts(inputs=S.inputs,derivation_id='post-admission-audit-independent-attempt')
    a1=admission.admit_relation_set_for_private_closed_proof(q1)
    a2=admission.admit_relation_set_for_private_closed_proof(q2)
    slice_schema=json.loads((root/'schemas/review-slice-set-0.1.schema.json').read_text(encoding='utf-8'))
    report={
      'exact_main':'54046c7a6c3fdea257d27e011aba77f1a74714c7',
      'falsifier':'F1_ADMISSION_AUTHORITY_CANNOT_BE_REBUILT_FROM_SLICE_SEMANTIC_COORDINATES',
      'same_relation_set_digest':a1.relation_set_digest==a2.relation_set_digest,
      'same_fact_set_digest':a1.fact_set_digest==a2.fact_set_digest,
      'different_relation_set_file_bytes':a1.relation_set_document_bytes!=a2.relation_set_document_bytes,
      'different_admission_witness_bytes':a1.admission_witness_bytes!=a2.admission_witness_bytes,
      'different_admission_witness_digest':a1.admission_witness_digest!=a2.admission_witness_digest,
      'admit_signature':str(inspect.signature(admission.admit_relation_set_for_private_closed_proof)),
      'evidence_projection_signature':str(inspect.signature(admission.project_private_derivation_evidence_0_2)),
      'owned_admission_state_fields':[f.name for f in dataclasses.fields(OwnedRelationSetAdmissionState)],
      'state_owns_fact_set_document':hasattr(a1,'fact_set_document_bytes'),
      'state_owns_review_policy_document':hasattr(a1,'review_policy_document_bytes'),
      'slice_set_required_fields':slice_schema['required'],
      'slice_set_binds_admission_witness':any('admission' in k or 'qualification' in k for k in slice_schema['properties']),
      'slice_set_relation_binding_fields':[k for k in slice_schema['properties'] if 'relation' in k],
    }
finally:
    S.tearDownClass()
output.parent.mkdir(parents=True,exist_ok=True); output.write_bytes(c14n(report)+b'\n'); print(hashlib.sha256(c14n(report)).hexdigest())
