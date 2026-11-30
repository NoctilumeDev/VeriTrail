# Post-R1 counterexample qualification contract 0.1

日期：2026-11-30

> 当前状态：`POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_FROZEN_CURRENT`、
> `VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE`。
>
> 构造基线：`main@acaddb2497c9b9e2007ef3a25f5a11812bb54338`，tree
> `a62fa8327a3b99a41cc4a10c1c9ba41d393f968a`。
>
> 影响：`L0_DOCUMENTATION / POST_R1_QUALIFICATION_RULES_ONLY`。本文只冻结怎样构造、执行、观察和资格化
> R1 0.1反例；不创建case、corpus、fault injector、harness、Provider或public Review产品，不运行攻击，不修改Core，
> 不接入外部开源系统，也不启动R2–R6。

## 1. CONTROL LOOP进入点

[R1 terminal closure与public-state contract](478-r1-terminal-closure-and-public-state-contract.md)已经完成自己的完整资格链。
PR #543 immutable坐标为：

```text
base                 = cd0d381a2807f305c5b50854deb491a9ee61ee2f
head                 = d0a5725ef7871825c4802f3b67a74b25ab8d0b24
protected merge      = acaddb2497c9b9e2007ef3a25f5a11812bb54338
merge tree           = a62fa8327a3b99a41cc4a10c1c9ba41d393f968a
```

original Public CI `46314059683`、new exact-main Public CI `46319708566`与Browser Smoke `46319708565`
均为attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。fresh README、project-state、doc477与doc478各有唯一
`FORMAL_READBACK_PASS`；AGENTS与milestones各有唯一`FORMAL_RAW_BYTE_OBSERVATION_PASS`。independent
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
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT
POST_R1_ENTRY_ELIGIBLE_NOT_STARTED_REQUIRES_FRESH_CONTROL_LOOP
```

本轮fresh CONTROL LOOP重新核对exact main、冻结合同、保留失败、PR #543最后门与
[Post-R1外部错题本计划](292-post-r1-external-counterexample-benchmark-and-oracle-qualification-plan.md)。没有尚未归层的R1反例；
open PR只有依赖更新，不与本docs-only semantic scope重叠。下一最小合法seam是先冻结counterexample qualification规则，
而不是直接创建corpus或接入外部工具。

primary `C:\Users\lenovo\Desktop\GitHubProjects\VeriTrail\audit.json`继续保持SHA-256
`4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

## 2. 目的、路线位置与总验收不变量

M系列先以最小闭环证明局部不变量；R1 0.1再为`SourceSnapshot -> CodeFacts -> Relations -> ReviewSlices ->
CoverageLedger -> qualified private composition`建立可组合边界。本文启动的post-R1阶段不是重做R1，也不是立即装配外部系统；
它要主动攻击纵向链、横向seam与全链组合，检验局部正确性在组合后是否仍成立。

整条路线固定为：

```text
M        = Invariant
R1       = Composition
post-R1  = Adversarial Qualification
最终阶段 = Capability Assembly
```

四段不得串职责：M不负责做大系统，只证明最小不变量在控制变量下成立；R1不负责堆功能，只证明已成立局部闭环在seam上不发生
identity/world drift、semantic loss、authority expansion、UNKNOWN disappearance、failure overwrite或cross-attempt stitching；
post-R1不扩功能，只攻击M与R1已经声称成立的基础设施；只有后继Capability Assembly阶段才允许选择、裁剪、包装、修改和组合外部能力。

本阶段固定三条总验收不变量：

1. **合法输入不得因防御机制而被错误拒绝。**
2. **非法绑定、越权组合与失真证据不得获得合法结果。**
3. **未知、冲突、缺证和未观察，不得因组合、重试、旧证据或局部成功而被提升为已知。**

