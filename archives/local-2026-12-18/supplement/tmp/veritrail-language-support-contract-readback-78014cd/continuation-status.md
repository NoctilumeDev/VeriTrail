# Language Support contract candidate readback continuation

Current source: `78014cd32cf539c3141ae066f6a7c40c0ac707ab` (PR #209 merge).
Main checkout and contract worktree are clean at this SHA.

- Original PR Public CI 36195619550, attempt 1, 11/11 SUCCESS.
- Exact-main Public CI 36197451442, attempt 1, 11/11 SUCCESS.
- Exact-main Browser Smoke 36197451327, attempt 1, 1/1 SUCCESS.
- Candidate state remains CONTRACT_CANDIDATE. No freeze publication branch or implementation was started.

## Preserved formal observation 1

`observations/readme` must not be deleted, overwritten, or reused.
Plan ID `r1-ls-contract-readme`; session `github-paired-6b600bac30084f06a5c87737722ac3e3`.
P1 coverage ERROR: HTTP 403 / COLLECTION_BUDGET_EXHAUSTED; GitHub anonymous core limit 60, used 60, remaining 0.
Server reset timestamp: 1790411877 = 2026-09-26 08:37:57 UTC / 16:37:57 Asia/Shanghai.
P2 coverage COMPLETE, HTTP 200, no collector cleanup error.
Handoff and Core report were not created; do not call this a Core FAIL.
The stock probe only persists the sealed Plan when a Bundle is created; this failed observation retains the Plan digest in both Evidence documents, but no standalone Plan file. Do not retrospectively claim one was saved before collection.
Hashes and identity retained in `formal-observation-01-error.json`.

A separate direct-network diagnostic (proxy disabled only for that request) failed DNS resolution with getaddrinfo 11001. This is NON_QUALIFYING and not a second formal observation. No global proxy settings changed.

## Subsequent availability check

At 2026-09-26 08:48 UTC, a fresh diagnostic returned repository HTTP 403 and `/rate_limit` HTTP 200, both reporting core remaining=0, used=60 and new reset epoch 1790415478 (09:37:58 UTC / 17:37:58 Asia/Shanghai). Response Date and GitHub request IDs are newly observed. Merely passing the first reset timestamp did not establish current availability. `api-preflight-02-diagnostic.json` preserves both responses as DIAGNOSTIC_ONLY_NON_QUALIFYING. No second formal Plan/session/output was started. Do not infer the exact cause of renewed/shared quota consumption from these responses.

The user's review text supplies broad direction and must be tested against repository and live evidence; it is not authoritative execution detail. Current blocker is anonymous API availability. A usable anonymous network route or later available quota is required before the new formal readbacks.

After the user changed network node, availability was checked again at 08:51-08:52 UTC. Repository API returned 403; `/rate_limit` returned 200 with core limit=60, used=60, remaining=0, reset=1790415469 (17:37:49 Asia/Shanghai). An anonymous raw-source request returned 200 and doc198 bytes equaled the prior exact-Git-verified file. `api-preflight-new-node.json` and `new-node-connectivity.json` retain NON_QUALIFYING diagnostics. Network connectivity exists, but the current anonymous API gate remains unavailable. No second formal readback was started. One inline diagnostic command had a quoting SyntaxError before making network requests; its setup identity is recorded in the successful diagnostic's setup note.

At 09:41:36 UTC / 17:41:36 Asia/Shanghai, the next user-authorized preflight again reported core remaining=0, used=60, repository HTTP 403 and a new reset epoch 1790419071. The diagnostics are in `api-preflight-20260926T094136Z.json`; no second formal observation was started. Remote main still equals 78014cd32cf539c3141ae066f6a7c40c0ac707ab and the worktree remains clean. Successive reset timestamps must not be treated as proof that quota will be available. The exact cause of quota consumption is not established.

## Completed independent checks

`public-bytes-check.json` and `public-bytes/` retain five anonymous exact-SHA raw-source reads. All bytes matched Git blobs. This is a source-byte check, not product Evidence or a substitute for paired readbacks.
`installed-environment.json` records fresh Python 3.13 venv installed Core 0.13.0, GitHub Evidence 0.1.0, Playwright 1.62.0; imports are from site-packages. Wheel hashes match frozen public assets.

## Resume

The later subscription change established anonymous repository API HTTP 200 with remaining=30 at 10:32 UTC. Fresh README #2, doc198 and milestones observations then all completed P1/P2 COMPLETE and Core PASS. `verify_readbacks.py` completed successfully before the worktree branch changed; canonical candidate manifest sha256_json=285d72da03869e77e850a752912629acaa3455d56f200231946ed1c1970260f1, sha256_bytes=19ecf8e0fcf607f16d42703ca23f96f7698c9c3f0c5e4c0a9b41fed0e13cf25c. First ERROR artifacts remain unchanged. Do not rerun completed observation outputs.

Independent five-document freeze publication is now PR #210, branch docs/r1-language-support-qualification-freeze, head 0bf1393f85a98a1c366efc417b437b78ab490ba2, base 78014cd32cf539c3141ae066f6a7c40c0ac707ab, tree 146f05f1390a1752719a11f10bd20d8542842226. Original Public CI run 36236527178 attempt 1 is pending. Final local Schema/Markdown 40/40 x4, 454 relative links / 74 headings and exact five-doc scope passed; contract sections 1-12 and architecture bytes unchanged. No implementation authorization is granted.

Publication readback assets and fresh installed environment are prepared in the sibling veritrail-language-support-freeze-readback-0bf1393 directory. Its verifier requires a future source.json containing merge/base/head/tree/worktree/pr_ci/main_ci/browser_ci after PR #210's protected merge and exact-main gates. It has not run formal publication observations. The publication runner persists a sealed Plan sidecar before observation without changing product budgets or rules. It retains candidate manifest plus the original candidate ERROR artifacts. This contract worktree is now at the publication head, so the already-completed candidate verifier's HEAD guard will intentionally reject rerunning it there.

After checking anonymous API availability, use new independent formal identities and fresh outputs:

1. README: output `observations/readme-02`, Plan `r1-ls-contract-readme-02`.
2. Document 198: output `observations/doc198`, Plan `r1-ls-contract-doc198`.
3. Milestones: output `observations/milestones`, Plan `r1-ls-contract-milestones`.

`run_readback.py` and `verify_readbacks.py` are ready. Run with PYTHONPATH and token variables cleared; temporary per-process HTTP(S)_PROXY can use http://127.0.0.1:7897. Do not alter product budgets or acceptance requirements.

Verifier is configured for these three future observations, includes original ERROR in the manifest, re-imports handoff and recomputes Core result, verifies exact source bytes and recorded CI source identities. It has not run to completion because those observations do not yet exist.

Only after candidate readback closure may independent docs-only freeze publication begin. That publication must have its own PR original gates, protected merge, exact-main double gates, and fresh installed-product readbacks. No classifier, carrier, Parse, Fact, persistence route, Coverage, Schema, or runtime authority is added here.
