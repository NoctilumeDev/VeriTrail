# VeriTrail 当前项目状态公开投影

> 本页是bounded current-state阅读投影，不是事实权威、状态机、roadmap scheduler、qualification record或施工授权。
> 完整append-only工程历史继续保存在[里程碑索引](milestones.md)；冻结合同、原始PR attempt、exact-main gates、Artifact、
> fresh installed-product readback与independent reconciliation继续拥有各自事实。

## 投影身份

```text
projection_contract: R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1
projection_status_rule: IF_DOC479_ALL_FINAL_GATES_CLOSED_THEN_FROZEN_CURRENT_ELSE_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
post_r1_qualification_contract_candidate: DOC479_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
goal_and_method_route_candidate: DOC480_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
construction_exact_base: acaddb2497c9b9e2007ef3a25f5a11812bb54338
construction_tree: a62fa8327a3b99a41cc4a10c1c9ba41d393f968a
upstream_terminal_contract: DOC478_FROZEN
upstream_r1_state: R1_0_1_TERMINAL_CLOSED
historical_projection: R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_HISTORICAL
```

在[Post-R1 counterexample qualification contract 0.1](479-post-r1-counterexample-qualification-contract.md)全部最后门闭合以前，
本页只能是`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`；doc479仍是
`POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。`projection_status_rule`不是自我认证。

全部最后门闭合以后，外部资格证据才使：

```text
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_FROZEN_CURRENT
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE
```

成为事实。Corpus、Fault Model、harness与counterexample baseline仍未创建、未执行、未冻结。

## R1 0.1终态

PR #543已经把[terminal closure与public-state contract](478-r1-terminal-closure-and-public-state-contract.md)精确合入
`main@acaddb2497c9b9e2007ef3a25f5a11812bb54338`。original Public CI `46314059683`、exact-main Public CI
`46319708566`与Browser Smoke `46319708565`均attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。

fresh README/project-state/doc477/doc478 Render与AGENTS/milestones raw observations各有唯一qualifying PASS。independent
reconciliation、140-artifact finite closeout与post-closeout integrity SHA-256分别为：

```text
512e6ddaccc61a98bbac05eb9e3795a5df0c8b3fb23c08ee04ecefe1b0689a06
a5d53c207f3daab2c72b7c0bbc69988b049da531be8212915ee490cb67e8d3b3
baae494b3c5f7dbb0384d598f867096bc0a1650297d2d2888feb1091913309d9
```

因此以下状态已经生效：

```text
R1_0_1_TERMINAL_CLOSED
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_HISTORICAL
```

R1 0.1冻结的是private deterministic semantic slice链：

```text
SourceSnapshot
  -> Python 3.10 CodeFacts
  -> typed structural Relations
  -> bounded overlapping ReviewSlices
  -> CoverageLedger
  -> qualified private composition / closure evidence
```

它没有声称完整public Review产品、多语言全仓理解、自动修复、外部系统集成、R2–R6或整个工程问题已经全局解决。

## 当前post-R1边界

fresh CONTROL LOOP确认下一最小合法seam是docs-only qualification contract，而不是直接运行攻击。doc479只冻结：

- Definition / Execution / Observation / Qualification / Baseline五层责任；
- CaseDefinition、Execution、FaultRealization、SubjectWorld与Observation的分离identity；
- injection-hit-reachability与CoverageDenominator规则；
- adversarial subject world与冻结R1 composition world分层；
- 正向、qualified-negative、unknown与information-preservation义务；
- Oracle independence、critical mutation、metamorphic、holdout与双向reconciliation资格；
- finite baseline对象职责、退出条件与authority ceiling。

[目标与方法路线0.1](480-veritrail-goal-and-method-route.md)独立保存`Invariant -> Composition -> Adversarial Qualification ->
Capability Assembly`长期地图。它允许未来按北极星选择、安装、裁剪、包装、修改和组合开源Agent及源码审查系统，但不授权当前
开始这些工作；大厂来源不产生truth或Verdict authority。

本candidate不创建或冻结：

```text
QualifiedCaseCorpus
QualifiedFaultModel
CoverageDenominator
CriticalMutationSet
ExpectedKnowledgeContracts
HoldoutQualification
POST_R1_COUNTEREXAMPLE_BASELINE
```

也不实现fault injector、harness、Provider、Analyzer、public Review、外部OSS adapter或Core变化。

## 总验收不变量

1. 合法输入不得因防御机制而被错误拒绝。
2. 非法绑定、越权组合与失真证据不得获得合法结果。
3. 未知、冲突、缺证和未观察，不得因组合、重试、旧证据或局部成功而被提升为已知。

每个反例必须把`execution_qualification / composition_disposition / core_verdict / case_reconciliation`分开，禁止用顶层裸
`PASS`压扁不同authority。知识层的UNKNOWN/CONFLICT不是新的Core Verdict。

## 两种world与身份生命周期

```text
CaseDefinitionIdentity
  -> ExecutionIdentity
  -> FaultRealizationReceipt
  -> execution-time SubjectWorldIdentity
  -> ObservationIdentity
