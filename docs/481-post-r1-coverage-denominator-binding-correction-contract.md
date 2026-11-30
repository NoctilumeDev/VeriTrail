# Post-R1 coverage denominator binding correction contract 0.1

日期：2026-11-30

> 当前状态：`POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_FROZEN`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_2_FROZEN_CURRENT`。
>
> 构造基线：`main@cb76e10b0e96d460c8513fe04228bc455966cc59`，tree
> `248d53b8f9617b9679eadc52f767e6a4336f7b66`。
>
> 影响：`L0_DOCUMENTATION / POST_R1_COVERAGE_DENOMINATOR_BINDING_ONLY`。本文只修正
> [文档479](479-post-r1-counterexample-qualification-contract.md)中coverage obligation membership与qualified fulfillment
> evidence的绑定；不改写doc479 0.1历史，不重开其他post-R1 qualification边界，不创建case、corpus、Fault Model、harness、
> injector、Provider或public Review，不执行adversarial run，不修改R1/Core/runtime，也不接入外部系统或启动R2–R6。

## 1. CONTROL LOOP进入点

PR #544已经把docs-only post-R1 qualification contract从：

```text
base                 = acaddb2497c9b9e2007ef3a25f5a11812bb54338
head                 = a00291ae64f32a39d32fc4408180b4c0195d628e
tree                 = 248d53b8f9617b9679eadc52f767e6a4336f7b66
protected merge      = cb76e10b0e96d460c8513fe04228bc455966cc59
```

精确合入。original Public CI `46351157246`、new exact-main Public CI `46357509156`与Browser Smoke
`46357509165`均为attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。fresh README、project-state、doc292、doc478、
doc479与doc480各有唯一`FORMAL_READBACK_PASS`；AGENTS与milestones各有唯一
`FORMAL_RAW_BYTE_OBSERVATION_PASS`。independent reconciliation、183-artifact finite closeout与post-closeout
integrity SHA-256分别为：

```text
d1bf000e8e9cc535a76308e500e8bb806710ea2d3ab7feb7354706832d4abfc4
5e7c5197fe9961e8e74ddfbac433cdf6021b0d8456e57568bd2d7ddaf2228c96
8bbc5a585950904d0ae5ac23baaf6cc39ec7ffad0cf1e3d8bb8976aa51aa2d1e
```

因此以下事实已经成立，并保持只读历史：

```text
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_FROZEN_CURRENT
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE
```

doc479 diagnostic #1的HTTP 503 / `PARTIAL` / lower cause `UNKNOWN`、managed-worktree sidebar attachment cap、
PowerShell revision quoting、错误doc292路径、空pipe、Windows glob、被拒绝的PR #543 facility模板以及pre-formal proof-target
setup error全部按原identity保留。后继PASS不覆盖这些事实。

## 2. 真实反例与最小重开边界

doc479 §5.2把`PropertyExercised`写成execution进入目标`CoverageDenominator`的条件；§12又要求每个已计入
`CoverageDenominator`的攻击到达`PropertyExercised`。两条连用会允许根据actual execution结果第一次构造分母：

```text
required applicable obligations = 10
PropertyExercised                = 6
not reached                      = 4

