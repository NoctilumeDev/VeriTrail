from __future__ import annotations

import argparse
import ast
import hashlib
import inspect
import json
import sys
from pathlib import Path
from typing import Any

WORKTREE = Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract")
PLUGIN_ROOT = WORKTREE / "plugins" / "review-attention"
sys.path[:0] = [str(PLUGIN_ROOT / "src"), str(PLUGIN_ROOT / "tests")]

import test_language_support as language_support_tests
import test_source_operation_controller_integration as controller_tests
from veritrail_review import _execution_cell_application as fact_application
from veritrail_review import _source_operation_fact_worker as fact_worker

PARSE_OUTCOME_KEYS = {
    "ast_identity",
    "parse_outcome",
    "parse_outcomes",
    "parse_result",
    "parse_results",
    "parse_unit_outcomes",
    "syntax_status",
}


def recursive_keys(value: object) -> set[str]:
    keys: set[str] = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(key, str):
                keys.add(key)
            keys.update(recursive_keys(item))
    elif isinstance(value, list):
        for item in value:
            keys.update(recursive_keys(item))
    return keys


def parse_status(raw: bytes) -> str:
    text = raw.decode("utf-8", errors="strict")
    try:
        ast.parse(text, mode="exec", feature_version=(3, 10))
    except SyntaxError:
        return "SYNTAX_ERROR"
    return "SUCCESS"


def run_world(world_id: str, raw: bytes) -> dict[str, Any]:
    helper = language_support_tests.LanguageSupportPrivateClassifierTests()
    inputs = helper._inputs(
        [(b"pkg/unit.py", raw, "100644", "REGULAR_BLOB")]
    )
    result, attempts = (
        controller_tests.SourceOperationControllerIntegrationStageFTests.
        _run_fact_controller(inputs, derivation_id=f"parse-fulfillment-audit-{world_id.lower()}")
    )
    if len(attempts) != 2:
        raise RuntimeError("expected two required closed Fact Provider attempts")
    classification = attempts[0].classification.classification_document_copy()
    if any(
        attempt.classification.classification_document_copy() != classification
        for attempt in attempts
    ):
        raise RuntimeError("Fact Provider attempts did not share one exact classification")
    projections = [attempt.projection.projection_document_copy() for attempt in attempts]
    request_documents = [attempt.request_document for attempt in attempts]
    provider_runs = [json.loads(item) for item in result.provider_run_bytes]
    fact_set = json.loads(result.fact_set_document_bytes)
    key_universe: set[str] = set()
    for value in (*request_documents, *provider_runs, fact_set):
        key_universe.update(recursive_keys(value))
    parse_outcome_keys = sorted(key_universe.intersection(PARSE_OUTCOME_KEYS))
    request_body_rows = []
    for item in request_documents[0]["source_blobs"]:
        body = __import__("base64").b64decode(item["content_base64"], validate=True)
        request_body_rows.append(
            {
                "path_hex": item["git_path"]["git_path_hex"],
                "sha256": hashlib.sha256(body).hexdigest(),
                "size_bytes": len(body),
            }
        )
    terminal_shape = {
        "classification_dispositions": [
            item["disposition"] for item in classification["subjects"]
        ],
        "diagnostic_codes": [item.diagnostic_code for item in result.phase_results],
        "fact_count": len(fact_set["facts"]),
        "fact_kinds": [item["fact_kind"] for item in fact_set["facts"]],
        "fact_subject_spaces": [
            item["subject_space"] for item in fact_set["facts"]
        ],
        "normal_continuation_permitted": result.normal_continuation_permitted(),
        "overall_execution_status": result.overall_execution_status,
        "parse_outcome_keys": parse_outcome_keys,
        "phase_statuses": [item.phase_status.value for item in result.phase_results],
        "provider_run_statuses": [
            item.provider_run_status.value for item in result.phase_results
        ],
        "provider_run_top_level_keys": sorted(provider_runs[0]),
        "reported_fact_counts": [
            len(item.reported_fact_ids) for item in result.phase_results
        ],
    }
    return {
        "world_id": world_id,
        "exact_source": {
            "path_hex": b"pkg/unit.py".hex(),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "size_bytes": len(raw),
        },
        "independent_python_3_10_parse": parse_status(raw),
        "language_support": {
            "classification_digest": classification["classification_digest"],
            "denominator_count": classification["denominator_count"],
            "eligible_count": classification["eligible_count"],
            "function": classification["language_support_function"],
            "subject_identities": [
                item["subject_identity"] for item in classification["subjects"]
            ],
        },
        "source_operation": {
            "attempt_count": len(attempts),
            "operation_kinds": [
                item["operation_coordinate"]["operation_kind"]
                for item in projections
            ],
            "operation_subject_counts": [
                len(item["operation_subject_ids"]) for item in projections
            ],
            "protocols": [item["protocol"] for item in request_documents],
            "provider_descriptors": [
                item["operation_coordinate"]["provider_descriptor"]
                for item in projections
            ],
            "request_bodies": request_body_rows,
            "same_budget_context": len({id(item.context) for item in attempts}) == 1,
            "same_parent_attempt": len(
                {id(item.parent_eligibility) for item in attempts}
            ) == 1,
        },
        "terminal_shape": terminal_shape,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise RuntimeError("output already exists")
    worlds = [
        run_world("PFQ-VALID", b"def ok():\n 0\n"),
        run_world("PFQ-SYNTAX-ERROR", b"def broken(:\n"),
    ]
    if worlds[0]["exact_source"]["size_bytes"] != worlds[1]["exact_source"]["size_bytes"]:
        raise RuntimeError("paired sources must have equal size")
    report = {
        "schema_version": "0.1",
        "audit_kind": "R1_PARSE_FULFILLMENT_CONTROL_LOOP_AUDIT",
        "exact_main": "0c82c55a521750698c969b26221bf776530aec16",
        "fact_provider_executes_ast_parse": (
            "ast.parse" in inspect.getsource(fact_application.run_closed_test_provider)
            or "ast.parse" in inspect.getsource(fact_worker)
        ),
        "paired_terminal_shape_equal": (
            worlds[0]["terminal_shape"] == worlds[1]["terminal_shape"]
        ),
        "worlds": worlds,
    }
    raw = json.dumps(report, sort_keys=True, separators=(",", ":")) + "\n"
    args.output.write_text(raw, encoding="utf-8", newline="\n")
    print(json.dumps({
        "bytes": len(raw.encode("utf-8")),
        "output": str(args.output),
        "paired_terminal_shape_equal": report["paired_terminal_shape_equal"],
        "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
