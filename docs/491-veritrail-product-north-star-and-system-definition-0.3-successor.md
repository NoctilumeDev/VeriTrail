# VeriTrail最终产品北极星与系统定义 0.3 successor

日期：2026-12-04

> 当前状态：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_FROZEN_REFERENCE`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_FROZEN_CURRENT`。
>
> 构造基线：`main@6e27b51f6694a45ccfaf3c118d84ef688e45d598`，tree
> `d8351b5f3fd2cf28d28abab43ebfeae74e56dabc`。
>
> 影响：`L0_DOCUMENTATION / PRODUCT_IDENTITY_AND_NORTH_STAR_ONLY`。本文是
> [目标、产品分层与方法路线0.2](485-veritrail-goal-and-method-route-0.2-successor.md)的versioned successor candidate；它保留
> 0.1、0.2及其全部资格历史，不修改M/R1历史合同，不创建Task IR Schema、Provider、Planner、Linker、Action Layer、
> System Utility certificate或新post-R1义务，不启动Capability Assembly，也不授权外部组件接入。

## 1. 为什么必须建立0.3 successor

0.2正确固定了用户价值、三个独立控制节点、四本账、Transformation纪律、Qualified Linking与preventive-rule promotion；这些认识
继续成立。

但0.2把产品拓扑写成：

```text
完整产品模型
  -> Intent-to-Qualified-Outcome工程体系

VeriTrail
  -> 该体系内部的语义、身份、证据、资格、权限边界与裁决内核
```

这个包含关系与VeriTrail已经完成的M0–M14和R1实际系统范围冲突。M0–M14并非只实现一个裁决内核：它们已经建立封存计划、资源预检、
有界执行、真实浏览器观察、Bundle与Catalog、Comparison、Pairing、Batch、受控项目命令、完整项目自举、真实项目链、Workbench、
系统审计、安全整改与发布。R1也并非只向一个外部产品提供若干事实：它已经建立exact SourceSnapshot、CodeFacts、typed Relations、
ReviewSlices、CoverageLedger、same-attempt continuity、carrier/manifest、admission与private global composition。

因此，被反例击穿的是一个产品身份命题：

```text
VeriTrail == 完整产品内部的一个小型验证内核
```

最小修正不是扩大M/R1 Claim，也不是立即建设整台未来系统，而是把三个身份重新绑定：

```text
VeriTrail
  = 最终产品

Intent-to-Qualified-Outcome Compiler
  = VeriTrail最终产品形态的统一描述

VeriTrail Core
  = VeriTrail内部的有界确定性裁决内核
```

0.2曾经取得资格的事实与资格链继续成立；0.3只显式version bump被新反例击穿的`PRODUCT_IDENTITY_AND_CONTAINMENT`边界。0.2不得被
改写成从未存在或从未取得资格。

## 2. 三个层次永久分开

### 2.1 用户价值

最高层北极星是：

> **可靠、可行动地处理真实工程问题。**

用户需要的不是更多代码、更多Agent调用、更多Analyzer发现、更多绿色检查或一份漂亮的PASS报告。最终必须回答：

- 原始工程问题被处理到了什么程度；
- 交付结果支持什么行动；
- 还剩哪些UNKNOWN、冲突、缺证、未观察与未授权边界；
- 任务的封存完成出口是否满足；
- 付完计算、延迟、人工、维护、风险与副作用成本后，方案是否值得采用。

### 2.2 最终产品：VeriTrail

> **VeriTrail是一套面向真实工程问题、模型无关且工具无关的智能工程控制与资格系统。**

它将经人类确认或有界委托确认的工程意图，转化为明确、可检查的任务语义；组织可替换的Agent、Analyzer、Provider与执行工具完成
工程任务；全过程维护语义连续性、身份、World、attempt、权限、证据、覆盖、失败与未知状态；最终交付可追溯、可核验、可行动的工程
成果，并分别核算Qualification、Outcome、Task Completion与System Utility。

VeriTrail不要求每次生成代码，也不要求每次都完成任务。诊断、修复、验证、无需修改、显式UNKNOWN、拒绝越权执行与请求人类决定，
都可能是合法Outcome；它们是否完成任务，必须按事先封存的完成出口另行核账。

