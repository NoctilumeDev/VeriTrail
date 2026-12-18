The private Relation derivation implementation is merged and its freeze candidate has completed exact-main CI, Browser Smoke, and three formal anonymous installed-product readbacks, but `R1_RELATION_DERIVATION_FROZEN` still lacks an independent state publication.

This docs-only change adds document 172, updates the current-state and navigation surfaces, and preserves the first README readback as `PublicRenderNetworkError / ERROR` with root cause `UNKNOWN`. A separate diagnostic session is explicitly excluded from gate evidence; the later formal sessions use independent collection identities and do not rewrite that failure.

Validation:
- Relation + boundary focused suites: 24/24 on Python 3.10/3.13, normal and `-O`
- Full Review Attention: 178/178 on Python 3.13 normal
- Root Schema: 27/27 on Python 3.10 and 3.13
- Docs scope, relative links, headings/fences, status markers, sensitive/local paths, and `git diff --check`: PASS

The frozen status remains conditional on this PR's original required checks, protected merge, new exact-main Public CI and Browser Smoke, and fresh anonymous readback of README, document 172, and milestones.
