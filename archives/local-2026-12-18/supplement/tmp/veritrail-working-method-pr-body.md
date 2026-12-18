The evidence-feedback working method existed in conversation history and operator practice, but the repository did not require future agents to load it. After a model switch or context compaction, that allowed the project to be misread as a document-number pipeline.

This change adds an always-read entry in `AGENTS.md` and a non-numbered `docs/working-method.md` that separates the outer control loop (whether a seam is still legal) from the inner qualification pipeline (why completed work counts). It explicitly states that the method is not a source of current project facts: SHA, state, authority, and the next legal seam must be reconstructed from exact main and retained evidence.

Scope is documentation-only. It does not change R1 state, milestones, runtime, Schema, tests, or implementation authority.

Validation:

- `git diff --cached --check`
- strict UTF-8 / LF checks for both changed files
- direct relative-link existence checks
- `python -m unittest tests.test_core_version_contract` (`5/5 PASS`)