### 2.3 内部裁决内核：VeriTrail Core

VeriTrail Core只在封存合同与已准入Evidence范围内负责：

```text
identity and binding checks
evidence integrity
coverage and sufficiency rules
deterministic rule evaluation
bounded INCONCLUSIVE / FAIL / PENDING / PASS Verdict
```

Core不替人定义业务目标，不创造Reality事实，不自行授予Action Authorization，不独自判断任务完成或商业价值，也不能把某一层的PASS
扩张成整台系统的SUCCESS。

## 3. 产品形态：Intent-to-Qualified-Outcome Compiler

`Intent-to-Qualified-Outcome Compiler`不是VeriTrail之外的另一款产品，也不是VeriTrail的上级容器。它描述VeriTrail最终应形成的
端到端产品形态：

```text
Human engineering intent
  -> candidate interpretations and explicit ambiguity
  -> Candidate Typed Task IR
  -> Business Acceptance Criteria
  -> Human Semantic Review and exact Seal
  -> Sealed Typed Task IR
  -> static semantic / applicability / authority checks
  -> capability planning and qualified linking
  -> independent Action Authorization
  -> controlled execution in an exact world
  -> observations / Evidence / provenance
  -> qualification and bounded Core Verdicts
  -> Engineering Outcome assembly
  -> four independent ledgers
  -> human-visible delivery and feedback
```

这里的“Compiler”表示将模糊工程意图逐步收敛为可执行、可核账的工程过程；它不声称自然语言语义天然确定，也不声称当前仓库已实现
统一Task IR、Planner、Linker、Business Layer或Action Layer。

## 4. 完整产品架构

```text
                    用户 / 人类Authority
                             │
          ┌──────────────────┼──────────────────┐
          │                  │                  │
       Chat / IDE         Workbench          API / CLI
          │                  │                  │
          └──────────────────┼──────────────────┘
                             │
                       Intent Gateway
                             │
                  Candidate Typed Task IR
                             │
                 Business Acceptance Criteria
                             │
        Seal(exact IR identity, human/delegated authority)
                             │
                     Sealed Typed Task IR
                             │
             Static Semantic / Authority Checking
                             │
                    Capability Planner
                             │
                     Qualified Linker
                             │
                    Action Authorization
                             │
         ┌───────────────────┼────────────────────┐
         │                   │                    │
      Codex/Claude         CodeQL/Infer        tests/browser/
      Agent roles          Analyzer roles      compiler/runtime
         │                   │                    │
         └───────────────────┼────────────────────┘
                             │
                    Controlled Execution
                             │
              Observation / Evidence / Provenance
                             │
        identity / world / attempt / coverage / failure
                             │
                       VeriTrail Core
                             │
                   bounded Core Verdicts
                             │
                Engineering Outcome Assembly
                             │
       ┌─────────────────────┼─────────────────────┐
       │                     │                     │
 Qualification Ledger   Task Completion Ledger   System Utility Ledger
       └──────────────────── Outcome Ledger ───────┘
                             │
                  用户结果 / 人类阶段决定
                             │
                 qualified failure feedback
                             │
           preventive type / API / lint / CI rules
```

VeriTrail不是只在最末端运行一次的“AI验收插件”。身份、语义、authority与Evidence纪律必须贯穿意图转换、能力组合、执行、交接、消费、
裁决和交付全过程。

## 5. 可替换入口与角色身份

用户可以通过Codex、Claude、其他Agent、IDE、网页、CLI或专用Workbench进入系统。交互入口可以替换，但入口到任务语义的转换不能被
当成无损事实：

```text
Agent proposes interpretation A
  -> human reviews exact Candidate IR
  -> Seal binds exact IR identity and authority
  -> later execution is checked against that sealed revision
```

Codex、Claude等能力并不总是“前端”。同一个产品可以让它们分别承担：

```text
interaction adapter
intent drafter
planner proposal source
implementation Agent
analysis Provider
review Proposal producer
```

