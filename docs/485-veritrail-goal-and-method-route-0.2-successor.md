# VeriTrail目标、产品分层与方法路线 0.2 successor

日期：2026-12-03

> 当前状态：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_6_FROZEN_CURRENT`。
>
> 构造基线：`main@3dffc6c0d67ecfaf3346793f0d5c82331b9b22b9`，tree
> `356127bc7a86c6a7846576969d1c51d4dad67611`。
>
> 当前重新资格化基线：`main@377273d8e5980a16cb147af7daccaec750983445`，tree
> `973e4553c5280db19f517f49c09d2c4e81c52859`。原构造坐标与#549失败attempt继续保留，不被新基线回填。
>
> 影响：`L0_DOCUMENTATION / LONG_TERM_DIRECTION_AND_LAYERING_ONLY`。本文是
> [目标与方法路线0.1](480-veritrail-goal-and-method-route.md)的versioned successor candidate；它不改写0.1的冻结历史，不创建新的
> Claim、实验合同、Acceptance Criteria、Task IR Schema、Provider、Action Layer或施工授权，不改变当前post-R1范围与停止条件，
> 也不启动Capability Assembly。

## 1. 为什么需要0.2 successor

0.1已经正确固定：用户问题是北极星，M证明局部不变量，R1检查组合边界，post-R1攻击基础设施，外部能力只能在后继阶段作为受控
零件进入组合。该路线继续成立。

新的设计认识补出了一个此前容易混淆的产品分层：

```text
用户价值
  != 完整产品模型
  != VeriTrail内核职责
  != 外部执行能力
```

若不分层，后继施工可能把“把VeriTrail内核做强”误写成“完整产品已经完成”，也可能让一个长期解释模型反过来产生未经授权的
模块、Schema或scheduler。0.2只修正这张长期地图，不改变已经成立的施工顺序。

本文同时保留两个不能互相替代的问题：

1. 结果是否诚实、可追溯，并在证据与权限边界内取得资格；
2. 用户封存的工程问题是否真的得到解决，以及完整方案是否值得采用。

技术资格不能冒充任务完成，任务完成也不能冒充系统净效用。

### 1.1 重新资格化地基

PR #549旧head `90adab408fae518c073b4aa44c15a44491bb417f`的original Public CI
`46931123375` / attempt 1以13 SUCCESS、1 FAILURE、1 SKIPPED结束；唯一根失败是未由本candidate修改的Workbench
dependency audit。该失败保持原identity，不被后继PASS解释成goal-route正文曾经通过。

独立维护PR #550只修复Workbench dev dependency graph，并以original/exact-main Public CI 15/15、Browser Smoke 1/1、
fresh anonymous readback、independent reconciliation与19-artifact finite closeout闭合在上述新基线。因此该维护最多是
`WORKBENCH_DEPENDENCY_AUDIT_DEC2026_RECOVERY_QUALIFIED_HISTORY`；它不授予本文资格。本文仍须从新基线重新走完自己的final
bytes、original PR、protected merge、exact-main、readback、reconciliation与closeout。

## 2. 第一层：用户价值北极星

最高层目标是：

> **使真实工程问题得到可靠、可行动的处理。**

最终评价标准不是生成了多少代码、调用了多少Agent、接入了多少Analyzer、合并了多少PR或通过了多少检查，而是：

- 用户原本提出的工程问题被处理到了什么程度；
- 交付结果能够支持哪些行动；
- 仍有哪些UNKNOWN、冲突、缺证、未观察或未授权边界；
- 为结果付出了多少计算、延迟、人工、维护与风险成本。

“可靠处理”不强迫每次任务都输出代码或肯定结论。下列结果都可能是合格工程成果：

```text
verified code change
bounded diagnosis
qualified evidence package
no-change-needed conclusion
explicit UNKNOWN or INCONCLUSIVE
refusal of unauthorized action
request for human decision or new evidence
```

但合格交付不自动等于任务完成。例如，一份正确揭示缺少生产日志的`UNKNOWN`可以是合格Outcome，同时
`Task Completion = NOT_COMPLETED`。

## 3. 第二层：完整产品模型

完整产品可以用以下长期模型解释：

# Intent-to-Qualified-Outcome Compiler

它将经人类或有界委托确认的工程意图，通过明确、可检查并可类型约束的任务语义、受限能力组合、独立动作授权、真实世界执行与
证据核验，转化为有边界的工程成果。

```text
Natural-language engineering intent
  -> candidate interpretations and explicit ambiguity
  -> Task Semantic Seal
  -> inspectable task semantics
  -> capability selection and qualified linking
  -> Action Authorization
  -> execution in an exact world
  -> observations and evidence
  -> VeriTrail qualification and adjudication
  -> Qualified Outcome
  -> separate Task Completion and System Utility accounting
