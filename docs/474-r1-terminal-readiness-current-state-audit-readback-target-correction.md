# R1 terminal readiness current-state audit readback-target correction

状态：`AUDIT_CANDIDATE / NOT_QUALIFIED / QUALIFICATION_EFFECT_NONE`

构造坐标：`main@7222f77751d2f650d7b1eb08549974f598056006`，tree
`4c36495fdc6287caf8388ce4753318d1091b6a78`。

> 受审对象：[文档473](473-r1-terminal-readiness-current-state-audit.md)自己的fresh installed-product readback failure。
>
> 影响：`L3_QUALIFICATION_BOUNDARY + L0_DOCUMENTATION`。本文只保留失败identity、证明被击穿的readback target seam并恢复正确的
> observation责任；不修改`docs/project-state.md`、runtime、tests、fixtures、workflow、Schema、Provider、Collector、P2/Core oracle、
> Verdict、doc473或任何frozen semantic bytes。

## 1. CONTROL LOOP重新区分内容与资格

doc473的本地审计结论是：private R1 0.1 proof已经冻结，但terminal contract尚不存在，public state仍旧，post-R1入口未授权；同时
public Review产品不属于R1 0.1 terminal denominator。本轮新事实没有反驳这项semantic conclusion，只证明doc473自己的readback
qualification没有完成。

因此必须继续分开：

```text
doc473 semantic content              != doc473 exact-main qualification
marker occurrence                    != complete product observation
raw byte equality                    != Public Render COMPLETE
readback-target correction qualified != doc473 qualified
```

## 2. PR #538 candidate、merge与远端门

doc473候选以精确identity：

```text
base  = 301bfc293685832c458a740448883d78914ac5a2
head  = 41911bdf4bf27b13ae1c9dae14544c9c19e9aad4
tree  = 4c36495fdc6287caf8388ce4753318d1091b6a78
scope = README.md
        AGENTS.md
        docs/473-r1-terminal-readiness-current-state-audit.md
        docs/milestones.md
```

original Public CI `46234456540` attempt 1为15/15 SUCCESS。protected exact-head merge形成
`main@7222f77751d2f650d7b1eb08549974f598056006`，tree保持不变，parents为`301bfc2…`与`41911bd…`。该exact
main的Public CI `46239179495` attempt 1为15/15 SUCCESS，Browser Smoke `46239179518` attempt 1为1/1 SUCCESS。没有rerun。

original qualification、protected merge qualification与exact-main gates seal SHA-256分别为：

```text
e130421a285bf81008f28e7b91e4914eaafda17b1535debdb9d5191d107e8d18
3c6ce141431541234e264c3f571c9f90ddea8a74c5e07da813e9db2eb581de11
cccc0c56a5d7fa07cbf1bff5cab0cd2b59160508e92f2d7042f5ed5db672f849
```

这些门只证明candidate与exact-main CI世界；不能替代fresh installed-product observation。

## 3. fresh readback反例

fresh detached worktree只认`7222f77…`。explicit Python 3.13.13环境安装公开Core 0.13.0、GitHub Evidence 0.1.1与
Playwright 1.62.0；anonymous rate diagnostic与API preflight均HTTP 200。README、doc472与doc473的唯一diagnostic均为
`COMPLETE / HTTP 200 / marker=1`。

milestones唯一diagnostic `r1-p538-terminal-audit-d-milestones-1-7222f77`观察到：

```text
top_level_http_status              = 200
literal_marker_occurrences         = 1
rendered_text_limit_utf8_bytes     = 524288
observed_rendered_text_utf8_bytes  = 817167
overage_utf8_bytes                 = 292879
coverage                           = PARTIAL
coverage_reason                    = CONTENT_TRUNCATED
response_body_main_document_bytes  = 452456
response_body_active_streams       = 0
response_body_failure              = NONE
formal milestones readback         = NOT_RUN
raw observations                   = NOT_RUN
```

三个样本稳定，Collector正确保留marker和truncation，并按frozen P2合同fail closed。底层边界是已知固定的524288-byte
rendered-text window，不是网络、Subject、runtime或Collector regression。

failure boundary、61-artifact failed finite closeout与post-closeout integrity SHA-256为：

```text
c030f3d452b0ae0fd4155ffdab4357dcb1bdecb2b13414233d7348295263c96e
4fdd562e7cca0fcfda702c0d53ae962b56e74221983654d6a18ac6c9a67139e0
79da2de81ee949dfcd17920ab8b48e1bcf7c742a4b045781a0a7cec27093a7bb
```

因此doc473状态只能是：

```text
MERGED / ORIGINAL_GATE_PASS / EXACT_MAIN_DUAL_GATES_PASS /
READBACK_NOT_QUALIFIED / NOT_QUALIFIED_HISTORY
```

## 4. 被击穿的是target seam，不是P2 oracle

仓库已有qualified correction history反复证明，完整append-only milestones超过frozen Render window时，正确责任划分是：