每个角色必须有独立role identity、输入、输出、authority ceiling与failure semantics。同一个模型在多个角色中出现，不等于这些角色共享
资格或权力；同一个自然语言总结也不能替代原始Evidence或Human Seal。

### 5.1 VeriTrail是工程控制平面，不重造IDE

VeriTrail不需要替代Codex、Claude Code、IDE Agent或其他交互产品。它向这些入口和执行能力提供稳定的工程控制协议，使它们能够进入
受控工程模式：

```text
ordinary AI coding
  -> Agent edits code
  -> Agent self-reports completion

VeriTrail-qualified engineering
  -> exact task semantics and authority
  -> controlled capability calls and attempts
  -> Evidence / provenance / coverage
  -> qualification and bounded Verdicts
  -> Outcome / Completion / Utility reconciliation
```

未接入VeriTrail的Agent仍可能完成真实开发；它的“完成”只是没有进入VeriTrail资格体系，不能获得`VeriTrail-qualified`工程保证。

MCP可以成为一种候选传输与适配入口，但MCP本身不是Task authority、Evidence qualification或工程协议。稳定边界必须位于协议语义中，
而不是绑定某一种transport：

```text
MCP / HTTP / CLI / local library
  -> transport and adapter

Task / identity / authority / evidence / failure contracts
  -> VeriTrail engineering protocol
```

未来接口可以出现类似能力：

```text
create_candidate_task / seal_task
request_capability / authorize_action
begin_attempt / submit_observation / submit_artifact
close_provider_run / qualify / get_verdict
reconcile_outcome / get_task_completion
```

这些名称只说明可能的产品交互面，不冻结API、MCP tool、Schema或调用顺序，也不授予当前实现权。实际Human Seal不能被Agent自调用
冒充；Action Authorization仍须来自明确authority。控制流也不是单向“Agent调用VeriTrail”：VeriTrail未来可以按Sealed Task从
Capability Provider请求有界工作，再接收其Observation、Artifact或Proposal。

## 6. 三个独立控制节点

| 控制节点 | 决定什么 | 不代表什么 |
| --- | --- | --- |
| Task Semantic Seal | 目标、对象、约束、适用性、Business Acceptance Criteria、UNKNOWN边界与完成出口 | 任意动作已获准、现实事实已成立 |
| Action Authorization | 允许修改、运行、访问和调用什么，预算、风险、有效期与停止条件是什么 | 任务目标正确、Evidence充分、任务已完成 |
| Global Baseline / Stage Seal | 当前项目基线是否被人类接受、能否进入下一产品阶段 | 某项Core Verdict、外部组件或商业效用已成立 |

三个控制节点不能相互推导：

```text
semantic Seal != production write permission
repair authorization != deployment authorization
qualified Outcome != Task Completion
post-R1 baseline != human Stage Seal
human Stage Seal != Capability Assembly implementation evidence
```

有界委托只能来自事先的人类或组织授权。Agent可以在授权范围内机械实例化具体任务，不能自行扩大目标、适用性、成功标准、资源预算、
风险范围或行动权限。

## 7. 五类产品问题必须共同处理

### 7.1 目标问题

机器是否处理了用户实际提出的问题，而不是更容易执行或更容易证明的代理问题？Intent、Candidate IR、Sealed IR与Outcome之间必须具有
可追溯的semantic provenance。

### 7.2 执行问题

选择的能力是否适合当前任务？组件的输入、权限、生命周期、成本和失败语义能否组合？执行成功不能替代完成义务，组件成功也不能替代
全链成功。

### 7.3 认识问题

实际观察到了什么？Evidence能支持什么？是否存在共同错误根、竞争解释、缺证、冲突或不可观察状态？UNKNOWN不能因摘要、重试、
fallback或多数Agent同意而消失。

### 7.4 整体问题

局部正确是否真的形成全局正确？组合链是否保持身份、含义、失败和authority？观察、handoff、分析、人工复核与运行成本是否吃掉局部
能力收益？

### 7.5 交付问题

最终成果是否满足用户事先封存的完成出口？交付是否能够支持下一步行动？系统是否明确说明剩余缺口与需要谁决定？

这五类问题共同构成VeriTrail产品，不是五个可任意分离、各自宣称SUCCESS的插件。

