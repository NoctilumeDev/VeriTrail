from __future__ import annotations
import copy, hashlib, json, sys
from dataclasses import replace
from pathlib import Path
from unittest import mock
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-o0-t0-readback-de0fdc6")
PLUGIN = ROOT / "plugins" / "review-attention"
for location in (PLUGIN / "src", PLUGIN / "tests"):
    sys.path.insert(0, str(location))
import test_relation_observation_qualification as qt
from veritrail_review import _relation_observation_qualification as q
from veritrail_review.canonical import canonical_json_bytes, semantic_digest

def validator(name):
    schemas = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "schemas").glob("review-*.schema.json"))}
    registry = Registry().with_resources([(s["$id"], Resource.from_contents(s)) for s in schemas.values()])
    return Draft202012Validator(schemas[name], registry=registry, format_checker=FormatChecker())

def errors(checker, document):
    return sorted("/".join(str(p) for p in e.absolute_path) or "/" for e in checker.iter_errors(document))

def make_relation_set(result, relations, conflicts):
    payload = {
        "source_snapshot_digest": result.source_snapshot_digest,
        "analysis_scope_digest": result.analysis_scope_digest,
        "derivation_profile_digest": result.derivation_profile_digest,
        "fact_set_digest": result.fact_set_digest,
        "relations": [{k: copy.deepcopy(v) for k, v in item.items() if k != "provenance_refs"} for item in relations],
        "conflicts": [{k: copy.deepcopy(v) for k, v in item.items() if k != "provenance_refs"} for item in conflicts],
    }
    return {
        "artifact_kind": "RELATION_SET",
        "schema_version": "0.1",
        "canonicalization_profile": "veritrail-json-c14n/1",
        "source_snapshot_digest": result.source_snapshot_digest,
        "policy_digest": result.policy_digest,
        "analysis_scope_digest": result.analysis_scope_digest,
        "derivation_profile_digest": result.derivation_profile_digest,
        "fact_set_digest": result.fact_set_digest,
        "relations": copy.deepcopy(list(relations)),
        "conflicts": copy.deepcopy(list(conflicts)),
        "relation_set_digest": semantic_digest("veritrail.review.relation-set/0.1", payload),
    }

def main():
    case = qt.RelationObservationQualificationTests
    case.setUpClass()
    try:
        qualified = case.positive
        original = q.run_prepared_relation_observation_attempt
        def omit_one_outcome(prepared):
            phase = original(prepared)
            if phase.provider_descriptor.provider_id != "closed-relation-provider-b":
                return phase
            outcomes = list(phase.observation_outcomes_copy())
            assert len(outcomes) >= 2
            return replace(phase, observation_outcome_bytes=tuple(canonical_json_bytes(item) for item in outcomes[:-1]))
        with mock.patch.object(q, "run_prepared_relation_observation_attempt", side_effect=omit_one_outcome):
            unqualified = case._run_with_import_facts(inputs=case.inputs, derivation_id="rq-positive")
        qc, qx = q._compose_candidates(qualified.relation_phase_results)
        uc, ux = q._compose_candidates(unqualified.relation_phase_results)
        qbytes = canonical_json_bytes([*qc, *qx])
        ubytes = canonical_json_bytes([*uc, *ux])
        assert qbytes == ubytes
        relation_set = make_relation_set(qualified, qc, qx)
        relation_validator = validator("review-relation-set-0.1.schema.json")
        assert errors(relation_validator, relation_set) == []
        relation_probe = copy.deepcopy(relation_set)
        relation_probe["qualification_digest"] = qualified.qualification_digest
        relation_probe_errors = errors(relation_validator, relation_probe)
        base = ROOT / "tests" / "fixtures" / "review-r1-schema-0.1" / "valid-complete"
        evidence = json.loads((base / "derivation-evidence.json").read_text(encoding="utf-8"))
        evidence["schema_version"] = "0.1.1"
        evidence["relation_qualification_digest"] = qualified.qualification_digest
        evidence_probe_errors = errors(validator("review-derivation-evidence-0.1.1.schema.json"), evidence)
        manifest = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
        manifest["files"].append({"role":"RELATION_QUALIFICATION","path":"relation-qualification.json","sha256":"0"*64,"size_bytes":0,"semantic_digest":qualified.qualification_digest})
        manifest_probe_errors = errors(validator("review-derivation-manifest-0.1.schema.json"), manifest)
        receipts = unqualified.observation_receipts_copy()
        report = {
            "exact_main": "de0fdc6f01e1c99ae74259abd77640ad39d28038",
            "falsifier": "same candidate projection, different qualification history",
            "qualified_history": {
                "qualification_status": qualified.qualification_status,
                "required_observation_closure": qualified.required_observation_closure,
                "candidate_composition_status": qualified.candidate_composition_status,
                "qualification_digest": qualified.qualification_digest,
                "merged_relation_ids": [i["relation_id"] for i in qualified.merged_candidates_copy()],
            },
            "unqualified_history": {
                "qualification_status": unqualified.qualification_status,
                "required_observation_closure": unqualified.required_observation_closure,
                "candidate_composition_status": unqualified.candidate_composition_status,
                "qualification_digest": unqualified.qualification_digest,
                "reason_codes": list(unqualified.reason_codes),
                "missing_observation_item_ids": sorted(i for r in receipts for i in r["missing_observation_item_ids"]),
                "raw_phase_relation_ids": sorted({i["relation_id"] for p in unqualified.relation_phase_results for i in p.canonical_relations_copy()}),
                "merged_relation_ids": [i["relation_id"] for i in unqualified.merged_candidates_copy()],
            },
            "projection": {
                "raw_candidate_projection_equal": True,
                "raw_candidate_projection_sha256": hashlib.sha256(qbytes).hexdigest(),
                "public_relation_set_schema_valid": True,
                "public_relation_set_digest": relation_set["relation_set_digest"],
                "public_relation_set_sha256": hashlib.sha256(canonical_json_bytes(relation_set)).hexdigest(),
                "public_relation_ids": [i["relation_id"] for i in relation_set["relations"]],
                "relation_set_fields": sorted(relation_set),
            },
            "binding_probe": {
                "relation_set_rejects_qualification_field": bool(relation_probe_errors),
                "relation_set_error_paths": relation_probe_errors,
                "derivation_evidence_rejects_qualification_field": bool(evidence_probe_errors),
                "derivation_evidence_error_paths": evidence_probe_errors,
                "complete_manifest_rejects_ninth_qualification_file": bool(manifest_probe_errors),
                "complete_manifest_error_paths": manifest_probe_errors,
            },
            "claim_boundary": {
                "proved": [
                    "private histories can preserve identical canonical candidate content while qualification differs",
                    "the current RelationSet schema accepts the candidate content without a qualification binding",
                    "current RelationSet, DerivationEvidence 0.1.1, and Manifest 0.1 cannot carry the qualification binding probe",
                ],
                "not_proved": [
                    "the unqualified history is eligible for RelationSet admission",
                    "a qualification field must enter RelationSet semantic identity",
                    "a ninth standalone artifact is the minimal correction",
                ],
            },
        }
        print(canonical_json_bytes(report).decode("utf-8"))
    finally:
        case.tearDownClass()
if __name__ == "__main__": main()
