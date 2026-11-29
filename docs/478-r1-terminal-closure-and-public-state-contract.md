# R1 terminal closure 与 public-state contract 0.1

日期：2026-11-30

> 当前状态：`R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`R1_0_1_TERMINAL_CLOSED`、
> `R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT`。
>
> 构造基线：`main@cd0d381a2807f305c5b50854deb491a9ee61ee2f`，tree
> `f2f72b0cd7c53d926ce959a81f69cf565bee2bc2`。
>
> 影响：`L0_DOCUMENTATION / TERMINAL_CLOSURE_AND_PUBLIC_STATE_ONLY`。本文不创建public Review产品，不启动post-R1
> benchmark、外部开源系统集成、R2–R6或R1后的human+AI全项目检查。

## 1. CONTROL LOOP进入点

[terminal-readiness current-state audit successor](477-r1-terminal-readiness-current-state-audit-successor.md)已经完成自己的完整资格链。
PR #542 immutable坐标为：

```text
base                 = 3d03e580c842c2f3ffd1ec3b306d8cc517cb29c3
head                 = 7cc894632488b0695bc8eb544f4c38fa798e6db5
candidate tree       = f2f72b0cd7c53d926ce959a81f69cf565bee2bc2
protected merge      = cd0d381a2807f305c5b50854deb491a9ee61ee2f
merge tree           = f2f72b0cd7c53d926ce959a81f69cf565bee2bc2
parents              = 3d03e580c842c2f3ffd1ec3b306d8cc517cb29c3
                       7cc894632488b0695bc8eb544f4c38fa798e6db5
```

original Public CI `46293846797`、new exact-main Public CI `46299769447`与Browser Smoke `46299769375`均为
attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。original qualification、protected merge qualification与candidate-side
exact-main gate seal SHA-256为：

```text
507711a5ae80e66f2434a19982ae53ce94cec1d255d60fc046106ba0e177ff40
8c3e551f8e91f25867e990b25de8a55089ecfe0c10038dc9d24f10c30cdb0f57
f1223e5fee9d6f20c8f01a85abc338ac2493e4bb97ad9d0bc3fd422aed9db448
```

fresh detached installed-product world只认`cd0d381…`。README、doc473、doc475、doc476与doc477各有唯一
`FORMAL_READBACK_PASS`；AGENTS与milestones各有唯一`FORMAL_RAW_BYTE_OBSERVATION_PASS`。independent reconciliation、
152-artifact finite closeout与post-closeout integrity SHA-256分别为：

```text
b02dec7ac0265dcf73fc589c460e90f06762a0dca55df1c1955a3a22f9e1a85b
8d3a78f1a9bf9d09dbbdbee074c22722bee6a22e71a75a17073d6ecf3c1cdcba
5ba71c7d74d0d036a172c5a88537922aa507cb97199aba7cc5d78c98312c733e
```

因此doc477现在是`R1_TERMINAL_READINESS_CURRENT_STATE_AUDITED / QUALIFIED_HISTORY`。它证明：private R1 0.1 proof已经
冻结；R1 0.1 terminal denominator不要求public Review产品或R6发行；真正剩余缺口只有versioned terminal contract、current public
state与该层最后资格门。doc476继续是`READBACK_TARGET_CORRECTION_SUCCESSOR_AUDITED / QUALIFIED_HISTORY`；doc473/doc474不被回填。

## 2. R1 0.1 terminal denominator

R1 0.1只闭合冻结合同声明的private deterministic semantic slice链：

```text
exact SourceSnapshot
  -> Python 3.10 CodeFacts
  -> typed structural Relations
  -> bounded overlapping ReviewSlices
  -> CoverageLedger
  -> qualified private composition / closure evidence
