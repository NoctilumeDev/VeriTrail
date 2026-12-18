from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


BASE_RUNNER = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\run_r1_evidence_schema_correction_candidate_readback.py"
)


def main() -> int:
    spec = importlib.util.spec_from_file_location("r1_evidence_schema_readback", BASE_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load readback runner: {BASE_RUNNER}")
    runner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)

    runner.TARGET_SHA = "3a1374c2e7c5861ab9746052dceb8f50a1544d3e"
    runner.MARKER = "R1_DERIVATION_EVIDENCE_SCHEMA_CORRECTION_FROZEN"
    runner.ACCEPTANCE_KIND = "R1_DERIVATION_EVIDENCE_SCHEMA_CORRECTION_FINAL_FREEZE_READBACK"
    runner.CASES = (
        {
            "name": "readme",
            "template": "readme/acceptance-bundle/sealed-acceptance-plan.json",
            "repository_path": "README.md",
            "viewport": "DESKTOP_1365X768",
        },
        {
            "name": "publication143",
            "template": "contract140/acceptance-bundle/sealed-acceptance-plan.json",
            "repository_path": "docs/143-r1-derivation-evidence-schema-correction-freeze-publication.md",
            "viewport": "NARROW_390X844",
        },
        {
            "name": "milestones",
            "template": "milestones/acceptance-bundle/sealed-acceptance-plan.json",
            "repository_path": "docs/milestones.md",
            "viewport": "NARROW_390X844",
        },
    )
    return runner.main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(main())
