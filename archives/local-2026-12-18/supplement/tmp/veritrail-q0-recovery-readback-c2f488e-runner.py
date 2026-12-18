from __future__ import annotations

import importlib.util
from pathlib import Path


BASE_RUNNER = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-p4-contract-readback-runner.py"
)
spec = importlib.util.spec_from_file_location("veritrail_generic_readback", BASE_RUNNER)
if spec is None or spec.loader is None:
    raise RuntimeError("unable to load the bounded product readback runner")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

runner.TARGET_SHA = "c2f488e8274b43dea6ad39402a94c3f6a1ee7753"
runner.OUTPUT_ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-q0-recovery-readback-c2f488e-output"
)
runner.TARGETS = (
    {
        "name": "readme-desktop",
        "path": "README.md",
        "viewport": "DESKTOP_1365X768",
        "marker": "Q0_FREEZE_CLOSURE_HELD",
    },
    {
        "name": "recovery-deadline-narrow",
        "path": "docs/118-release-download-recovery-deadline-correction.md",
        "viewport": "NARROW_390X844",
        "marker": "attempt limit",
    },
    {
        "name": "milestones-narrow",
        "path": "docs/milestones.md",
        "viewport": "NARROW_390X844",
        "marker": "Q0_FREEZE_CLOSURE_HELD",
    },
)

raise SystemExit(runner.main())
