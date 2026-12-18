# VeriTrail GitHub Evidence Plugin

This package contains independently bounded, read-only capabilities:

- the base P1 Structured GitHub API Collector; and
- the optional P2 GitHub Public Render Collector; and
- the offline P3 handoff manifest contract, create-new publisher, and exact
  snapshot verifier.

Both derive sealed observation requests from a VeriTrail `AcceptancePlan 0.1`,
retain source-specific facts, and emit separate standard VeriTrail
`Evidence 0.1` artifacts. P1 reads selected GitHub REST projections. P2 observes
fixed public GitHub render surfaces through an explicitly installed, matching
Chromium runtime.

The P3 manifest remains a thin artifact-selection boundary. Its publisher
retains paired side outcomes without copying Plan, session, coverage, facts, or
Verdict-like fields. Its verifier safely imports each selected Evidence file
once, checks the canonical Evidence digest and collector role, and returns those
same Core-owned `ImportedEvidence` snapshots. It does not interpret Plan/spec
binding, session integrity, coverage, assertions, or Verdict.

The package does not modify GitHub, evaluate acceptance assertions, join P1 and
P2 facts, or import VeriTrail private implementation symbols. VeriTrail Core,
not either Collector, owns sufficiency, cross-Evidence integrity, assertions,
and the final Verdict.

See the repository-level contracts before using or changing these capabilities:

- [`docs/83-p1-structured-github-api-collector-contract.md`](../../docs/83-p1-structured-github-api-collector-contract.md)
- [`docs/89-p2-public-render-collector-contract.md`](../../docs/89-p2-public-render-collector-contract.md)
- [`docs/92-p3-core-handoff-contract.md`](../../docs/92-p3-core-handoff-contract.md)

## Stable distribution

Version `0.1.1` is published as an independent, non-Latest GitHub Release.
The release and download records are preserved in
[doc445](../../docs/445-r1-github-evidence-0-1-1-public-release-readback-facts.md);
[doc446 §3](../../docs/446-r1-picomatch-advisory-withdrawal-workbench-audit-readback-qualification-recovery.md#3-public-011-产品坐标已经形成并冻结)
records the subsequent qualification closure. Version `0.1.0` remains available
as immutable release history:

- [GitHub Evidence Plugin 0.1.1](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.1)
- [GitHub Evidence Plugin 0.1.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.0)

The `0.1.1` maintenance source restores
merged-commit provenance for GitHub REST API `2026-03-10`, strengthens Check Run
identity, and aligns P1/P2 implementation provenance with the maintenance distribution
without changing normalization semantics or the immutable `0.1.0` release artifacts.
Commit-scoped Check Run evidence is not workflow-attempt evidence,
and the plugin does not infer an Actions artifact's producer job or attempt from its run
association.

The implementation versions are deliberately provenance only.
`github-rest-facts/0.3` and `github-public-render-facts/0.1` remain the frozen
normalization semantics, and direct regression vectors require the same normalized
facts to retain the same `facts_digest` while the Evidence artifact identity changes
when implementation provenance changes.

- [Core 0.13.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0)

Download and verify the Release checksum manifest before installing the Core
wheel and then the plugin wheel. P4 does not publish this distribution to
PyPI. The base plugin remains browser-free; P2 additionally requires the
explicit `render` capability, Playwright 1.62.0, and its matching operator-
installed Chromium. Core `v0.13.0`, not the plugin Release, remains the
repository's Latest Release.

## Reference vertical slice

Install Core and the plugin from the repository, then collect the immutable
public reference coordinate:

```powershell
python -m pip install --editable ../..
python -m pip install --editable .
veritrail-github-collect `
  --plan examples/acceptance-plan.json `
  --observation-spec-id github-api `
  --request-id reference-001 `
  --output github-evidence.json
```

The optional credential is read only from `VERITRAIL_GITHUB_TOKEN` at runtime;
there is intentionally no token command-line option. Anonymous P1 collection is
the default.

P1 remains the base installation and does not require a browser dependency.
The P2 public-render capability is installed explicitly with the `render`
extra:

```powershell
python -m pip install ".[render]"
python -m playwright install chromium
```

Importing the package and running the P1 collector or CLI must continue to work
when Playwright is absent. Installing the extra does not install Chromium as a
Collector side effect: the operator or build pipeline must preinstall the exact
bundled browser before collection. P2 loads Playwright only inside its own
capability boundary, never downloads a browser at runtime, and never falls back
to a system browser.

P2 is intentionally imported from its explicit capability modules rather than
the browser-free P1/P3-contract top-level package surface:

```python
from pathlib import Path

from veritrail_github.public_render_collector import PublicRenderCollector
from veritrail_github.public_render_contracts import derive_public_render_request
from veritrail_github.publisher import publish_evidence

request = derive_public_render_request(
    plan,
    "github-public-readme",
    "render-request-001",
)
result = PublicRenderCollector().collect(plan, request)
publish_evidence(Path("github-render-evidence.json"), result.artifact)
```

The thin paired coordinator can give one P1 and one P2 collection a shared,
plugin-created session identity and fixed P1-then-P2 order. It still publishes
two Evidence files and never turns correlation into an atomic-snapshot claim.

The P3 reference lab then publishes one thin handoff manifest, imports each
selected Evidence file exactly once, and gives those same snapshots to the Core
Bundle API. The plugin never computes a Verdict. The committed positive and
single-wrong-expectation Plans are executable compatibility vectors:

- [`tests/fixtures/p3-acceptance-plan-pass.json`](tests/fixtures/p3-acceptance-plan-pass.json)
- [`tests/fixtures/p3-acceptance-plan-wrong-expectation.json`](tests/fixtures/p3-acceptance-plan-wrong-expectation.json)

The synthetic lab proves `PASS`, `FAIL`, `INCONCLUSIVE`, and `PENDING` by
changing one declared variable at a time while retaining immutable Plan,
Evidence, handoff, and Bundle artifacts for each case.