## 8. 四本账必须独立输出

| 账本 | 核心问题 | 典型状态示例 |
| --- | --- | --- |
| Qualification | 结果有资格支持什么？ | VALID / INSUFFICIENT / UNQUALIFIED |
| Outcome | 实际交付了什么？ | FIX_VERIFIED / DIAGNOSIS / UNKNOWN / REFUSAL |
| Task Completion | 原始Seal的完成出口满足了吗？ | COMPLETED / NOT_COMPLETED / BLOCKED |
| System Utility | 付完全部成本后，方案值得采用吗？ | POSITIVE / NEGATIVE / NOT_YET_EVALUATED |

四本账不是Core四态的第二套Verdict，也不得合并成一个总`SUCCESS`。例如：

```text
Qualification   = VALID
Outcome         = UNKNOWN_WITH_MISSING_RUNTIME_TRACE
Task Completion = NOT_COMPLETED
System Utility  = NOT_YET_EVALUATED
```

系统正确保留了不知道，但用户任务没有完成。也可能出现：

```text
Qualification   = VALID
Outcome         = FIX_VERIFIED
Task Completion = COMPLETED
System Utility  = NEGATIVE
```

修复及其证据成立，但完整方案的资源、延迟、人工或维护成本使它不值得采用。

## 9. 合法工程Outcome

最终产品至少允许交付：

```text
verified code or configuration change
bounded diagnosis or root-cause finding
qualified evidence package
breach or regression finding
no-change-required conclusion
explicit UNKNOWN / CONFLICT / evidence gap
refusal of unauthorized or unsafe action
capability-insufficient result
request for human decision or additional evidence
```

系统不得为了保持“总能完成”的产品叙事而强制生成代码、猜测缺失事实、放宽覆盖义务或把拒绝越权写成失败。正确停止是一项产品能力；
正确停止是否完成用户任务，仍由Task Completion Ledger决定。

## 10. 外部组件是能力零件，不是事实中心

CodeQL、Infer、Metis、OpenCodeReview、Codex、Claude、compiler、tests、browser、database、CI和其他工业能力都只能以有界角色进入：

```text
Provider capability
Analyzer capability
Proposal capability
Action capability
```

每个组件必须能够：

- 明确输入、输出、版本、适用范围和资源边界；
- 保留来源、覆盖、冲突、失败与UNKNOWN；
- 被替换、关闭、隔离、Shadow运行和独立比较；
- 通过adapter或fork修正不符合系统合同的行为；
- 在组合后重新接受seam、whole-chain与utility qualification。

任何组件都不能因为品牌、大厂来源、模型能力、单体测试、多个Agent一致或高confidence而自动获得：

```text
Task Semantic authority
Oracle / ground-truth authority
Coverage completeness authority
Core Verdict authority
Task Completion authority
Stage Seal authority
```

VeriTrail根据任务选择最小、有信息增量的能力组合；“组件存在”不创建当前义务，“组件输出”也不定义自己的分母。

## 11. M、R1与post-R1在最终产品中的位置

### 11.1 M0–M14：纵向工程验证系统

M0–M14实际建立：

```text
sealed Plan and deterministic Verdict
resource preflight and bounded stopping
real Chromium observation
read-only Workbench
Bundle / SQLite index / Catalog / API
bounded orchestration and target lifecycle
same-plan rerun comparison
preregistered paired counterfactual analysis
full-factor batch and fixed-seed perturbation
controlled project commands
bounded full-project bootstrap
real-project end-to-end chains
presentation, system audit, remediation and release
```

`M = Invariant`是方法压缩：每个M里程碑都在有限world中选择控制变量，把相应的执行、观察、Evidence与裁决闭环打实。它不能被误读为
“M只实现一个点”或“VeriTrail只有Core”。M6–M8已经包含受控的Comparison、Pairing和Batch组合，但仍位于各自封存的局部分析合同中。

### 11.2 R1：源码知识与横向组合纪律

R1实际建立：

```text
Exact SourceSnapshot
  -> deterministic CodeFacts
  -> typed structural Relations
  -> bounded overlapping ReviewSlices
  -> staged CoverageLedger
  -> same-attempt continuity
  -> application admission
  -> carrier / manifest
  -> private global composition
```