- bounded读者表面使用P2 Public Render diagnostic + unique formal；
- 完整AGENTS与milestones使用anonymous exact-commit raw.githubusercontent、GitHub Contents API与exact Git三向逐字节对账；
- raw bytes只证明完整字节identity，不冒充Render `COMPLETE`。

doc473 §8却把milestones重新列为Public Render readback target。直接归层为：

```text
P2 Collector conformance                         = ESTABLISHED
README/doc472/doc473 diagnostics COMPLETE        = ESTABLISHED / RETAINED
milestones Public Render                         = PARTIAL / CONTENT_TRUNCATED
proof-facility readback-target selection failure = ESTABLISHED
subject/runtime/Collector regression             = NOT_ESTABLISHED
doc473 semantic conclusion contradiction         = NOT_ESTABLISHED
doc473 exact-main readback qualification          = FAILED
```

## 5. 必须保留的non-success

以下identity永久保留：

1. doc473 pre-formal proof-target/projection-shape errors、process-detection setup error、duplicate attempt 2 cancellation与所有更早
   FAIL/ERROR/CANCELLED/setup failure/UNKNOWN；
2. readback facility中的Windows wildcard、wrapper path escape、nested quote、inspection schema path等setup errors；
3. earlier错误转录“8 MiB response-body limit”与后继exact correction：真实冻结边界是524288-byte rendered-text limit；
4. milestones唯一`PARTIAL / CONTENT_TRUNCATED` diagnostic及其formal/raw `NOT_RUN`；
5. worktree/sidebar attachment registration因累计identity超过100而失败，checkout本身不受影响。

后继PASS不能删除、重命名、解释或回填这些identity。

## 6. 禁止的伪恢复

```text
rerun milestones diagnostic or run its formal after PARTIAL
repeat README/doc472/doc473 diagnostics in the failed world
raise, bypass or rename the frozen 524288-byte limit
use marker=1 to claim Render COMPLETE
splice raw bytes into the failed Render identity
silently rewrite doc473 as qualified history
delete any failure/setup/UNKNOWN identity
modify project-state, runtime, tests, fixtures, workflow, Schema, Provider, Collector, Core or oracle
start terminal publication, public Review, post-R1 benchmark, external integration, R2-R6 or full-project review from this candidate
```

## 7. 本candidate精确scope与corrected observation责任

tracked scope只能是：

```text
README.md
AGENTS.md
docs/474-r1-terminal-readiness-current-state-audit-readback-target-correction.md
docs/milestones.md
```

doc473、`docs/project-state.md`、runtime、tests、fixtures、workflow、Schema、Provider、Collector、P2/Core oracle、Verdict与全部frozen
semantic bytes必须保持`7222f77…` base bytes。

本candidate自己的fresh observations机械分为：

| target | required fresh observation |
| --- | --- |
| `README.md` | anonymous P2 Public Render diagnostic + unique formal readback |
| `docs/473-r1-terminal-readiness-current-state-audit.md` | anonymous P2 Public Render diagnostic + unique formal readback |
| 本文 | anonymous P2 Public Render diagnostic + unique formal readback |
| `AGENTS.md` | anonymous exact-commit raw.githubusercontent + GitHub Contents API + exact Git全字节对账 |
| `docs/milestones.md` | anonymous exact-commit raw/API/Git全字节对账；不重复doc473的Render failure |

## 8. 资格链与状态上限

```text
final docs-only bytes / exact four-file scope / local gates
  -> immutable pre-created PR body seal
  -> original PR Public CI 15/15 attempt 1 without rerun
  -> exact-head protected merge
  -> new exact-main Public CI 15/15 + Browser Smoke 1/1
  -> fresh README / doc473 / doc474 unique formal Render readbacks
  -> fresh AGENTS / milestones exact-commit public+API+Git raw observations
  -> independent reconciliation + finite closeout + post-closeout integrity
  -> READBACK_TARGET_CORRECTION_AUDITED becomes qualified history
  -> return CONTROL LOOP
```

全部门闭合后，本文最多成为readback-target correction qualified history。它不资格化或回填doc473，不发布terminal contract，不修改
public state，也不授权post-R1。publication形成新事实后必须返回CONTROL LOOP，从新的exact main重新判断下一最小合法seam。

```text
R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_FROZEN
R1_TERMINAL_READINESS_CURRENT_STATE_AUDIT_MERGED_READBACK_NOT_QUALIFIED_NOT_QUALIFIED_HISTORY
R1_TERMINAL_READINESS_CURRENT_STATE_AUDIT_READBACK_TARGET_CORRECTION_CANDIDATE_NOT_QUALIFIED
R1_TERMINAL_CONTRACT_NOT_PRESENT
R1_PUBLIC_STATE_NOT_CURRENT
POST_R1_ENTRY_NOT_AUTHORIZED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
R2_R6_NOT_STARTED
```
