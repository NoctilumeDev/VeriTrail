from __future__ import annotations
import copy, hashlib, json, sys
from dataclasses import replace
from pathlib import Path
from unittest import mock
ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-post-qualification-audit")
PLUGIN = ROOT / "plugins" / "review-attention"
for location in (PLUGIN / "src", PLUGIN / "tests"):
    sys.path.insert(0, str(location))
import test_relation_observation_qualification as qt
from veritrail_review import _relation_observation_qualification as q
from veritrail_review.canonical import canonical_json_bytes, semantic_digest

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

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def semantic_projection(relations, conflicts):
    return canonical_json_bytes({
        "relations": [{k: copy.deepcopy(v) for k, v in item.items() if k != "provenance_refs"} for item in relations],
        "conflicts": [{k: copy.deepcopy(v) for k, v in item.items() if k != "provenance_refs"} for item in conflicts],
    })

def main():
    case = qt.RelationObservationQualificationTests
    case.setUpClass()
    try:
        h1 = case.positive
        h2 = case._run_with_import_facts(inputs=case.inputs, derivation_id="rq-independent-qualified")
        original = q.run_prepared_relation_observation_attempt
        def omit_one_outcome(prepared):
            phase = original(prepared)
            if phase.provider_descriptor.provider_id != "closed-relation-provider-b":
                return phase
            outcomes = list(phase.observation_outcomes_copy())
            assert len(outcomes) >= 2
            return replace(phase, observation_outcome_bytes=tuple(canonical_json_bytes(item) for item in outcomes[:-1]))
        with mock.patch.object(q, "run_prepared_relation_observation_attempt", side_effect=omit_one_outcome):
            h3 = case._run_with_import_facts(inputs=case.inputs, derivation_id="rq-positive")
        rows = {}
        for name, result in (("H1", h1), ("H2", h2), ("H3", h3)):
            relations, conflicts = q._compose_candidates(result.relation_phase_results)
            artifact = make_relation_set(result, relations, conflicts)
            raw = canonical_json_bytes(artifact)
            semantic = semantic_projection(relations, conflicts)
            rows[name] = {
                "derivation_id": result.derivation_id,
                "qualification_status": result.qualification_status,
                "qualification_digest": result.qualification_digest,
                "relation_ids": [item["relation_id"] for item in relations],
                "raw_phase_projection_sha256": digest(canonical_json_bytes([*relations, *conflicts])),
                "semantic_projection_sha256": digest(semantic),
                "relation_set_digest": artifact["relation_set_digest"],
                "relation_set_canonical_json_sha256": digest(raw),
            }
        report = {
            "exact_main": "de0fdc6f01e1c99ae74259abd77640ad39d28038",
            "matrix": rows,
            "comparisons": {
                "H1_H2_relation_ids_equal": rows["H1"]["relation_ids"] == rows["H2"]["relation_ids"],
                "H1_H2_semantic_projection_equal": rows["H1"]["semantic_projection_sha256"] == rows["H2"]["semantic_projection_sha256"],
                "H1_H2_relation_set_digest_equal": rows["H1"]["relation_set_digest"] == rows["H2"]["relation_set_digest"],
                "H1_H2_relation_set_file_bytes_equal": rows["H1"]["relation_set_canonical_json_sha256"] == rows["H2"]["relation_set_canonical_json_sha256"],
                "H1_H3_raw_phase_projection_equal": rows["H1"]["raw_phase_projection_sha256"] == rows["H3"]["raw_phase_projection_sha256"],
                "H1_H3_relation_set_digest_equal_if_bad_assembler_bypasses_qualification": rows["H1"]["relation_set_digest"] == rows["H3"]["relation_set_digest"],
                "H1_H3_relation_set_file_bytes_equal_if_bad_assembler_bypasses_qualification": rows["H1"]["relation_set_canonical_json_sha256"] == rows["H3"]["relation_set_canonical_json_sha256"],
            },
            "claim_boundary": [
                "H1 and H2 are independent QUALIFIED attempts over identical frozen inputs.",
                "H3 is NOT_QUALIFIED after one observation outcome is removed while raw phase candidates remain unchanged.",
                "H3 RelationSet values are counterfactual outputs from a deliberately bad assembler; current runtime does not publish them.",
                "RelationSet semantic identity excludes provider provenance, while complete file bytes retain provenance refs.",
            ],
        }
        out = Path(sys.argv[1])
        out.write_bytes(canonical_json_bytes(report) + b"\n")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        print(f"report_path={out}")
        print(f"report_sha256={digest(out.read_bytes())}")
    finally:
        case.tearDownClass()
if __name__ == "__main__":
    main()
