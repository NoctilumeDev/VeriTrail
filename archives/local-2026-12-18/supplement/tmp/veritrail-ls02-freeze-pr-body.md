The `r1-python-language-support/0.2` candidate is source-qualified on `main@936e6037deef899da9403988bb86f5fc8f6ddc10`. This docs-only publication records that history and conditionally publishes the 0.2 frozen target; it becomes effective only after this PR's original checks, protected merge, exact-main Public CI and Browser Smoke, fresh installed-product readback, and independent reconciliation.

The publication preserves the 0.1 historical identity and keeps implementation `NOT_STARTED / NOT_AUTHORIZED`, persistence open, and Parse, Fact, shared carrier, ReviewSliceSet/Coverage, Schema, Evidence, publisher, and Bundle outside the authorized scope.

Validation:
- CPython 3.10.6 normal and `-O`: 40/40 each
- CPython 3.13.13 normal and `-O`: 40/40 each
- docs/link/boundary checks on Python 3.10 and 3.13
- doc202 sections 1-13 unchanged
- doc198 and architecture assets unchanged
- `git diff --cached --check`
