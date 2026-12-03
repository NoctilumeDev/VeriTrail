from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPOSITORY_ROOT / "scripts" / "post_r1_oracle_falsifier_qualification.py"
PLAN_PATH = (
    REPOSITORY_ROOT
    / "docs"
    / "post-r1-oracle-falsifier-qualification-plan-0.1.json"
)
SPEC = importlib.util.spec_from_file_location("post_r1_oracle_falsifier", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = module
SPEC.loader.exec_module(module)


def _selected_records(plan: dict) -> list:
    values = plan["sealed_reference_expectation"]["selected_records"].values()
    return [
        module.TerminalRecord(
            git_mode=value["git_mode"],
            git_object_type=value["git_object_type"],
            git_oid_sha1=value["git_oid_sha1"],
            git_path_hex=value["git_path_hex"],
        )
        for value in values
    ]


def _synthetic_plan_and_envelope() -> tuple[dict, dict]:
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    records = _selected_records(plan)
    raw = module.encode_records(records)
    plan = copy.deepcopy(plan)
    expected = plan["sealed_reference_expectation"]
    expected["terminal_entry_count"] = len(records)
    expected["entry_kind_counts"] = module.kind_counts(records)
    expected["raw_ls_tree_sha256"] = module._sha256(raw)
    expected["canonical_records_sha256"] = module._sha256(
        module.canonical_records_bytes(records)
    )
    envelope = module.make_envelope(
        plan,
        raw=raw,
        plan_sha256="a" * 64,
        runtime={
            "git_version": "fixture",
            "git_executable_name": "git",
            "git_executable_sha256": "b" * 64,
            "source_to_binary_attestation": "NOT_ESTABLISHED",
        },
    )
    return plan, envelope


class OracleFalsifierQualificationTests(unittest.TestCase):
    def test_public_plan_has_exact_finite_suite(self) -> None:
        plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
        module._validate_plan(plan)
        self.assertEqual(len(plan["required_falsifiers"]), 8)
        self.assertEqual(len(plan["critical_mutations"]), 10)
        self.assertEqual(
            plan["authority_ceiling"][0],
            "ORACLE_PATH_QUALIFICATION_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION_ONLY",
        )

    def test_baseline_is_admitted_but_does_not_create_expected_contract(self) -> None:
        plan, envelope = _synthetic_plan_and_envelope()
        result = module.evaluate_envelope(plan, envelope)
        self.assertEqual(result["disposition"], "ADMITTED")
        self.assertEqual(result["reason"], module.ADMITTED)
        self.assertIn("NO_EXPECTED_KNOWLEDGE_CONTRACT", plan["authority_ceiling"])

    def test_all_falsifiers_are_loaded_exercised_and_causally_rejected(self) -> None:
        plan, envelope = _synthetic_plan_and_envelope()
        result = module.run_falsifier_suite(plan, envelope)
        self.assertEqual(result["suite_result"], "QUALIFIED")
        self.assertEqual(len(result["receipts"]), 18)
        self.assertEqual(
            result["required_suite_ids"], result["qualified_suite_ids"]
        )
        self.assertEqual(result["unqualified_suite_ids"], [])
        for receipt in result["receipts"]:
            with self.subTest(receipt=receipt["id"]):
                self.assertTrue(receipt["mutant_loaded"])
                self.assertTrue(receipt["target_present"])
                self.assertTrue(receipt["property_exercised"])
                self.assertTrue(receipt["causal_rejection"])
                self.assertTrue(receipt["qualified_kill"])

    def test_unknown_cannot_be_upgraded_when_required_evidence_is_missing(self) -> None:
        plan, envelope = _synthetic_plan_and_envelope()
        specification = next(
            item
            for item in plan["required_falsifiers"]
            if item["id"] == "FALSIFIER-UNKNOWN-TO-COMPLETE"
        )
        mutated, receipt = module.apply_mutation(plan, envelope, specification)
        result = module.evaluate_envelope(plan, mutated)
        self.assertTrue(receipt["mutant_loaded"])
        self.assertEqual(result["disposition"], "REJECTED")
        self.assertEqual(result["reason"], "INCONSISTENT_COMPLETION_CLAIM")

    def test_candidate_reported_denominator_cannot_replace_sealed_count(self) -> None:
        plan, envelope = _synthetic_plan_and_envelope()
        specification = next(
            item
            for item in plan["required_falsifiers"]
            if item["id"] == "FALSIFIER-DENOMINATOR-SHRINKAGE"
        )
        mutated, _ = module.apply_mutation(plan, envelope, specification)
        self.assertEqual(mutated["reported_expected_count"], 3)
        result = module.evaluate_envelope(plan, mutated)
        self.assertEqual(result["reason"], "DENOMINATOR_SHRINKAGE")

    def test_paths_with_tab_and_newline_remain_binary_safe(self) -> None:
        record = module.TerminalRecord(
            git_mode="100644",
            git_object_type="BLOB",
            git_oid_sha1="1" * 40,
            git_path_hex=b"a\tb\nc".hex(),
        )
        parsed = module.parse_ls_tree(record.raw_record())
        self.assertEqual(parsed, (record,))

    def test_duplicate_path_is_not_counted_as_a_second_obligation(self) -> None:
        plan, _ = _synthetic_plan_and_envelope()
        record = _selected_records(plan)[0]
        with self.assertRaises(module.RecordParseError) as raised:
            module.parse_ls_tree(record.raw_record() + record.raw_record())
        self.assertEqual(raised.exception.reason, "DUPLICATE_PATH")


if __name__ == "__main__":
    unittest.main()
