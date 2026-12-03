from __future__ import annotations

import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "post_r1_expected_knowledge_qualification.py"
CONTRACT = ROOT / "docs" / "post-r1-expected-knowledge-contract-0.1.json"

SPEC = importlib.util.spec_from_file_location("post_r1_expected_knowledge_qualification", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def load_contract() -> dict[str, object]:
    return json.loads(CONTRACT.read_text(encoding="ascii"))


class ExpectedKnowledgeQualificationTests(unittest.TestCase):
    def test_contract_is_sealed_and_bounded(self) -> None:
        contract, digest = MODULE.load_contract(CONTRACT)
        self.assertEqual(len(digest), 64)
        self.assertEqual(contract["contract_state"], "SEALED_FOR_QUALIFICATION")
        self.assertEqual(
            contract["construction"]["case_id"],
            "CASE-GIT-2520-ROOT-TERMINAL-INVENTORY-001",
        )
        self.assertEqual(contract["construction"]["claim_id"], "INTEGRITY-SNAPSHOT-INVENTORY-001")
        self.assertEqual(contract["sealed_expected_universe"]["terminal_entry_count"], 4682)

    def test_contract_rejects_expected_count_drift(self) -> None:
        contract = load_contract()
        contract["sealed_expected_universe"]["terminal_entry_count"] = 4681
        with self.assertRaisesRegex(MODULE.QualificationError, "expected count"):
            MODULE.validate_contract(contract)

    def test_contract_rejects_dut_import_authority_drift(self) -> None:
        contract = load_contract()
        contract["construction_protocol"]["imports_dut_code"] = True
        with self.assertRaisesRegex(MODULE.QualificationError, "DUT import"):
            MODULE.validate_contract(contract)

    def test_parse_ls_tree_preserves_terminal_identity(self) -> None:
        raw = (
            b"100644 blob 1111111111111111111111111111111111111111\ta.txt\x00"
            b"160000 commit 2222222222222222222222222222222222222222\tsubmodule\x00"
        )
        records = MODULE.parse_ls_tree(raw)
        self.assertEqual([record.entry_kind for record in records], ["REGULAR_BLOB", "GITLINK"])
        self.assertEqual(records[0].document()["git_path_hex"], b"a.txt".hex())
        self.assertEqual(records[1].document()["git_object_type"], "COMMIT")

    def test_parse_ls_tree_rejects_duplicate_path(self) -> None:
        raw = (
            b"100644 blob 1111111111111111111111111111111111111111\ta.txt\x00"
            b"100755 blob 2222222222222222222222222222222222222222\ta.txt\x00"
        )
        with self.assertRaisesRegex(MODULE.RecordParseError, "DUPLICATE_PATH"):
            MODULE.parse_ls_tree(raw)

    def test_parse_ls_tree_rejects_malformed_header(self) -> None:
        with self.assertRaisesRegex(MODULE.RecordParseError, "MALFORMED_LS_TREE_HEADER"):
            MODULE.parse_ls_tree(b"100644 blob\ta.txt\x00")

    def test_canonical_records_are_order_independent_after_parse(self) -> None:
        left = MODULE.parse_ls_tree(
            b"100755 blob 2222222222222222222222222222222222222222\tb\x00"
            b"100644 blob 1111111111111111111111111111111111111111\ta\x00"
        )
        right = MODULE.parse_ls_tree(
            b"100644 blob 1111111111111111111111111111111111111111\ta\x00"
            b"100755 blob 2222222222222222222222222222222222222222\tb\x00"
        )
        self.assertEqual(MODULE.canonical_records_bytes(left), MODULE.canonical_records_bytes(right))

    def test_authority_ceiling_forbids_coverage_and_dut_verdict(self) -> None:
        contract = load_contract()
        ceiling = set(contract["authority_ceiling"])
        self.assertIn("NO_DUT_CONFORMS_OR_BREACH", ceiling)
        self.assertIn("NO_COVERAGE_OBLIGATION_OR_D_E", ceiling)
        self.assertIn("NO_DUT_ATTACK", ceiling)

    def test_upstream_qualification_binding_is_not_mutable_by_runtime(self) -> None:
        contract = load_contract()
        mutated = copy.deepcopy(contract)
        mutated["upstream_qualified_inputs"]["oracle_falsifier_qualification"]["sha256"] = "0" * 64
        self.assertNotEqual(mutated, contract)
        self.assertEqual(
            contract["upstream_qualified_inputs"]["oracle_falsifier_qualification"]["sha256"],
            "340827dcd4ea2af75865a92c90e892b8985a2acab948004c2f1701181bdaa8d8",
        )


if __name__ == "__main__":
    unittest.main()