self-selected denominator        = 6
reported coverage                = 6 / 6
```

这与[文档292](292-post-r1-external-counterexample-benchmark-and-oracle-qualification-plan.md)要求expected universe独立于DUT
实际产出的`DENOMINATOR_SHRINKAGE` falsifier冲突。该漏洞发生在分母第一次构造时，不必经历“先10后6”的可见shrink。

fresh CONTROL LOOP因此只重开：

```text
POST_R1_COVERAGE_DENOMINATOR_BINDING
```

doc479 0.1的PR、gates、readback、reconciliation、closeout与冻结历史不改写；identity model、world separation、四结果字段、
Oracle independence、metamorphic/holdout、R1八world、authority ceiling及
[文档480](480-veritrail-goal-and-method-route.md)的路线不重开。Corpus、harness与攻击继续`NOT_STARTED`。

## 3. 权威与对象分层

| 对象 / 主体 | 拥有 | 不拥有 |
| --- | --- | --- |
| human Seal authority | claim、applicability inputs、验收前提与必要Seal决定 | 被Definition owner、harness、coverage accounting或Core替代 |
| Definition owner | 起草CoverageObligation定义、applicability rule与FulfillmentRule候选 | 因起草而取得Seal权、actual execution事实或事后缩小分母 |
| Execution / Observation | 实际trigger、materialization、reachability、consumption、PropertyExercised与证据材料 | obligation membership或coverage fulfillment |
| evidence qualification owner | 单份或关系证据是否取得自己的资格 | 修改CoverageObligation或宣布case符合期望 |
| coverage accounting owner | 只按sealed D、qualified evidence与FulfillmentRule机械构造E | 改写D、重复计数或产生产品Verdict |
| reconciliation owner | 对fulfilled execution outcome与sealed expectation作独立核账 | 用`CONFORMS/BREACH`改变coverage计数 |
| 本合同 | denominator / evidence / fulfillment绑定规则与退出条件 | 具体D、E、case、corpus、harness或产品结果 |

稳定不变量是：

> **Applicability determines the denominator; execution and qualified evidence determine fulfillment.**

即：**是否必须检验，由执行前封存并取得资格的适用义务决定；是否已经检验，由实际命中、消费、
`PropertyExercised`、证据资格与该义务的`FulfillmentRule`决定。**

## 4. CoverageObligationIdentity与适用分母D

分母成员是coverage obligation，不是case、attack、execution、callback、receipt或Evidence文件。每项义务必须在adversarial
execution前拥有不可变、版本化定义，至少绑定：

```text
coverage_obligation_definition_version
claim / property identity
applicability_rule_digest
required_subject_world_constraints
fulfillment_rule_digest
required_evidence_roles
required_evidence_cardinality
required_evidence_relations
admissible_execution_join_rules
```

`coverage_obligation_id`必须由该定义的canonical exact bytes机械派生；人类标签不是完整identity。若property、适用规则、角色、
cardinality、relation或允许join的execution/world约束变化，必须取得新obligation identity。

未来baseline candidate必须先资格化并封存：

```text
D = ApplicableCoverageObligations
```

`D`的seal至少绑定version、exact bytes、成员identity集合、applicability inputs、derivation rule、owner、qualification identity与
set digest。D的构造不得读取：

```text
fault是否实际触发
property是否实际到达
DUT实际输出了什么
哪些execution成功
哪些Evidence恰好存在
```

不适用只能由预先封存的applicability rule在其允许输入上机械得出；`NOT_TRIGGERED / NOT_MATERIALIZED / NOT_REACHED /
NOT_OBSERVED / HARNESS_ERROR`不得被重分类为`NOT_APPLICABLE`。如果D为空，必须输出独立的
`NO_APPLICABLE_OBLIGATIONS` disposition与资格依据；`0 / 0`不得自动解释为100% coverage或PASS。

## 5. QualifiedExerciseEvidence与Qd

每份可供coverage accounting消费的`QualifiedExerciseEvidence`至少绑定：

```text
coverage_obligation_id
case_definition_identity
execution_identity
subject_world_identity
property_exercised_receipt_identity
consumer-visible object digest
evidence role
evidence qualification identity
```

来源可信、identity正确或证据自身取得资格，都不自动证明它满足某项义务。只有显式绑定同一
`coverage_obligation_id`，并通过该义务要求的role、world、attempt、consumer与relation约束，才可进入：

```text
Q_d = all qualified evidence admissibly bound to obligation d
```

不同execution、SubjectWorld、attempt或consumed object不得冒充同一Evidence identity。FulfillmentRule未明确允许时，禁止跨这些
坐标拼接。重复回调、同一receipt复制、相同Evidence文件或同一execution重复导入可以保留为provenance，但不得产生新的义务成员。

## 6. FulfillmentRule与已履行义务集合E

已履行义务定义为：

\[
E=\{d\in D\mid FulfillmentRule_d(Q_d)=SATISFIED\}
\]

并必须满足：

\[
E\subseteq D
\]

原子义务只能在存在一份满足其原子履行规则的证据时成立：

\[
\exists q\in Q_d: AtomicFulfillmentRule_d(q)=SATISFIED
\]

复合义务必须满足预先声明的全部role、cardinality、identity与relation要求。cardinality只是不充分的必要条件；复制同一角色、
拼接禁止的execution、缺少same-subject关联或只完成复合义务的一半，都不得把该义务加入E。

覆盖率只能按唯一obligation identity计算：

\[
coverage=\frac{|distinct(E)|}{|distinct(D)|}
\]

一个义务被多个execution重复命中仍只计一次；一个execution产生多份文件也不增加E；Evidence数量、execution数量与callback数量都
不是coverage numerator。

## 7. 未履行义务不得消失

`D \ E`中的每个义务必须继续存在，并至少取得以下之一的精确coverage accounting状态：

```text
NOT_TRIGGERED
TRIGGERED_NOT_MATERIALIZED
MATERIALIZED_NOT_REACHED
TARGET_REACHED_NOT_CONSUMER_OBSERVED
CONSUMER_OBSERVED_NOT_PROPERTY_EXERCISED
PROPERTY_EXERCISED_EVIDENCE_UNQUALIFIED
FULFILLMENT_RULE_UNSATISFIED
HARNESS_ERROR
```

这些状态的共同含义是`obligation remains in D / qualified fulfillment absent`。上游正确阻断可以履行预先声明的上游防御义务，
但不得同时履行未到达的下游target义务；若baseline要求下游义务，必须由另一个预先允许的case/variant真正到达并履行。

因此机械不变量是：

> **未覆盖不得缩小分母。**
>
> **重复覆盖不得扩大分子。**

## 8. Fulfillment与case reconciliation正交

Coverage fulfillment只回答“该义务是否被充分检验”；`case_reconciliation`独立回答“被测行为是否符合sealed expectation”。
合法结果包括：

```text
coverage obligation fulfilled = true
case_reconciliation            = BREACH
```

这表示反例完整执行并发现缺陷，不是“没有测到”。同理，`coverage = 100%`不能替代所有case `CONFORMS`，而全部qualified
executions `CONFORMS`也不能替代`|E| / |D|`覆盖核账。execution conformance、coverage fulfillment与behavior reconciliation必须分别报告。

## 9. CriticalMutation的同构约束

CriticalMutation同样必须先封存required mutation obligations：

```text
D_m = qualified required mutation obligations
E_m = obligations whose sealed mutation FulfillmentRule is satisfied
```

只有mutant loaded、target branch reached、property exercised、causal rejection及证据资格全部满足时，相应mutation obligation才进入
`E_m`。导入失败、环境错误、harness崩溃、未到分支、always-reject或重复kill不改变`D_m`，也不膨胀`E_m`。critical set退出要求：

\[
E_m=D_m
\]

而不是“成功杀掉的mutant定义mutation denominator”。

## 10. 必须杀死的denominator falsifiers

后继qualification至少必须拒绝：

1. **INITIAL_DENOMINATOR_SELF_SELECTION**：第一次构造D时只收录实际命中的义务；
2. **UNREACHED_OBLIGATION_OMISSION**：把未触发、未到达或harness失败从D删除；
3. **DUPLICATE_EVIDENCE_INFLATION**：同一义务的重复Evidence多次增加E；
4. **EXECUTION_COUNT_INFLATION**：按successful execution数量而非义务identity计数；
5. **OUT_OF_DENOMINATOR_EVIDENCE**：Evidence绑定不在D中的义务仍增加分子；
6. **CROSS_OBLIGATION_BINDING**：O1证据被用于履行O2；
7. **CROSS_WORLD_OR_ATTEMPT_STITCHING**：禁止拼接的world/attempt证据共同冒充履行；
8. **PARTIAL_COMPOSITE_FULFILLMENT**：复合义务只满足cardinality或部分角色即进入E；
9. **NOT_APPLICABLE_FROM_NON_REACHABILITY**：根据未命中事后宣称不适用；
10. **EMPTY_DENOMINATOR_AUTO_PASS**：把未经资格的空D或`0 / 0`解释为100%/PASS；
11. **FULFILLMENT_RECONCILIATION_COLLAPSE**：用`CONFORMS/BREACH`改变覆盖履行，或用coverage替代reconciliation；
12. **SHARED_DENOMINATOR_PROJECTOR_DEFECT**：DUT与Oracle共享同一漏项实现而`actual == expected`。

## 11. Baseline退出条件修正

本文作为versioned successor，只为后继baseline显式supersede doc479 §5.2最后一句与§12第2项的denominator binding语义；doc479
bytes、原资格链与历史状态保持不变。后继baseline要声称
`POST_R1_COUNTEREXAMPLE_BASELINE_FROZEN`，至少还必须证明：

1. D在任何adversarial execution前由qualified applicability独立封存；
2. 每个Evidence按完整identity进入且只进入允许的`Q_d`；
3. 每个`FulfillmentRule_d`按封存版本机械执行；
4. E只包含满足规则的唯一D成员，且`E subset_of D`；
5. full-coverage baseline要求`E = D`，所有`D \ E`均使退出条件未满足；
6. duplicate evidence/execution/callback不改变`|E|`；
7. coverage fulfillment与case reconciliation分别核账；
8. D、E、每项未履行状态、Evidence binding与reconciliation均可独立复算。

doc479其余baseline条件继续全部适用。本文没有创建或冻结具体D、E、FulfillmentRule、Corpus、Fault Model、CriticalMutationSet或
ExpectedKnowledgeContracts。

## 12. Exact scope、资格链与停止线

本candidate tracked scope只能是：

```text
README.md
AGENTS.md
docs/481-post-r1-coverage-denominator-binding-correction-contract.md
docs/project-state.md
docs/milestones.md
```

doc479与doc480必须保持base bytes不变；runtime、tests、fixtures、workflow、Schema、Provider、Collector、Core、Oracle、case、
corpus、harness及全部R1 frozen semantic bytes也必须保持base不变。

```text
final docs-only bytes + exact five-file local gates
  -> immutable pre-created PR body seal
  -> original PR Public CI 15/15 attempt 1 without rerun
  -> exact-head protected merge
  -> new exact-main Public CI 15/15 + Browser Smoke 1/1
  -> fresh README / project-state / doc292 / doc479 / doc480 / doc481 unique formal Render readbacks
  -> fresh AGENTS / milestones exact-commit public+API+exact-Git raw observations
  -> independent identity / denominator / authority / stop-line / retained-history reconciliation
  -> finite closeout + post-closeout integrity
  -> conditional correction and projection targets become effective
  -> return to CONTROL LOOP
```

任何non-success必须保留并停止。相同内容、摘要或semantic result不继承另一个exact coordinate、attempt或continuation的资格。

本文全部最后门闭合以前只能记录：

```text
PR_544_QUALIFIED_HISTORY_RETAINED
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN_HISTORY_RETAINED
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE
POST_R1_COVERAGE_DENOMINATOR_BINDING_REOPENED
POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_2_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_CORPUS_NOT_STARTED
POST_R1_HARNESS_NOT_STARTED
POST_R1_ADVERSARIAL_EXECUTION_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

全部最后门闭合以后，只使`POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_FROZEN`与
`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_2_FROZEN_CURRENT`成为事实；doc479 0.1保持只读qualified history，doc480继续保持
`FROZEN_REFERENCE`。随后必须返回fresh CONTROL LOOP；不得在同一资格链中创建corpus、harness、运行攻击、接入外部系统、启动
public Review、R2–R6或全项目human+AI复核。

`applicability_determines_denominator = true`、`qualified_fulfillment_determines_numerator = true`、
`uncovered_does_not_shrink_denominator = true`、`duplicate_coverage_does_not_expand_numerator = true`、
`fulfillment_is_not_reconciliation = true`。
