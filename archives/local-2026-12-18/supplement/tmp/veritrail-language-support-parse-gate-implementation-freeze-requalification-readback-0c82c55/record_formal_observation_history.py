from __future__ import annotations

import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
summary_name = "r1-language-support-parse-gate-projection-implementation-freeze-requalification-readback-summary.json"
specs = (
    ("FORMAL-MILESTONES-001", "milestones", "r1-lspg-impl-requal-milestones"),
    ("FORMAL-MILESTONES-002", "milestones-2", "r1-lspg-impl-requal-milestones-2"),
)
observations = []
for index, (identity, directory, expected_plan_id) in enumerate(specs, start=1):
    out = root / "observations" / directory
    if (out / summary_name).exists():
        raise RuntimeError(f"{identity} unexpectedly has a final summary")
    plan = json.loads((root / "observations" / "sealed-input-plans" / f"{directory}.json").read_bytes())
    report = json.loads((out / "acceptance-bundle" / "acceptance-report.json").read_bytes())
    render = json.loads((out / "github-public-render.json").read_bytes())
    if plan["plan_id"] != expected_plan_id:
        raise RuntimeError(f"{identity} Plan identity drifted")
    log = f"""FORMAL OBSERVATION ERROR
target: MILESTONES
plan_id: {expected_plan_id}
output: observations/{directory}
runner_exit_code: 1
product_report_verdict: PASS
product_execution_status: COMPLETED
qualification_result: ERROR
exception: FileNotFoundError [Errno 2]
failed_step: write final requalification readback summary
cause: Windows path length at the long summary filename
history_rule: preserve this identity; a later observation must use a fresh Plan, session, and output
"""
    log_path = root / f"formal-observation-milestones-{index:03d}-error.txt"
    log_path.write_text(log, encoding="utf-8", newline="\n")
    observations.append({
        "classification": "POST_OBSERVATION_SUMMARY_PATH_LIMIT_ERROR",
        "core_execution_status": report["execution_status"],
        "core_report_verdict": report["verdict"],
        "detail": "The formal anonymous product observation and Core report completed, but the runner exited 1 while writing the final long-named readback summary because the long asset-root path exceeded the Windows path boundary. This identity is non-qualifying and must not be overwritten.",
        "error_log": log_path.name,
        "error_log_sha256": hashlib.sha256(log_path.read_bytes()).hexdigest(),
        "formal_plan_created": True,
        "formal_session_created": True,
        "id": identity,
        "output": f"observations/{directory}",
        "plan_digest": plan["seal"]["digest"],
        "plan_id": plan["plan_id"],
        "product_observation": True,
        "qualification_result": "ERROR",
        "result": "ERROR",
        "session_id": render["metadata"]["veritrail_observation"]["collection_session_id"],
        "stage": "formal-installed-product-readback-postprocessing",
        "summary_created": False,
        "target_commit_sha": "0c82c55a521750698c969b26221bf776530aec16",
        "target_label": "MILESTONES",
    })
history = {"schema_version": "0.1", "observations": observations}
(root / "formal-observation-history.json").write_text(
    json.dumps(history, sort_keys=True, separators=(",", ":")) + "\n",
    encoding="utf-8",
    newline="\n",
)
print(json.dumps(history, ensure_ascii=True, indent=2, sort_keys=True))