```

terminal closure要求：

1. 该链的合同、Schema、Provider、negative worlds、composition authority与private implementation都已有各自资格；
2. 失败、UNKNOWN、closed/unmerged world与不合格历史继续可见；
3. 本文机械登记terminal denominator，没有未归层R1反例；
4. `docs/project-state.md`发布与本文相同的bounded current projection；
5. 本文自己的final bytes、original PR、protected merge、new exact-main双门、fresh installed-product readback、independent
   reconciliation与finite closeout全部成立。

以下不属于R1 0.1 terminal denominator：

- public Review产品、AttentionProposal、Attention Map与HumanDisposition；
- arbitrary AI reasoning、自动修复或行动层；
- 多语言全仓理解、R2–R6、R6 Release与公共产品包装；
- post-R1外部错题本、开源工具集成或human+AI全项目复核；
- “全局最优”“没有风险”或现实正确性的无界承诺。

所以：

```text
R1 private proof frozen        != complete Review product shipped
R1 terminal closed             != repository globally correct
public state current           != public state owns truth
post-R1 work eligible          != a particular post-R1 seam already authorized
formal agreement               != problem solved in reality
```

## 3. Public-state projection 1.0

本candidate把`docs/project-state.md`升级为`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0`。它是有界公开阅读投影，不是事实权威、
scheduler、qualification record或施工授权。

在本文全部最后门闭合前：

```text
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_0_1_TERMINAL_NOT_CLOSED
POST_R1_ENTRY_NOT_STARTED_REQUIRES_FRESH_CONTROL_LOOP
```

只有全部最后门闭合以后，条件化目标才由外部证据生效：

```text
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT
R1_0_1_TERMINAL_CLOSED
POST_R1_ENTRY_ELIGIBLE_NOT_STARTED_REQUIRES_FRESH_CONTROL_LOOP
```

`ELIGIBLE`只表示R1停止线已经解除；它不允许按文档编号自动启动任何post-R1任务。后继必须从新的exact main重新执行
CONTROL LOOP。

## 4. 必须保留的历史与failure boundary

至少以下identity必须继续存在：

1. PR #538/doc473 fresh milestones唯一`PARTIAL / CONTENT_TRUNCATED`与doc473
   `READBACK_NOT_QUALIFIED / NOT_QUALIFIED_HISTORY`；
2. PR #539 original Public CI failure、Windows barrier failures、downstream skipped、missing job log、closed/unmerged world与lower
   `UNKNOWN`；
3. doc474 local PASS但closed/unmerged/not-qualified world；
4. PR #541与PR #542全部HTTP 503/PARTIAL、plan-ID、source-shape、PowerShell、wildcard、console、sidebar attachment cap及其他
   proof-facility/setup identities；
5. R1更早全部FAIL、ERROR、CANCELLED、setup failure与UNKNOWN；
6. primary `C:\Users\lenovo\Desktop\GitHubProjects\VeriTrail\audit.json`继续保持SHA-256
   `4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

本文不解释这些失败的未知根因，也不把后继PASS写回旧world。

## 5. 权威与停止线

| 主体 | 本合同内的权威 | 明确不拥有 |
| --- | --- | --- |
| Reality | 现实事实 | 被本文或测试创造 |
| 人类授权者 | 目标、验收前提与必要Seal决定 | 被Business Layer或Core替代 |
| Provider | 自己实际观察到的事实及来源 | 全局事实、充分性或PASS裁决 |
| R/Q/O/T | 各自冻结合同内的分析、观察和调度职责 | 越界扩张或共享隐性权威 |
| Business Layer | 业务流程组织、能力选择与补证请求 | 证据充分性裁决 |
| Core | 证据完整性、绑定、充分性与确定性裁决 | 现实事实的超级所有权 |
| 本合同 | R1 terminal denominator与public projection生效条件 | 自动授予post-R1施工权 |
| `docs/project-state.md` | bounded reader projection | source of truth或scheduler |

R1完成以后仍必须停止：不得在同一资格链中顺带创建public Review产品、运行post-R1 benchmark、接入外部开源系统、启动
R2–R6或开展全项目复核。

## 6. Exact scope与资格链

tracked scope只能是：

```text
README.md
AGENTS.md
docs/478-r1-terminal-closure-and-public-state-contract.md
docs/project-state.md
docs/milestones.md
```

runtime、tests、fixtures、workflow、Schema、Provider、Collector、Core、oracle与全部frozen semantic bytes必须保持base不变。

```text
final docs-only bytes + exact five-file local gates
  -> immutable pre-created PR body seal
  -> original PR Public CI 15/15 attempt 1 without rerun
  -> exact-head protected merge
  -> new exact-main Public CI 15/15 + Browser Smoke 1/1
  -> fresh README / project-state / doc477 / doc478 unique formal Render readbacks
  -> fresh AGENTS / milestones exact-commit public+API+Git raw observations
  -> independent terminal-denominator / projection / retained-history reconciliation
  -> finite closeout + post-closeout integrity
  -> conditional terminal and projection targets become effective
  -> R1 stops
```

任何non-success必须保留并停止。相同内容、摘要或semantic result不继承另一个exact coordinate、attempt或continuation的资格。

## 7. Candidate semantic projection

本candidate的local semantic audit必须在Python 3.10/3.13 × normal/`-O`得到逐字节相同projection：

```text
private_r1_0_1_proof_frozen = true
doc477_qualified_history = true
terminal_denominator_bounded = true
terminal_contract_candidate_present = true
public_projection_version = 1.0
public_projection_candidate_content_current = true
public_review_required_for_r1_0_1 = false
post_r1_started = false
external_integration_started = false
r2_r6_started = false
target_r1_terminal_closed_is_conditional = true
```

tests只是witness，不拥有上述状态升级。只有本合同的外部完整资格链能使条件化target生效。

## 8. 状态上限

本文全部最后门闭合前最多是：

```text
R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_FROZEN
R1_TERMINAL_READINESS_CURRENT_STATE_AUDITED_QUALIFIED_HISTORY
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_0_1_TERMINAL_NOT_CLOSED
POST_R1_ENTRY_NOT_STARTED_REQUIRES_FRESH_CONTROL_LOOP
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED_NOT_REQUIRED_FOR_R1_0_1
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

最后门全部闭合后，本文开头三个条件化target成为事实，R1停止。不得把R1 terminal closure改写成“整个工程问题已经全局解决”。

`proof_is_not_problem_solving = true`、`local_not_global = true`、`counterexample_checks_premises = true`。