```

ExpectedKnowledgeContract属于sealed case definition，不进入SubjectWorldIdentity。fault planned、triggered、materialized、target reached、
consumer observed与property exercised必须分别记录；未命中的注入不得伪造目标fault world。

Adversarial Subject World可以有界组合复杂故障，但R1 Composition World仍只承认冻结合同的八种产品语义。测试设施不得把复杂case
偷渡成新product world、Core Verdict或public Schema。

## 必须继续可见的failure boundary

- PR #538/doc473的milestones Public Render `PARTIAL / CONTENT_TRUNCATED`、PR #539 original gate失败、closed/unmerged world与lower
  `UNKNOWN`继续保留；
- PR #541、#542、#543的HTTP 503/PARTIAL、plan-ID、source-shape、PowerShell、wildcard、console、sidebar attachment cap及其他
  proof-facility/setup identities继续保留；
- 本轮managed worktree创建成功但侧栏注册因thread attachment identity超过100失败；该setup failure不影响checkout identity，
  也不取得任何资格；
- R1更早全部FAIL、ERROR、CANCELLED、setup failure与UNKNOWN继续由原owner保存；
- primary audit identity继续固定为SHA-256
  `4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

## 权威边界

| 主体 | 权威 | 明确不拥有 |
| --- | --- | --- |
| Reality | 现实事实 | 被文档、case、Oracle、测试或Verdict创造 |
| 用户/人类授权者 | claim、验收前提、ExpectedKnowledgeContract与必要Seal决定 | 被Oracle drafter、Business Layer或Core替代 |
| Provider | 自己实际观察到的事实及来源 | 全局事实或裁决权 |
| R1 composition owner | 冻结八world内的private composition disposition | 新product world、Core Verdict或业务claim充分性 |
| Core | 证据完整性、绑定、充分性及确定性裁决 | Reality事实或Provider观察权 |
| post-R1 harness | 执行sealed case并保存实际观察 | 改写case、缩小denominator或产生产品authority |
| independent reconciliation | qualified expected/actual双向逐项核账 | 修正Oracle或覆盖旧失败 |
| 本页 | 当前有界公开阅读投影 | source of truth、scheduler、qualification或施工授权 |

验迹最终优化目标是用户提出的工程问题。未来CodeQL、Infer、Metis、OpenCodeReview或Agent只能作为可替换、受约束的能力组件；
大厂来源不产生truth authority。

## 当前停止线

本文与doc479全部最后门闭合以前只能记录：

```text
R1_0_1_TERMINAL_CLOSED
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

doc479完整资格链闭合后只能使qualification contract与projection 1.1生效；随后必须返回fresh CONTROL LOOP。不得在同一资格链中
创建corpus、执行攻击、接入外部系统、启动public Review、全项目复核或R2–R6。

## 本projection的冻结生效条件

doc479 final docs-only bytes、local qualification、original PR attempt 1、protected exact-head merge、新exact-main Public CI与Browser Smoke、
fresh anonymous installed-product README/本页/doc292/doc478/doc479/doc480 Render、AGENTS/milestones raw+API+exact-Git byte observations、independent
identity/authority/stop-line/retained-history reconciliation、finite closeout与post-closeout integrity全部成立后，本页才成为
`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_FROZEN_CURRENT`。

任何non-success必须保留；本页不得用后来PASS覆盖旧失败，也不得删除`docs/milestones.md`中的append-only历史。