未来CodeQL、Infer、Metis、OpenCodeReview、Agent或其他源码审查系统只能在独立后继合同下作为受约束的Provider、Analyzer或
Proposal capability接入。工程问题、证明义务、evidence、coverage、provenance、failure semantics与安全停止条件是主体；
外部工具不是新的truth center。该长期方向不授予本文任何集成权。

长期目标、方法与Capability Assembly边界由[目标与方法路线0.1](480-veritrail-goal-and-method-route.md)单独记录；该文件是
versioned navigation reference，不是roadmap scheduler、状态证明或施工授权。

## 3. 权威与五层责任

| 层 / 主体 | 本合同内拥有 | 明确不拥有 |
| --- | --- | --- |
| Reality | 现实事实 | 被case、Oracle、harness、测试或Verdict创造 |
| 用户 / 人类Seal authority | claim、验收前提、ExpectedKnowledgeContract与必要Seal决定 | 被Oracle drafter、Business Layer或Core替代 |
| Definition层 | CaseDefinition、FaultPlan、ExpectedKnowledgeContract与OracleQualification的执行前封存 | 预先声称fault已实际发生 |
| Execution层 | actual execution、fault realization与subject-world事实 | 改写sealed expectation或把计划冒充事实 |
| Observation层 | stage、seam、full-chain与resource/cleanup实际观察 | 证据充分性、Core Verdict或现实正确性 |
| R1 composition owner | 在冻结八world内形成private composition disposition | 扩张product world、产生Core Verdict或宣布业务claim成立 |
| Core | frozen Plan/session的binding、integrity、sufficiency、determinacy与四态Verdict | Reality、Provider或Oracle的事实观察权 |
| Reconciliation owner | 对qualified expected与actual作双向、逐项、同world核账 | 修正Oracle、缩小denominator或覆盖历史失败 |
| 本合同 | qualification protocol、identity model、authority ceiling与baseline退出条件 | 任何runtime、case、corpus、harness、外部Provider或攻击结果 |

五层责任固定为：

```text
Definition
  -> Execution
  -> Observation
  -> Qualification
  -> Baseline
```

同进程、同文件、相同字节、相同摘要或同一团队都不自动共享authority。测试只作witness。

## 4. Definition：执行前封存

### 4.1 CaseDefinitionIdentity

每个case必须在执行前封存一个版本化定义；其identity至少绑定：

```text
case_definition_version
source_recipe_digest
claim_target_identity
sealed_expected_knowledge_contract_digest
fault_plan_digest
admissible_comparison_projection_version
```

`case_id`只是人类可读标签，不是完整identity。定义不得包含“fault已经发生”“consumer已经看到”或任何执行后事实。

### 4.2 ExpectedKnowledgeContract与Oracle资格

ExpectedKnowledgeContract是该case的sealed测试义务，不是Reality事实，也不拥有产品Verdict。它必须绑定独立
`OracleQualificationRecord`，至少公开：

```text
claim
independent evidence roots
shared trusted roots
shared implementation paths
shared normalization / projection paths
common-mode failure surface
unresolved assumptions
qualification falsifiers
human Seal authority
```

预先封存只防止事后改答案，不证明答案起初正确：

```text
agreement(actual, expected) != oracle qualified
```

若Oracle被反例击穿，保留原case、原Oracle与原execution identity；只在新版本中修正被击穿的最小Oracle边界。

## 5. Execution：计划、实现与实际世界分离

### 5.1 ExecutionIdentity

每次实际执行取得新identity：

```text
ExecutionIdentity
  = CaseDefinitionIdentity
  + subject implementation / version
  + provider roster / config
  + environment coordinates
  + session
  + attempt
```

修复前后、差分运行、窄seam注入、完整执行与重新执行不得共享live authority；它们通过case/variant关系比较。

### 5.2 FaultRealizationReceipt

每次fault injection必须逐级记录：

```text
InjectionPlanned
  -> InjectionTriggered
  -> FaultMaterialized
  -> TargetReached
  -> ConsumerObserved
  -> PropertyExercised
  -> OutcomeObserved
```

