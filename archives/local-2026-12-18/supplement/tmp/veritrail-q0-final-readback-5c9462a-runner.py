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

runner.TARGET_SHA = "5c9462a0fc09f90a2a5fbacc6eeecc7dd487e328"
runner.OUTPUT_ROOT = Path(
    r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-q0-final-readback-5c9462a-output"
)
runner.TARGETS = (
    {
        "name": "readme-desktop",
        "path": "README.md",
        "viewport": "DESKTOP_1365X768",
        "marker": "Q0_BLUEPRINT_FROZEN",
    },
    {
        "name": "q0-final-closure-narrow",
        "path": "docs/119-q0-verification-scheduling-final-freeze-closure.md",
        "viewport": "NARROW_390X844",
        "marker": "NO_GATE_SKIP_AUTHORITY",
    },
    {
        "name": "milestones-narrow",
        "path": "docs/milestones.md",
        "viewport": "NARROW_390X844",
        "marker": "Q0_BLUEPRINT_FROZEN",
    },
)

raise SystemExit(runner.main())