`R1 = Composition`是方法压缩：它把组合纪律提升到跨阶段、跨Provider、跨语义对象与跨authority boundary的层级，保证意义、身份、覆盖、
失败状态与权威不在派生、handoff、消费和global composition中静默漂移。R1 0.1只在冻结的Python 3.10有限结构语义域内取得资格；方法可迁移，
资格不能自动迁移到支付、运行时因果、其他语言或商业事实定义域。

### 11.3 post-R1：攻击地基，不是扩建产品功能

post-R1用独立Case、Oracle、denominator、mutation、seam、whole-chain与holdout等方式攻击M/R1基础设施。它的目标是减少已冻结承诺的
不确定性，建立进入组合阶段所需的control-variable substrate；它不是产品终点，也不能因绿色结果自动启动Capability Assembly。

## 12. 从地基到完整产品的阶段路线

```text
M0–M14
  -> 纵向工程验证能力

R1
  -> 源码知识、handoff与横向组合纪律

post-R1
  -> 独立反例资格化与基础设施攻击

AI global project review within frozen scope
  -> 系统核账、缺口整理与human review packet

Human Global Review and Stage Seal
  -> 人类接受或拒绝当前基线

HARD STOP

Capability Assembly
  -> 按真实任务选择、裁剪、包装、修改和组合工业能力

Business Validation / System Utility
  -> 证明整台VeriTrail系统是否可靠解决问题并值得采用

Preventive-rule Promotion
  -> 把值得预防的合格失败经验前移为可失效约束
```

Capability Assembly是新的系统实验对象。局部组件资格不能继承为组合资格，组合资格也不能继承为正向System Utility。

## 13. Transformation与跨Agent纪律继续成立

任何发生语义、表示、用途、消费、attempt或authority变化的转换，必须说明：

```text
input identity
output / derived identity
derived-from relation
preserved invariants
authorized changes
lost information
authority owner
consumer purpose
purpose-specific qualification
```

不可变Artifact原样传递可以保持Artifact identity；新的交接、消费、执行和用途仍有自己的identity与资格。压缩后的摘要不能自动继承原始
Evidence对所有用途的资格。多个Agent重复转述同一来源，也不能膨胀为多份独立Evidence。

## 14. Preventive-rule feedback

真实失败可以在取得资格后逐步前移：

```text
Observed failure
  -> Qualified counterexample
  -> Stable failure mechanism / invariant
  -> Preventability assessment
  -> Candidate preventive rule
  -> bad-case rejection
  -> legal-case acceptance
  -> cost / maintenance / false-positive evaluation
  -> type / API / lint / schema / CI / repository / Agent rule
```

前置约束是资格化经验的可失效缓存，不是真相来源。foundation或任务定义域变化后，规则必须允许version、requalify、supersede或retire。

## 15. 防止目标漂移的施工准入问题

每一项后继技术工作在取得施工理由前，至少必须回答：

1. 它服务于哪一类真实工程问题或哪项已封存基础承诺？
2. 它增强VeriTrail产品链中的哪个明确能力，authority owner是谁？
3. 当前缺口有什么源码、合同、反例或Evidence依据？
4. 为什么这一刀是fresh CONTROL LOOP下的最小合法seam？
5. 它保持哪些原始目标与不变量，获准改变什么？
6. 它的成功进入哪一本账，哪些账明确没有因此成立？
7. 它是否增加组合、运行、人工、维护或错误拒绝成本，怎样观察？
8. 如果停止施工，哪个用户问题或后继资格会被真实阻断？

以下内容不能单独产生施工理由：

```text
某个大厂工具具有该能力
某个模块还可以更完整
能增加更多Schema / checks / tests / Agents
roadmap或文档编号看起来到了下一步
当前技术问题有趣
能够产生更多PASS、PR或代码
```

若一项工作不能追溯到最终产品能力、当前真实缺口和有限退出条件，就不得仅因技术上可做而获得施工授权。

## 16. 产品定义与不可突破底线

### 16.1 最终产品定义