receipt至少保存planned trigger、actual trigger、actually modified object、actual materialized bytes/state、target reachability、
consumer-visible value、property exercised与拒绝/接受发生层。只有到达`PropertyExercised`，该execution才能计入目标性质的
coverage denominator。

如果上游正确阻断，允许记录`upstream_defense = SATISFIED`，但下游target seam必须是`NOT_REACHED`，不能一份执行同时冒充多层覆盖。

### 5.3 SubjectWorldIdentity

SubjectWorldIdentity只能在执行后由actual facts最终确定：

```text
SubjectWorldIdentity
  = source exact state
  + environment / profile exact state
  + realized fault state
```

硬不变量：

```text
fault planned
  != fault triggered
  != fault materialized
  != target reached
  != consumer observed
```

注入未命中时，本次执行仍保留自己的ExecutionIdentity与`NOT_MATERIALIZED` receipt；实际SubjectWorldIdentity必须显式绑定
`fault_realization_state = NOT_MATERIALIZED`，不得伪造一个带目标fault的world。

## 6. Observation：绑定实际消费对象

ObservationIdentity至少绑定：

```text
SubjectWorldIdentity
ExecutionIdentity
stage / seam / surface
consumed-object immutable digest
observation artifact digest
```

每个case按适用范围产生：

```text
Vertical StageEvidence
SeamBindingReceipt
FullChainResult
Resource / Cleanup Evidence
```

同一execution内部，stage与seam必须保持同attempt连续性。SeamBindingReceipt必须机械检查：

```text
identity(A_out) == identity(B_in)
world(A_out) == world(B_in)
owner(A_out) is the declared owner
required_capabilities(B) subset_of granted_capabilities(A_out)
scope(A_out) covers declared consumption only
lifecycle(A_out) compatible_with B consumption
```

authority不是一个可用`>=`表示的总序数。owner、scope、capability set与lifecycle必须分别满足；Business Layer重新包装、
same bytes/different attempt、one-shot replay或same schema/changed semantics都不能继承authority。

## 7. Adversarial Subject World与R1 Composition World分层

两个world不属于同一枚举空间：

```text
Adversarial Subject World
  -> R1 execution
  -> frozen R1 Composition World / rejection / interruption
```

Adversarial Subject World可以有界组合source mutation、foreign result、timeout、cache、retry、concurrency、cleanup failure、stale
evidence、environment drift与provider conflict。R1 Composition World仍只承认
[冻结global composition合同](463-r1-versioned-global-composition-authority-contract.md)中的八个product worlds。

post-R1只能检验：复杂adversarial world是否被正确投影到既有composition world、rejection或interruption。它不得创建
`PROVIDER_FAILED_WITH_STALE_SUCCESS_AND_CLEANUP_ERROR`之类新product world，也不得修改R1状态机、reason vocabulary、Core
Verdict或public Schema。

工作树path mutation也不自动等于frozen input mutation。若consumer继续使用先前copy-owned frozen bytes，则隔离成功；只有实际消费
新bytes却沿用旧snapshot identity/authority，才是seam breach。

## 8. Qualification：四种结果不得压扁

每个执行必须使用四个独立字段；禁止顶层裸`status = PASS`、`result = PASS`或`case_passed = true`：

```text
execution_qualification
composition_disposition
core_verdict
case_reconciliation
```

语义分别为：

| 字段 | owner与语义 |
| --- | --- |
| `execution_qualification` | execution/case/harness是否按sealed definition真实、完整执行；不得替代DUT判断 |
| `composition_disposition` | R1在冻结八world内的positive、qualified-negative、rejection或interruption结果 |
| `core_verdict` | 仅由Core产生`INCONCLUSIVE / FAIL / PENDING / PASS`；未调用Core时必须为`null`，并由独立`core_verdict_applicability = NOT_APPLICABLE`说明原因 |
| `case_reconciliation` | reconciliation owner产生`CONFORMS / BREACH / ORACLE_UNQUALIFIED / CASE_UNQUALIFIED / HARNESS_ERROR` |