```

这是一张产品解释模型，不是当前实现清单。“可类型约束的任务语义”不等于本文已经创建统一`TaskIR` Schema；Capability Planner、
Linker、Runtime与Utility evaluator也不因出现在图中获得实现授权。

完整产品不得以“编译成功”为目标偷换用户问题。若用户提出A，系统把它解释成A'，随后完整、正确地执行A'，技术链仍可能全部绿色，
但原任务没有完成。因此：

```text
Qualification Correctness
  != Specification Correctness
  != Task Completion
  != System Utility
```

执行中新事实若击穿已Seal的目标前提，系统必须保留矛盾并返回相应authority；不得静默把A改成A'，也不得为了维护旧Seal而隐藏
现实反例。

## 4. 第三层：VeriTrail内核

VeriTrail是这套完整产品中的语义、身份、证据、资格、权限边界与裁决内核。它负责：

```text
semantic continuity
artifact / world / attempt identity
provenance
evidence binding and integrity
coverage and sufficiency
qualification
authority boundaries
determinacy and bounded Verdict
UNKNOWN / CONFLICT / missing-evidence preservation
```

VeriTrail不替人决定业务意图，也不独占：

```text
natural-language understanding
business planning
Agent runtime
external analysis capability
Action Layer
deployment and operations
human acceptance
```

当前仓库已经包含Entry、Evidence、Core、Workbench以及不同研究模块；“内核”是产品职责边界，不是把整个仓库缩成单一Core包，
也不是声称所有上述职责已经实现或取得资格。

## 5. 第四层：外部能力生态

Codex、CodeQL、Infer、Browser、compiler、tests、CI与其他Agent、Analyzer、Provider或运行时提供候选能力。它们可以观察、分析、
生成、执行或提出Proposal，但：

```text
component capability
  != permission
component qualification
  != composition qualification
composition qualification
  != task completion
task completion
  != positive system utility
```

外部能力必须能换、能关、能隔离，并保留来源、覆盖、失败与未知。大厂来源、多Agent一致或高confidence都不产生truth、Oracle、
Verdict或Action authority。

## 6. 三个独立控制节点

完整产品至少区分三种不同的控制节点，而不是把它们压成一个“人确认过”：

| 控制节点 | 决定什么 | 生命周期 | 不代表什么 |
| --- | --- | --- | --- |
| Task Semantic Seal | 任务目标、对象、约束、适用性、完成出口与必要人工判断 | 版本化；目标或完成条件实质变化时重新Seal | 任意动作已获准、现实事实已成立 |
| Action Authorization | 可执行动作、对象、工具、环境、预算、风险、有效期与停止条件 | 可过期、撤销、缩小或重新授予 | 任务语义正确、任务已完成 |
| Global Baseline / Stage Seal | 当前项目基线是否被人类接受、能否进入下一产品阶段 | 阶段性决策 | 某项任务Verdict或外部组件已取得资格 |

三者不隐式继承：

```text
semantic Seal
  != production write permission
repair authorization
  != deployment authorization
post-R1 completion
  != Capability Assembly authorization
qualified baseline
  != human stage acceptance