> **VeriTrail是一套面向真实工程问题、模型无关且工具无关的智能工程控制与资格系统。它将经人类确认或有界委托确认的工程意图，
> 转化为明确、可检查的任务语义，组织可替换的Agent、Analyzer和执行工具完成工程任务；全过程维护语义连续性、身份、World、
> attempt、权限、Evidence、provenance、覆盖、失败与未知状态，最终交付可追溯、可核验、可行动的工程成果，并分别核算
> Qualification、Outcome、Task Completion与System Utility。**

### 16.2 组件原则

> 模型、Agent、Analyzer、compiler、tests和运行环境都是可替换的能力零件；它们提供能力，但不能自行定义目标、扩大权限、证明自己
> 完整或取得最终裁决与阶段转换权。

### 16.3 系统底线

> **系统不以永远完成任务为目标；它以不伪造理解、不伪造权限、不伪造证据、不伪造覆盖、不伪造完成、不伪造效用为底线。**

### 16.4 用户价值判断

> 最终评价标准不是生成了多少代码、安装了多少组件或通过了多少检查，而是真正可靠处理了什么工程问题、完成到了什么程度，以及付出
> 了多少代价。

## 17. 本successor的效力与停止线

本文只修正长期产品身份、包含关系、最终产品架构与防漂移标准。它不是：

```text
new post-R1 Claim or CoverageObligation
Task IR / Transformation / Provider Schema
Capability Planner / Linker implementation contract
Action Layer authorization
external component integration decision
System Utility certificate
human Stage Seal
roadmap scheduler
```

本candidate声明的local qualification gates是：

1. edited surface精确等于`README.md / AGENTS.md / doc491 / docs/project-state.md / docs/milestones.md`；
2. `git diff --check`通过，全部新增relative link指向存在对象；
3. doc480、doc485、doc487、doc490及post-R1 machine-readable records的exact bytes不变；
4. README、AGENTS、doc491、project-state与milestones唯一投影同一0.3 candidate身份；
5. `VeriTrail == PRODUCT`、`Intent-to-Qualified-Outcome Compiler == PRODUCT FORM`与
   `VeriTrail Core == INNER KERNEL`三个身份关系逐项成立；
6. M0–M14与R1实际完成物、三个控制节点、四本账、外部组件authority ceiling、阶段路线与防漂移问题双向核账；
7. 不存在runtime、tests、workflow、Schema、JSON、Core、Provider、Analyzer、Action Layer或external component变化。

这些local gates只资格化当前candidate bytes，不替代original PR gates、protected exact-head merge、新exact-main gates、fresh
anonymous product/raw-byte readback、independent reconciliation、finite closeout或post-closeout integrity。

当前保持：

```text
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_QUALIFIED_HISTORY
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_0_1_TERMINAL_CLOSED
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_UNIVERSE_0_1_CANDIDATE_NOT_QUALIFIED
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_ADVERSARIAL_EXECUTION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
CAPABILITY_ASSEMBLY_NOT_STARTED_NOT_AUTHORIZED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED_NOT_AUTHORIZED
ACTION_LAYER_PRODUCT_EXPANSION_NOT_AUTHORIZED
```

首轮local marker reconciliation发现本文只写了projection 2.0的条件化冻结目标，没有在当前状态块中写出精确candidate marker，因而
以`missing marker R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`停止。该读者可见投影缺口在本candidate
内通过补齐上述marker修正；首败identity继续保留，后继PASS不把它改写成从未发生。

本文全部最后门闭合以前，doc485继续是`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE`，本文只能是candidate。完整local、
original PR、protected exact-head merge、新exact-main gates、fresh readback、independent reconciliation、finite closeout与integrity全部
闭合后，0.3才可成为当前冻结北极星reference；doc485随后保留为`FROZEN_QUALIFIED_HISTORY`。

0.3冻结以后必须返回fresh CONTROL LOOP。它不自动资格化doc490，不创建D/E、FulfillmentRule、Fault Model、corpus、harness或DUT
attack，不启动自主post-R1长任务、正式global review、Capability Assembly、外部工具接入、Action Layer或任何新产品能力。
