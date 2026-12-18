from __future__ import annotations

import json
import sys
from pathlib import Path


WORKTREE = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract"
)
for location in (
    WORKTREE / "plugins" / "review-attention" / "src",
    WORKTREE / "plugins" / "review-attention" / "tests",
):
    sys.path.insert(0, str(location))

from test_language_support import LanguageSupportPrivateClassifierTests  # noqa: E402
from veritrail_review import _language_support as language_support  # noqa: E402
from veritrail_review._execution_cell import (  # noqa: E402
    run_closed_test_execution_cell,
)
from veritrail_review._execution_cell_application import (  # noqa: E402
    build_request_document,
    validate_request_document,
)
from veritrail_review._execution_cell_binding import (  # noqa: E402
    closed_test_binding,
)


def _path(value: str) -> str:
    return bytes.fromhex(value).decode("ascii")


def _world(
    name: str,
    entries: list[tuple[bytes, bytes, str, str]],
    *,
    dispositions: dict[bytes, str] | None = None,
    source_classes: dict[bytes, str] | None = None,
) -> dict[str, object]:
    helper = LanguageSupportPrivateClassifierTests()
    inputs = helper._inputs(
        entries,
        dispositions=dispositions,
        source_classes=source_classes,
    )
    classification = language_support.classify_language_support(inputs)
    subjects = classification.subjects_copy()
    eligible = {
        item["semantic_input"]["inventory_item"]["git_path"]["git_path_hex"]
        for item in subjects
        if item["disposition"] == "ELIGIBLE"
    }
    request = build_request_document(
        inputs=inputs,
        derivation_id=f"parse-gate-audit-{name}",
        request_provenance={
            "requested_repository_id": "fixture/language-support",
            "requested_ref": "oid:sha1:" + "1" * 40,
            "resolver_id": "veritrail-r1-owned-snapshot-exact-oid",
            "resolver_version": "0.1",
            "resolved_at": "2026-09-27T00:00:00Z",
        },
        descriptor=closed_test_binding("stable-a").descriptor,
    )
    validated = validate_request_document(request, launch_key="stable-a")
    request_paths = {
        item["git_path"]["git_path_hex"] for item in request["source_blobs"]
    }
    phase = run_closed_test_execution_cell(
        inputs,
        derivation_id=f"parse-gate-audit-live-{name}",
        binding=closed_test_binding("stable-a"),
    )
    facts = phase.canonical_facts_copy()
    return {
        "name": name,
        "classification": [
            {
                "path": _path(
                    item["semantic_input"]["inventory_item"]["git_path"][
                        "git_path_hex"
                    ]
                ),
                "disposition": item["disposition"],
                "reason_codes": item["reason_codes"],
            }
            for item in subjects
        ],
        "eligible_count": classification.eligible_count,
        "unsupported_count": classification.unsupported_count,
        "request_paths": sorted(_path(path) for path in request_paths),
        "request_paths_outside_classifier_eligible": sorted(
            _path(path) for path in request_paths - eligible
        ),
        "old_validated_supported_paths": sorted(
            _path(path) for path in validated.supported_paths
        ),
        "old_validated_in_scope_paths": sorted(
            _path(path) for path in validated.in_scope_paths
        ),
        "phase_status": phase.phase_status.value,
        "provider_run_status": phase.provider_run_status.value,
        "diagnostic_code": phase.diagnostic_code,
        "fact_paths": sorted(
            _path(fact["source_anchor"]["git_path"]["git_path_hex"])
            for fact in facts
        ),
    }


def main() -> None:
    worlds = [
        _world(
            "eligible-only",
            [(b"pkg/good.py", b"print('ok')\n", "100644", "REGULAR_BLOB")],
        ),
        _world(
            "mixed-encoding",
            [
                (
                    b"pkg/a_bad.py",
                    b"# coding: latin-1\nname = '\xe9'\n",
                    "100644",
                    "REGULAR_BLOB",
                ),
                (b"pkg/z_good.py", b"print('ok')\n", "100644", "REGULAR_BLOB"),
            ],
        ),
        _world(
            "all-unsupported-encoding",
            [
                (
                    b"pkg/bad.py",
                    b"# coding: latin-1\nname = '\xe9'\n",
                    "100644",
                    "REGULAR_BLOB",
                )
            ],
        ),
        _world(
            "unclassified-valid-python",
            [(b"pkg/unclassified.py", b"print('ok')\n", "100644", "REGULAR_BLOB")],
            source_classes={b"pkg/unclassified.py": "UNCLASSIFIED"},
        ),
        _world(
            "out-of-scope-valid-python",
            [(b"pkg/excluded.py", b"print('ok')\n", "100644", "REGULAR_BLOB")],
            dispositions={b"pkg/excluded.py": "OUT_OF_SCOPE"},
        ),
        _world(
            "in-scope-non-python",
            [(b"pkg/data.txt", b"not python\n", "100644", "REGULAR_BLOB")],
        ),
    ]
    print(
        json.dumps(
            {
                "audit": "r1-language-support-eligible-only-projection",
                "exact_main": "476fa8c1740e96be80e068265a9af210f860f420",
                "worlds": worlds,
            },
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )
    )


if __name__ == "__main__":
    main()
