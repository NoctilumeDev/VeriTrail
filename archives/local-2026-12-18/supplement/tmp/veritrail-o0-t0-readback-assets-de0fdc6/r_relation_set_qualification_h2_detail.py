from __future__ import annotations
import json, sys
from pathlib import Path
ROOT = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-post-qualification-audit")
PLUGIN = ROOT / "plugins" / "review-attention"
for location in (PLUGIN / "src", PLUGIN / "tests"):
    sys.path.insert(0, str(location))
import test_relation_observation_qualification as qt
case = qt.RelationObservationQualificationTests
case.setUpClass()
try:
    h1 = case.positive
    h2 = case._run_with_import_facts(inputs=case.inputs, derivation_id="rq-independent-qualified")
    print(json.dumps({"h1": h1.merged_candidates_copy(), "h2": h2.merged_candidates_copy()}, ensure_ascii=False, indent=2))
finally:
    case.tearDownClass()
