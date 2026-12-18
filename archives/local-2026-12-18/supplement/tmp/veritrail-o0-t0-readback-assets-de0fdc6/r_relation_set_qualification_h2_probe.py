from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-post-qualification-audit")
PLUGIN = ROOT / "plugins" / "review-attention"
for location in (PLUGIN / "src", PLUGIN / "tests"):
    sys.path.insert(0, str(location))
import test_relation_observation_qualification as qt
from veritrail_review.canonical import canonical_json_bytes

def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()

def raw_relation_projection(result):
    return canonical_json_bytes(list(result.merged_candidates_copy()))

def receipt_projection(result):
    return canonical_json_bytes(list(result.observation_receipts_copy()))

def provider_runs(result):
    return result.relation_provider_runs_copy()

def provider_run_ids(result):
    return [str(item["provider_run_id"]) for item in provider_runs(result)]

def main():
    case = qt.RelationObservationQualificationTests
    case.setUpClass()
    try:
        h1 = case.positive
        h2 = case._run_with_import_facts(
            inputs=case.inputs,
            derivation_id="rq-independent-qualified",
        )
        h1_rel = raw_relation_projection(h1)
        h2_rel = raw_relation_projection(h2)
        h1_receipts = receipt_projection(h1)
        h2_receipts = receipt_projection(h2)
        report = {
            "exact_main": "de0fdc6f01e1c99ae74259abd77640ad39d28038",
            "probe": "independent qualified attempts over identical frozen inputs",
            "h1": {
                "derivation_id": h1.derivation_id,
                "qualification_status": h1.qualification_status,
                "qualification_digest": h1.qualification_digest,
                "relation_projection_sha256": sha_bytes(h1_rel),
                "observation_receipt_projection_sha256": sha_bytes(h1_receipts),
                "provider_run_ids": provider_run_ids(h1),
            },
            "h2": {
                "derivation_id": h2.derivation_id,
                "qualification_status": h2.qualification_status,
                "qualification_digest": h2.qualification_digest,
                "relation_projection_sha256": sha_bytes(h2_rel),
                "observation_receipt_projection_sha256": sha_bytes(h2_receipts),
                "provider_run_ids": provider_run_ids(h2),
            },
            "comparisons": {
                "relation_projection_bytes_equal": h1_rel == h2_rel,
                "qualification_digest_equal": h1.qualification_digest == h2.qualification_digest,
                "observation_receipt_projection_bytes_equal": h1_receipts == h2_receipts,
                "provider_run_ids_equal": provider_run_ids(h1) == provider_run_ids(h2),
            },
            "claim_boundary": [
                "Both attempts are independently QUALIFIED over the same exact frozen inputs.",
                "The probe compares the private semantic candidate projection, not complete public RelationSet artifact bytes.",
                "It distinguishes semantic relation identity from attempt, receipt, and qualification identity.",
            ],
        }
        out = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-o0-t0-readback-assets-de0fdc6\r-relation-set-qualification-h2-probe-3.10.json")
        out.write_bytes(canonical_json_bytes(report) + b"\n")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        print(f"report_path={out}")
        print(f"report_sha256={sha_bytes(out.read_bytes())}")
    finally:
        case.tearDownClass()

if __name__ == "__main__":
    main()