```

有界委托必须来自事先的人类或组织授权，并明确scope、预算、风险、有效期、撤销条件和重新Seal条件；Agent不能自行授予自己新的
authority。Human Seal确认的是目标与允许的取舍，不创造Reality事实，也不能把证据不足改写成充分。

## 7. 四本账必须独立输出

完整产品不得用单一`SUCCESS / FAILURE`压扁四个问题：

| 账本 | 核心问题 | 典型状态示例 |
| --- | --- | --- |
| Qualification | 结果有资格被怎样使用？ | VALID / INSUFFICIENT / UNQUALIFIED |
| Outcome | 系统实际交付了什么？ | FIX_VERIFIED / DIAGNOSIS / UNKNOWN / REFUSAL |
| Task Completion | 用户Seal的完成出口满足了吗？ | COMPLETED / NOT_COMPLETED / BLOCKED |
| System Utility | 付完全部成本后，方案值得采用吗？ | POSITIVE / NEGATIVE / NOT_YET_EVALUATED |

因此可以合法出现：

```text
Qualification = VALID
Outcome = UNKNOWN_WITH_EVIDENCE_GAP
Task Completion = NOT_COMPLETED
System Utility = NOT_YET_EVALUATED
```

也可以出现：

```text
Qualification = VALID
Outcome = FIX_VERIFIED
Task Completion = COMPLETED
System Utility = NEGATIVE
```

结果有资格被相信，不代表任务已经完成；任务完成，也不代表解决方案值得采用。System Utility必须针对预先声明的用户、任务world、
原始工作流、指标与权衡核账，不能在结果出来后选择有利指标。它至少可能包含正确性、可用性、隔离、延迟、资源、验证、人工、维护与
副作用成本。

## 8. Transformation纪律

有语义意义的转换必须说明：

```text
input identity
output or derived identity
derived-from relation
preserved invariants
authorized changes
lost information
authority owner
consumer purpose
purpose-specific qualification requirements
```

但不把每次普通数据传输都伪造成新语义对象：

```text
immutable Artifact原样传递
  -> Artifact identity可以保持

发生表示、语义或信息压缩
  -> 新derived identity + preservation obligation

发生交接或消费
  -> 新handoff / consumption identity

发生新的执行
  -> 新attempt identity

发生用途或authority变化
  -> 重新绑定purpose并取得相应资格或授权
```

同一个Evidence可以被多个消费者引用，但：

```text
same Evidence
  != same purpose
same purpose
  != same qualification
same qualification
  != same Action Authorization
```

压缩、摘要和跨Agent交接可以发生；转换后的对象不能自动继承转换前对象对所有用途的资格。来源、world、观察、解释、UNKNOWN、
适用性或authority若在转换中丢失，下游必须拒绝越权使用、要求补证或回读原始对象。

本文只冻结这条长期设计纪律，不创建通用`TransformationContract` Schema或实现模块。

## 9. Qualified Linking与组合效用

局部能力取得资格，不产生组合资格：

\[
Qualified(A) \land Qualified(B) \not\Rightarrow Qualified(A \rightarrow B)
\]

组合必须重新检查：

```text
input and world identity
semantic compatibility
provenance continuity
failure and UNKNOWN preservation
authority boundaries
lifecycle and timing
resource interaction
actual downstream consumption
```

即使组合在语义、证据与权限上全部合格，也仍须独立回答完整系统是否值得采用。未来Capability Assembly应能建立有界对照，分别量出
观察、分析、handoff、决策和实际动作的成本与边际收益；不能因为某个组件局部有效就宣布完整产品具有正效用。

## 10. Preventive-rule Promotion

后置资格化发现的稳定失败机制，可以在独立评估后晋级为更早、更廉价的约束：

```text
Observed failure
  -> Qualified counterexample
  -> Stable failure mechanism or invariant
  -> Preventability assessment
  -> Candidate preventive rule
  -> bad-case rejection + legal-case acceptance + cost evaluation
  -> type / API / lint / schema / CI / repository / Agent rule
```

候选规则必须回答：

1. 原始反例与目标错误变体能否被拦截；
2. 相似但合法的路径是否仍能通过；
3. 规则是否放在真正拥有必要信息的边界；
4. 避免的失败成本是否超过误报、执行与维护成本；
5. foundation、applicability、version、supersession与retirement怎样管理。

前置约束是资格化经验的可失效缓存，不是真相或authority来源。foundation变化后可以重新资格化、替换或退役；规则存在也不能证明
Reality一定正确。

## 11. 当前方法路线保持不变

```text
M
  -> 最小不变量闭环与控制变量

R1
  -> transformation、handoff、identity与composition边界

post-R1
  -> 独立Case / Oracle / denominator / fault / mutation / seam / whole-chain反例资格化