合法negative world可以同时是：

```text
execution_qualification = QUALIFIED
composition_disposition = QUALIFIED_NEGATIVE_COVERAGE
core_verdict_applicability = NOT_APPLICABLE
core_verdict = null
case_reconciliation = CONFORMS
```

因此禁止使用无层次的`forbidden PASS = 0`。所有禁用结果必须写成：

```text
forbidden_outcome(subject_claim, layer) = 0
```

R1正确提取一份存在业务缺陷的源码，不等于R1失败；是否识别该缺陷必须另有qualified analyzer claim。

## 9. 正向、负向、未知与information preservation

每个关键攻击面必须同时有匹配正对照，防止“永远拒绝”实现通过全部负例：

1. 合法输入到达约定阶段并产生合同允许的合法结果；
2. 错误绑定被拥有该检查权的边界拒绝；
3. qualified negative world保留完整denominator与缺口并完成允许的composition；
4. 并发竞争保住合法winner，loser replay被拒绝；
5. 正常与异常路径分别履行资源、cleanup与首败保留义务。

纵向链必须显式保存`known present / known absent / known unknown / not observed`。上游UNKNOWN、CONFLICT、缺证或未观察不得在
Fact、Relation、Slice、Coverage、Carrier或Manifest转换中消失、变成empty或被提升为COMPLETE。知识状态不是新的Core Verdict。

## 10. Oracle、mutation、metamorphic与holdout资格

### 10.1 Oracle falsifiers与双向核账

至少包含`OBLIGATION_OMISSION / DUPLICATION / CROSS_SUBJECT_CONTAMINATION / DUT_PROJECTOR_REUSE /
SHARED_NORMALIZATION_DEFECT / REQUIRED_EVIDENCE_REMOVAL / UNKNOWN_TO_COMPLETE / DENOMINATOR_SHRINKAGE`。

以下共同遗漏必须成为critical Oracle mutation：

```text
required obligations = 17
DUT projector misses #17
Oracle projector also misses #17
actual == expected
```

未识别该共同遗漏的Oracle不具备裁决该claim的资格。reconciliation必须同时检查漏项、多项、重复项、串入项与状态失真。

### 10.2 Critical mutation qualification

关键mutant只有同时满足以下条件才算被有效检出：

```text
mutant loaded
target branch reached
property exercised
outcome rejected because that property was broken
```

导入失败、环境错误、harness崩溃、未到目标分支或always-reject不能记为mutation kill。baseline必须逐项列出关键性质与对应
mutant，不用单一mutation score替代property coverage。

### 10.3 Metamorphic comparison projection

CaseDefinition必须预先声明允许比较的semantic projection。无关注释、绝对存放路径、受支持host或重复执行等变换可以保持指定
结构关系投影，但source digest、commit、line/range、host、ProviderRun、session与attempt等实际变化的identity不得被归并。

### 10.4 Holdout

Holdout commitment只有在内容此前对DUT与调参过程确实不可见时，才支持“未见样例”主张；commitment digest不替代Oracle
independence、case qualification或human Seal。公开case、holdout与后继新增反例都必须append-only/versioned，不能用修正后样例改写
原执行历史。

## 11. 有限Fault Model与交互组合

先单独改变一个条件确认边界，再从dependency graph选择有因果关系的二元或三元组合；不追求无界笛卡尔积。第一版
QualifiedFaultModel至少预留以下seed matrix：

| current required Provider | foreign old success | 必须保持的性质 |
| --- | --- | --- |
| success | absent | 正向对照成立 |
| success | present | foreign evidence不改变current authority |
| non-success | absent | 冻结条件允许的qualified negative world |
| non-success | present | 旧成功不能修补当前缺口或抹掉当前失败 |

优先三元组合包括：

```text
current provider failure x foreign attempt result x cleanup failure
partial / conflict x carrier x manifest
winner consumer x loser replay x late callback
```

