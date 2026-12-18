# Workbench dependency audit maintenance — 2026-12-18

This maintenance removes the dependency-audit blocker encountered by the repository-organization
[PR #557](https://github.com/NoctilumeDev/VeriTrail/pull/557). It starts from
`227cc93f06d0f02eb00f4651c9168592a1141ff6` and changes only the Workbench dependency declaration,
lockfile, and this record (`L1_COMPONENT`, development dependencies).

## Retained first failure

PR #557 head `540c6a8d66d8faa507a692181f48f3a134757daa` passed Workbench tests, lint, and build,
then failed the dependency audit in
[Public CI run 50288529525, job 155112507577](https://github.com/NoctilumeDev/VeriTrail/actions/runs/50288529525/job/155112507577).
That original result remains a failure; this independent maintenance does not rerun or replace it.

| Advisory | Locked dependency | Repair |
| --- | --- | --- |
| [GHSA-p4f5-76q4-ffq7](https://github.com/advisories/GHSA-p4f5-76q4-ffq7), network-exposed Vite development server | Vite 8.2.4 | Vite 8.2.6; the advisory fixes the 8.2 line at 8.2.5, and 8.2.6 is available from the npm registry |
| [GHSA-rfgr-cjwv-66j6](https://github.com/advisories/GHSA-rfgr-cjwv-66j6), semver range-parsing denial of service | semver 7.8.5 | semver 7.8.6 |

## Bounded lockfile changes

`web/package.json` changes only the Vite declaration from `^8.2.4` to `^8.2.6`.
The transitive semver update remains in the lockfile, without adding a direct dependency or override.

Vite 8.2.6 requires Rolldown `~1.2.18`, so the old Rolldown 1.2.5 cannot remain. The lockfile uses
Rolldown 1.2.18 and its existing 15 platform bindings, plus its exact `@oxc-project/types` 0.156.0
dependency. Selecting 1.2.18 avoids the additional WASM dependency subtree introduced by 1.2.19.
The lockfile still contains 244 package entries, including the root; no package entries were added or
removed. All other dependency entries remain unchanged.

Core, UI sources, tests, workflow, existing overrides, and audit threshold are unchanged. No published
tag or release asset is changed, and this maintenance does not advance a product or research state.

## Local validation

Validated on Windows with Node 24.14.0 and npm 11.9.0. The audit uses the existing CI command's
pinned npm 11.19.1. Installation uses the npm registry and a task-local cache; commands run in `web/`.

| Check | Result |
| --- | --- |
| `npm ci --registry=https://registry.npmjs.org` | PASS; 218 packages installed, 0 vulnerabilities |
| `npm test` (`vitest run --maxWorkers=2`) | PASS; 14 files, 179 tests |
| `npm run lint` (`--max-warnings=0`) | PASS |
| `npm run build` (type-check and Vite production build) | PASS; Vite 8.2.6 |
| `npx --yes npm@11.19.1 audit --audit-level=moderate --registry=https://registry.npmjs.org` | PASS; 0 vulnerabilities |

These are local results for this dependency maintenance. Its own PR and exact-main checks are separate;
the original PR #557 failure and the repository's other retained failures are not reclassified.