AI global project review within frozen scope
  -> 系统核账、缺口与human review packet

Human Global Review and Stage Seal
  -> 人类决定是否接受基线与进入下一阶段

HARD STOP

Capability Assembly
  -> 尚未授权

Business Validation and System Utility
  -> 未来按真实任务验证净效用

Preventive-rule Promotion
  -> 将值得预防的合格经验前移
```

M与R1历史合同不因本产品模型被改写。post-R1仍以减少已冻结M/R1承诺的不确定性为推进理由；AI review不能替代human Seal；
Capability Assembly不能从post-R1绿色结果自动启动。

## 12. 产品北极星、底线与评价标准

### 产品北极星

> VeriTrail服务于一套Intent-to-Qualified-Outcome工程体系：将经人类或有界委托确认的工程意图，通过明确且可检查的任务语义、
> 受限能力组合、独立动作授权与真实证据核验，转化为语义未漂移、权限未越界、过程可追溯、未知诚实可见，并分别标注
> Qualification、Outcome、Task Completion与System Utility的工程成果。VeriTrail是其中的语义、身份、证据、资格、权限边界与
> 裁决内核。

### 系统底线

> 系统不以永远完成任务为目标；它以不伪造理解、不伪造权限、不伪造证据、不伪造完成为底线。

### 用户价值

> 最终评价标准不是生成了多少代码、通过了多少检查，而是真正处理了什么工程问题、完成到了什么程度，以及付出了多少代价。

## 13. 本successor的效力与停止线

本文只允许更新长期产品方向与职责分层。它不是：

```text
new Claim or CoverageObligation
post-R1 Case / Oracle / D / E / FulfillmentRule
Task IR or Transformation Schema
Capability Planner / Linker implementation contract
Action Layer authorization
external component integration decision
System Utility certificate
new product-stage Seal
roadmap scheduler
```

本candidate声明的local qualification gates是：

1. edited surface精确等于`README.md / AGENTS.md / doc485 / docs/project-state.md / docs/milestones.md`；
2. `git diff --check`通过，全部新增relative link指向存在对象；
3. doc480、doc484与Case Qualification JSON的exact bytes不变；
4. README、AGENTS、doc485、project-state与milestones都能唯一指向0.2 candidate身份和projection 1.6 candidate；
5. 三层产品定位、三个控制节点、四本账、Transformation边界、Qualified Linking、preventive-rule lifecycle与停止线逐项双向核账；
6. 不存在runtime、tests、workflow、Schema、JSON、Core、Provider、Analyzer、Action Layer或external component变化。

这些local gates只资格化当前candidate bytes，不替代original PR gates、protected exact-head merge、新exact-main gates、fresh
installed-product/raw-byte readback、independent reconciliation、finite closeout或post-closeout integrity。

当前保持：

```text
R1_0_1_TERMINAL_CLOSED
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN
POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_FROZEN
POST_R1_CLAIM_INVENTORY_0_1_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_FROZEN
CASE_GIT_2520_ROOT_TERMINAL_INVENTORY_001_QUALIFIED_FOR_BOUNDED_CLAIM_TEST
PR_549_CURRENT_HEAD_ORIGINAL_PUBLIC_CI_FAILED_RETAINED
WORKBENCH_DEPENDENCY_AUDIT_DEC2026_RECOVERY_QUALIFIED_HISTORY
POST_R1_ORACLE_INDEPENDENCE_AUDIT_NOT_STARTED
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
CAPABILITY_ASSEMBLY_NOT_STARTED_NOT_AUTHORIZED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED_NOT_AUTHORIZED
ACTION_LAYER_PRODUCT_EXPANSION_NOT_AUTHORIZED
```

本文全部最后门闭合以前，doc480继续是`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE`，本文只能是candidate。完整local、
original PR、protected exact-head merge、新exact-main gates、fresh readback、independent reconciliation与finite closeout全部闭合后，
0.2才可成为当前冻结导航reference；doc480随后保留为`FROZEN_QUALIFIED_HISTORY`，不能被改写成从未成立。

0.2冻结以后也必须返回fresh CONTROL LOOP。它不自动授权同一`(X,K)`的Oracle audit、自主长任务、Capability Assembly、外部工具接入、
Action Layer或任何新产品能力。