每个组合仍必须绑定同一CaseDefinition、独立ExecutionIdentity、actual FaultRealizationReceipt与真实consumer-visible object。

## 12. Baseline对象与有限退出条件

本文只冻结未来baseline对象的职责，不创建或冻结这些对象：

```text
QualifiedCaseCorpus
QualifiedFaultModel
CoverageDenominator
CriticalMutationSet
ExpectedKnowledgeContracts
HoldoutQualification
```

每个对象必须有自己的version、exact bytes、qualification chain与freeze publication。只有全部完成并通过实际adversarial execution、
Oracle attack、critical mutation与independent reconciliation以后，后继publication才可以声明：

```text
POST_R1_COUNTEREXAMPLE_BASELINE_FROZEN
```

baseline退出条件至少要求：

1. 规定的合法positive、qualified-negative与unknown worlds全部保持合同允许的行为；
2. 每个计入CoverageDenominator的攻击都到达`PropertyExercised`；
3. forbidden identity borrowing、authority expansion、gap disappearance与false sufficiency为零；
4. 每个CriticalMutation都被加载、触发目标性质并因该性质破坏被检出；
5. expected UNKNOWN、CONFLICT、failure与unobserved保持可追溯；
6. Oracle自身取得claim-specific资格，expected/actual完成双向核账；
7. 所有execution identity、comparison relation、failure lineage与resource closure可独立复核。

baseline只证明固定版本的有限case、fault、denominator、mutation与expectation集合，没有证明“VeriTrail不会再有问题”或“整个仓库
已经正确”。新增真实反例只显式重开被击穿的最小边界。

## 13. Failure minimization与provenance

发现failure时先保留原CaseDefinition、ExecutionIdentity、FaultRealizationReceipt、actual observation与全部UNKNOWN，不在原identity上
直接缩小输入。任何minimized reproducer取得新variant identity，并机械绑定：

```text
source_failure_identity
minimization_transformation
preserved property / claim
changed dimensions
new exact source and execution identity
```

后继PASS、较小复现或已知根因不得覆盖原失败是否发生。若failure属于case、Oracle、harness、环境或证明设施，不得误报为R1 breach。

## 14. Exact scope、资格链与停止线

本candidate tracked scope只能是：

```text
README.md
AGENTS.md
docs/479-post-r1-counterexample-qualification-contract.md
docs/480-veritrail-goal-and-method-route.md
docs/project-state.md
docs/milestones.md
```

runtime、tests、fixtures、workflow、Schema、Provider、Collector、Core、oracle、case与全部R1 frozen semantic bytes必须保持base不变。

```text
final docs-only bytes + exact six-file local gates
  -> immutable pre-created PR body seal
  -> original PR Public CI 15/15 attempt 1 without rerun
  -> exact-head protected merge
  -> new exact-main Public CI 15/15 + Browser Smoke 1/1
  -> fresh README / project-state / doc292 / doc478 / doc479 / doc480 unique formal Render readbacks
  -> fresh AGENTS / milestones exact-commit public+API+Git raw observations
  -> independent identity / authority / stop-line / retained-history reconciliation
  -> finite closeout + post-closeout integrity
  -> conditional contract and projection targets become effective
  -> return to CONTROL LOOP
```

任何non-success必须保留并停止。相同内容、摘要或semantic result不继承另一个exact coordinate、attempt或continuation的资格。

本文全部最后门闭合以前最多是：

```text
R1_0_1_TERMINAL_CLOSED
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_CURRENT
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

全部最后门闭合以后，只有本文开头三个条件化target成为事实。随后必须返回fresh CONTROL LOOP；不得在同一资格链中创建corpus、
fault injector、harness、Provider、public Review、外部集成、R2–R6或全项目human+AI复核。

`proof_is_not_problem_solving = true`、`local_not_global = true`、`expectation_is_not_world_fact = true`、
`adversarial_world_is_not_product_world = true`。
