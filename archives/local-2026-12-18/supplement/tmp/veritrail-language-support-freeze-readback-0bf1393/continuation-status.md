# Publication merge qualification

PR #210 merged after independently checking exact head and original 11/11 CI.

- Base: 78014cd32cf539c3141ae066f6a7c40c0ac707ab.
- Head: 0bf1393f85a98a1c366efc417b437b78ab490ba2.
- Merge/current remote main: cf1b37ab3dfa3bd0569223bb7d59ee94ecf8fc20.
- Head and merge tree: 146f05f1390a1752719a11f10bd20d8542842226.
- Original PR Public CI: 36236527178, attempt 1, 11/11 SUCCESS.
- Exact-main Browser Smoke: 36237794121, attempt 1, 1/1 SUCCESS.
- Exact-main Public CI: 36237794130, attempt 1, IN PROGRESS at last check. It is not yet a qualified gate.

The contract worktree is clean at the merge SHA; the primary main checkout has not yet been fast-forwarded for the final closure.
No repository edit was made after the original PR head passed. No CI rerun or implementation began. Contract FROZEN target is not effective yet; implementation NOT_STARTED and persistence OPEN remain.

## Next required gate

Wait for original Public CI 36237794130. Preserve any non-success result rather than rerunning it. Only after exact-main dual gates pass may fresh publication product readbacks start.

Use this fresh venv, frozen wheels and run_readback.py with token variables/PYTHONPATH cleared and temporary HTTP(S)_PROXY=http://127.0.0.1:7897. Re-check current anonymous API availability before creating formal observations.

Four targets are configured in verify_readbacks.py:

1. README, observations/readme, r1-ls-freeze-readme, frozen state marker.
2. doc198, observations/doc198, r1-ls-freeze-doc198, `R1 Language Support Qualification 最小合同 0.1`.
3. doc199, observations/doc199, r1-ls-freeze-doc199, `R1 Language Support Qualification 合同冻结发布`.
4. milestones, observations/milestones, r1-ls-freeze-milestones, frozen state marker.

The user named doc198; doc199 section 6 also requires its own publication page. The union is four observations, without altering product requirements. Each requires its own Plan/session/output. The runner retains a sealed Plan sidecar before collection.

source.json pins merge/parents/tree and the three CI runs. Original PR and Browser successful job evidence is retained; the final Public CI JSON must still be captured as ci-36237794130.json after original success.

Five exact-SHA anonymous raw-source files have already been fetched and matched Git blobs. This is an independent byte check and never substitutes for the product path. verify_readbacks.py will independently recompute installed Core fields, source identity, Plan/session uniqueness, contract sections 1-12 continuity, and original candidate ERROR byte history. It cannot complete before the four formal observations exist.

Final closure requires that canonical verifier manifest plus clean primary-main fast-forward, and must not grant implementation authority. Do not start classifier, Schema, Parse, Fact, Coverage or persistence selection.
