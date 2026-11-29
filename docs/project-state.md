# VeriTrail 当前项目状态公开投影

> 本页是bounded current-state阅读投影，不是事实权威、状态机、roadmap scheduler、qualification record或施工授权。
> 完整append-only工程历史继续保存在[里程碑索引](milestones.md)；冻结合同、原始PR attempt、exact-main gates、Artifact、
> fresh installed-product readback与independent reconciliation继续拥有各自事实。

## 投影身份

```text
projection_contract: R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0
projection_status_rule: IF_DOC478_ALL_TERMINAL_GATES_CLOSED_THEN_FROZEN_CURRENT_ELSE_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
terminal_contract_candidate: DOC478_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
construction_exact_base: cd0d381a2807f305c5b50854deb491a9ee61ee2f
construction_tree: f2f72b0cd7c53d926ce959a81f69cf565bee2bc2
upstream_terminal_readiness_audit: DOC477_QUALIFIED_HISTORY
upstream_private_proof: R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_FROZEN
historical_projection: R1_PROJECT_STATE_PUBLIC_PROJECTION_0_8_FROZEN_HISTORICAL
```

在[terminal closure与public-state contract](478-r1-terminal-closure-and-public-state-contract.md)全部最后门闭合以前，本页只能是
`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`，R1仍是
`R1_0_1_TERMINAL_NOT_CLOSED`。`projection_status_rule`不是自我认证。

全部最后门闭合以后，外部资格证据才使：

```text
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN
R1_0_1_TERMINAL_CLOSED
```

成为事实。

## 当前R1 0.1边界

R1 0.1的private deterministic semantic slice链限定为：

```text
SourceSnapshot
  -> Python 3.10 CodeFacts
  -> typed structural Relations
  -> bounded overlapping ReviewSlices
  -> CoverageLedger
  -> qualified private composition / closure evidence
```

`R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_FROZEN`已经生效。PR #542/doc477又完成original/exact-main双门、fresh
installed-product readback、independent reconciliation与finite closeout，因此doc477是
`R1_TERMINAL_READINESS_CURRENT_STATE_AUDITED / QUALIFIED_HISTORY`。

本文与doc478只闭合R1 terminal denominator和reader-visible public state，不重新证明冻结runtime，也不扩张R1 0.1范围。

## R1 0.1没有声称什么

R1 terminal closure不等于：

- 完整public Review产品已经存在；
- AttentionProposal、Attention Map或HumanDisposition已经实现；
- AI已理解整个多语言仓库；
- 自动修复、部署、回滚或其他行动能力已经授权；
- R2–R6、外部开源系统集成或post-R1 benchmark已经开始；
- 工程现实中没有风险、遗漏或共同模型错误；
- 局部形式证明等于用户问题已经全局解决。

所以即使doc478全部最后门闭合，后继也必须返回fresh CONTROL LOOP，而不是按路线图自动施工。

## 必须继续可见的failure boundary

- PR #538/doc473的milestones Public Render以`PARTIAL / CONTENT_TRUNCATED`正确fail closed；doc473继续是
  `READBACK_NOT_QUALIFIED / NOT_QUALIFIED_HISTORY`；
- PR #539 original Public CI失败、Windows barrier failures、downstream skipped、missing job log、closed/unmerged world与lower
  `UNKNOWN`继续保留；
- doc474 local PASS但closed/unmerged/not-qualified，后继PASS不回填；
- PR #541与PR #542的HTTP 503/PARTIAL、plan-ID、source-shape、PowerShell、wildcard、console与sidebar attachment cap等
  proof-facility/setup identities继续保留；
- R1更早全部FAIL、ERROR、CANCELLED、setup failure与UNKNOWN继续由原owner保存；
- primary audit identity继续固定为SHA-256
  `4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

## 权威边界

| 主体 | 权威 | 明确不拥有 |
| --- | --- | --- |
| Reality | 现实事实 | 被文档、测试或Verdict创造 |
| 用户/人类授权者 | 目标、验收前提与必要Seal决定 | 被Business Layer或Core替代 |
| Provider | 自己实际观察到的事实及来源 | 全局事实或裁决权 |
| R/Q/O/T | 各自冻结合同内的分析、观察和调度职责 | 越界扩张或共享隐性权威 |
| Business Layer | 业务流程组织、能力选择与补证请求 | 证据充分性裁决或PASS宣布 |
| Core | 证据完整性、绑定、充分性及确定性裁决 | 现实事实的超级所有权 |
| `docs/milestones.md` | 完整append-only工程历史、链接与provenance | 必须落入Public Render窗口 |
| 本页 | R1 0.1 terminal candidate world的有界公开阅读投影 | source of truth、scheduler、qualification或施工授权 |

验迹内部可以有很多插件、Provider、分析器和调度器，但最终优化目标始终是用户提出的工程问题，而不是插件自身的存在价值。

## R1结束后的边界

doc478全部最后门闭合以后只能记录：

```text
POST_R1_ENTRY_ELIGIBLE_NOT_STARTED_REQUIRES_FRESH_CONTROL_LOOP
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED_NOT_REQUIRED_FOR_R1_0_1
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

`ELIGIBLE`不授权某一具体后继；post-R1外部错题本、开源系统组合、全项目human+AI复核和R2–R6必须分别重建exact坐标、合同、
authority与资格链。

## 本projection的冻结生效条件

doc478 final docs-only bytes、local qualification、original PR attempt 1、protected exact-head merge、新exact-main Public CI与Browser Smoke、
fresh anonymous installed-product README/本页/doc477/doc478 Render、AGENTS/milestones raw+API+exact-Git byte observations、independent
terminal-denominator/public-state/retained-history reconciliation、finite closeout与post-closeout integrity全部成立后，本页才成为
`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT`。

任何non-success必须保留；本页不得用后来PASS覆盖旧失败，也不得删除`docs/milestones.md`中的append-only历史。
