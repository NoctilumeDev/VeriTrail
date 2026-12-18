## Problem

The doc229 contract candidate is fully qualified at `main@be1db09637b8b499269b6281c5ab744ddf27db02`, but its frozen target cannot take effect until an independent publication completes its own qualification chain.

## Change

- add doc230 recording PR #256 candidate qualification, four fresh installed-product readbacks, retained setup observations, and independent reconciliation
- conditionally publish `CONTRACT_FROZEN` / `IMPLEMENTATION_NOT_STARTED`
- keep dependency writes, dispatch, workflow bootstrap, phase two, release, consumer migration, and Parse unauthorized
- preserve doc229 sections 1-13 byte-for-byte

## Validation

- Python 3.10/3.13 normal/`-O` `tests.test_markdown`: 4/4 each
- exact five-file scope; 584 relative links; 125 headings
- UTF-8/LF/fences/markers/sensitive paths/diff check pass
- doc229 sections 1-13 and architecture DOT/SVG unchanged
