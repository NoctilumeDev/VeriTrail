# VeriTrail 当前项目状态公开投影

> 本页是bounded current-state阅读投影，不是事实权威、状态机、roadmap scheduler、qualification record或施工授权。
> 完整append-only工程历史继续保存在[里程碑索引](milestones.md)；冻结合同、原始PR attempt、exact-main gates、Artifact、
> fresh installed-product readback与independent reconciliation继续拥有各自事实。

## 投影身份

```text
projection_contract: R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0
projection_status_rule: DOC491_PR555_MERGED_EXACT_MAIN_PUBLIC_CI_FAILED_THEREFORE_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
construction_exact_base: 3dffc6c0d67ecfaf3346793f0d5c82331b9b22b9
construction_tree: 356127bc7a86c6a7846576969d1c51d4dad67611
requalification_exact_base: 377273d8e5980a16cb147af7daccaec750983445
requalification_tree: 973e4553c5280db19f517f49c09d2c4e81c52859
reader_visible_correction_exact_base: 9f407c3272d7181a531d56a67ed0fb8479487965
reader_visible_correction_tree: c5ffe9adbb2c32045a2d026df4ff1599bcc1cd2e
oracle_independence_audit_exact_base: 7dca406c94b7bf0177f5e4669ad7262b9c9c7398
oracle_independence_audit_tree: cf124764adda56b8bf3a17d32667673131bfcf70
oracle_falsifier_qualification_exact_base: 59d9fe40d863eaead38ab25fcc4f4a918a51b96d
oracle_falsifier_qualification_tree: 954a5069c9a4406ca9d3306f57464ddd08673485
expected_knowledge_contract_exact_base: 35f88161c9722868d5b205b0e9bf7f18bb9e96af
expected_knowledge_contract_tree: fc9d1d17e3fd642e13baa81326b219d409c808ac
product_north_star_0_3_exact_base: 6e27b51f6694a45ccfaf3c118d84ef688e45d598
product_north_star_0_3_tree: d8351b5f3fd2cf28d28abab43ebfeae74e56dabc
product_north_star_0_3_merge: 6356f4abfa41ebe5abd548815ffc14b7b962cd1a
product_north_star_0_3_merge_tree: b4f4577119a76f01cdf20626c2b8515a87e0bb1e
product_north_star_0_3_exact_main_public_ci: 47208561088_ATTEMPT_1_FAILURE
product_north_star_0_3_exact_main_browser_smoke: 47208561185_ATTEMPT_1_SUCCESS
workbench_dependency_audit_dec2026_recovery: QUALIFIED_HISTORY
pr_549_qualification: MERGED_EXACT_MAIN_DUAL_GATES_AND_READBACK_PASS_RECONCILIATION_FAILED_NOT_QUALIFIED_NOT_FROZEN
last_qualified_projection: R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_FROZEN_CURRENT
post_r1_qualification_contract_0_1: FROZEN_QUALIFIED_HISTORY
coverage_denominator_binding_correction_0_1: DOC481_FROZEN_QUALIFIED_HISTORY
external_source_material_inventory_0_1: DOC482_FROZEN_QUALIFIED_HISTORY
claim_inventory_0_1: DOC483_FROZEN_QUALIFIED_HISTORY
first_claim_specific_case_qualification_0_1: DOC484_FROZEN_QUALIFIED_HISTORY
goal_and_method_route_0_1: DOC480_FROZEN_QUALIFIED_HISTORY
goal_and_method_route_0_2_successor: DOC485_FROZEN_REFERENCE_UNTIL_DOC491_QUALIFIED
goal_and_method_route_0_3_successor: DOC491_PR555_MERGED_EXACT_MAIN_PUBLIC_CI_FAILED_NOT_QUALIFIED_NOT_FROZEN
goal_route_0_3_exact_main_failure_boundary: DOC492_CANDIDATE_NOT_QUALIFIED
dispatch_history_reader_visible_correction: DOC487_QUALIFIED_HISTORY
first_claim_specific_oracle_independence_audit_0_1: DOC488_FROZEN_QUALIFIED_HISTORY
first_claim_specific_oracle_falsifier_qualification_0_1: DOC489_FROZEN_QUALIFIED_HISTORY
first_claim_specific_expected_knowledge_contract_0_1: DOC490_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
upstream_r1_state: R1_0_1_TERMINAL_CLOSED
```

PR #548已经把[首个claim-specific Case Qualification 0.1](484-post-r1-first-claim-specific-case-qualification-candidate.md)与
[机器可读record](post-r1-case-qualification-0.1.json)精确合入
`main@3dffc6c0d67ecfaf3346793f0d5c82331b9b22b9`，tree `356127bc7a86c6a7846576969d1c51d4dad67611`。
original Public CI `46480490802`、exact-main Public CI `46491816458`与Browser Smoke `46491816276`均attempt 1 SUCCESS
（15/15、15/15、1/1），没有rerun。fresh readback、independent reconciliation、99-artifact finite closeout与integrity已闭合。
因此以下状态已经成立：

```text
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_5_FROZEN_CURRENT
POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_FROZEN
CASE_GIT_2520_ROOT_TERMINAL_INVENTORY_001_QUALIFIED_FOR_BOUNDED_CLAIM_TEST
```

它仍不证明universal Claim truth；Oracle、Corpus、Fault Model、具体CoverageDenominator、FulfillmentRule、harness与counterexample
baseline仍未创建、未执行、未冻结。

PR #549旧head的original Public CI `46931123375` / attempt 1在未修改的Workbench dependency audit失败；更早的edited run
`46929377397`存在并被后继`synchronize`按concurrency取消。两个run identity均继续保留。
独立PR #550已把最小dev dependency修复合入
`main@377273d8e5980a16cb147af7daccaec750983445`，tree `973e4553c5280db19f517f49c09d2c4e81c52859`，并完成自身
original/exact-main双门、Browser Smoke、fresh anonymous readback、independent reconciliation与19-artifact closeout。因此依赖恢复
现在是qualified history，但不回填#549，也不替doc485取得资格。

PR #549随后从修复后main重新绑定，current-head original Public CI `47051383072`、exact-main Public CI `47059695013`与
Browser Smoke `47059695016`均attempt 1 SUCCESS（15/15、15/15、1/1），并合入
`main@9f407c3272d7181a531d56a67ed0fb8479487965`。README、AGENTS、doc485、milestones与project-state的fresh exact-SHA raw-byte
readback，以及README、doc485与project-state的Render读取均成立；但independent reconciliation发现AGENTS/milestones中的
`edited ... 仍没有创建run`与已保留run identity矛盾。因此#549只能是`MERGED / EXACT_MAIN_DUAL_GATES_PASS /
READBACK_BYTES_PASS / RECONCILIATION_FAILED / NOT_QUALIFIED / NOT_FROZEN`。

新的[目标、产品分层与方法路线0.2 successor](485-veritrail-goal-and-method-route-0.2-successor.md)只在长期方向层把用户价值、完整产品、
VeriTrail内核与外部能力生态分开；固定三个独立控制节点、四本账、Transformation纪律、Qualified Linking与preventive-rule
promotion。它不改写doc480历史，不增加post-R1 Claim，不创建Task IR或Transformation Schema，不授予Action Layer、自主长任务、
外部组件接入或Capability Assembly权限。

新的[dispatch-history reader-visible correction与freeze publication](487-veritrail-goal-route-dispatch-history-reader-visible-correction-and-freeze.md)
只修正上述公开事件链，不修改doc485产品语义。PR #551把exact candidate合入
`main@7dca406c94b7bf0177f5e4669ad7262b9c9c7398`，tree `cf124764adda56b8bf3a17d32667673131bfcf70`；original/exact-main
Public CI与Browser Smoke均attempt 1 SUCCESS（15/15、15/15、1/1），8/8 fresh anonymous readback、independent reconciliation、
29-artifact closeout与integrity成立。因此doc485是`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE`，doc487是qualified
history，projection 1.6是`FROZEN_CURRENT`。PR #549原失败world没有被回填或洗白。

## 当前产品身份校准与post-R1 seam

doc485已经正确固定三个控制节点、四本账、Transformation、Qualified Linking与preventive-rule promotion，但它把VeriTrail放在
Intent-to-Qualified-Outcome完整产品内部，并限定为语义、身份、Evidence、Qualification、authority与Verdict内核。M0–M14和R1的
实际完成物构成该包含关系的反例：VeriTrail已经拥有执行、观察、持久化、比较、实验分析、Workbench、源码知识派生、Coverage与
private composition等系统职责。

新的[最终产品北极星与系统定义0.3 successor](491-veritrail-product-north-star-and-system-definition-0.3-successor.md)只version bump
`PRODUCT_IDENTITY_AND_CONTAINMENT`：

```text
用户价值
  -> 可靠、可行动地处理真实工程问题

VeriTrail最终产品
  -> 模型无关、工具无关的智能工程控制与资格系统

Intent-to-Qualified-Outcome Compiler
  -> VeriTrail最终产品形态的统一描述

VeriTrail Core
  -> identity / evidence / sufficiency / deterministic bounded Verdict内核

外部能力生态
  -> 可替换Agent / Analyzer / Provider / tests / browser / runtime / CI
```

完整产品继续分别输出`Qualification / Outcome / Task Completion / System Utility`，并区分Task Semantic Seal、Action
Authorization与Global Baseline / Stage Seal。Qualification不能冒充Specification correctness，组件资格不能冒充组合资格，组合资格也
不能冒充正向系统效用。doc491不创建Task IR、Planner、Linker、Action Layer或外部组件接入；doc485在0.3全部最后门闭合以前继续是
当前冻结reference。

VeriTrail最终提供工程控制平面，不替代Codex、Claude Code或IDE。MCP可以作为候选transport/adapter，但不等于VeriTrail工程协议，
也不产生Task Semantic、Action、Evidence、Verdict或Stage authority；本文没有创建任何MCP tool、API或Schema。

PR #555随后把doc491 final head `7ec13f8883208aebb65942c89d668dab8db47a40`精确合入
`main@6356f4abfa41ebe5abd548815ffc14b7b962cd1a`，tree `b4f4577119a76f01cdf20626c2b8515a87e0bb1e`。
original Public CI `47198157373` attempt 1为15/15 SUCCESS，exact-main Browser Smoke `47208561185` attempt 1为1/1 SUCCESS；
但exact-main Public CI `47208561088` attempt 1在Python 3.13 `-O`的M10 repeatability positive witness观察到
`network:mobile / HostSocketNoBufferSpace`与raw `net::ERR_NO_BUFFER_SPACE`，以`COLLECTOR_ERROR / ERROR / FAIL`停止。
产品分类与cleanup符合冻结合同，更具体host resource cause保持`UNKNOWN`；该事实仍足以阻断doc491资格。因此fresh product readback、
independent reconciliation、finite closeout与integrity均未启动。新的
[failure-boundary audit candidate](492-veritrail-goal-route-0.3-exact-main-qualification-failure-boundary-audit.md)只保存该失败与authority
ceiling，不修改doc491/runtime/test/workflow，也不授权0.3 recovery、post-R1后继或Capability Assembly。

fresh CONTROL LOOP从上述新exact main重新核对后，只建立[首个claim-specific Oracle independence audit 0.1 candidate](488-post-r1-first-claim-specific-oracle-independence-audit-candidate.md)
与[机器可读audit record](post-r1-oracle-independence-audit-0.1.json)。对象仍是
`CASE-GIT-2520-ROOT-TERMINAL-INVENTORY-001 × INTEGRITY-SNAPSHOT-INVENTORY-001`，但当前只审计候选reference path与DUT关键
projector的因果分离；不授予Oracle或expected-universe authority。

PR #552随后把doc488 exact candidate精确合入
`main@59d9fe40d863eaead38ab25fcc4f4a918a51b96d`，tree `954a5069c9a4406ca9d3306f57464ddd08673485`；original Public CI
`47107692286`、exact-main Public CI `47117949433`与Browser Smoke `47117949465`均attempt 1 SUCCESS（15/15、15/15、1/1），
9/9 fresh anonymous readback、6/6 raw blob match、3/3 Render、independent reconciliation与28-file closeout/integrity成立。因此doc488
已经冻结，reference path已准入falsifier qualification，projection 1.7是`FROZEN_CURRENT`。

PR #553已经把doc489 exact candidate合入
`main@35f88161c9722868d5b205b0e9bf7f18bb9e96af`，tree `fc9d1d17e3fd642e13baa81326b219d409c808ac`；original Public CI
`47138188148`、exact-main Public CI `47151596835`与Browser Smoke `47151596757`均attempt 1 SUCCESS（15/15、15/15、1/1），
fresh anonymous readback、independent reconciliation、finite closeout与integrity成立。因此doc489已冻结，reference path已准入有界
expected-universe构造，projection 1.8是`FROZEN_CURRENT`。

fresh CONTROL LOOP现只建立同一`(X,K,Oracle path)`的
[首个claim-specific ExpectedKnowledgeContract与expected universe qualification 0.1 candidate](490-post-r1-first-claim-specific-expected-knowledge-contract-candidate.md)、
[封存合同](post-r1-expected-knowledge-contract-0.1.json)与
[机器可读资格结果](post-r1-expected-universe-qualification-0.1.json)。合同在execution前固定4,682条terminal record universe；四个独立
Python execution重建逐字节相同的完整records artifact。首次缺失`pytest`依赖与设施布尔字面量`NameError`继续保留。本candidate不创建
CoverageObligation、D/E、FulfillmentRule、Fault Model、corpus、harness或DUT attack。

当前继续保持：

```text
POST_R1_CLAIM_INVENTORY_0_1_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_FROZEN
CASE_GIT_2520_ROOT_TERMINAL_INVENTORY_001_QUALIFIED_FOR_BOUNDED_CLAIM_TEST
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_PR555_MERGED_EXACT_MAIN_PUBLIC_CI_FAILED_NOT_QUALIFIED_NOT_FROZEN
VERITRAIL_GOAL_ROUTE_0_3_EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_FROZEN_CURRENT
VERITRAIL_GOAL_ROUTE_0_2_DISPATCH_HISTORY_CORRECTION_QUALIFIED_HISTORY
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_QUALIFIED_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_UNIVERSE_0_1_CANDIDATE_NOT_QUALIFIED
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_9_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_UNIVERSAL_CLAIM_TRUTH_QUALIFICATION_NOT_ESTABLISHED
POST_R1_ADDITIONAL_CASE_QUALIFICATIONS_NOT_PRECOMMITTED
POST_R1_ORACLE_QUALIFICATION_NOT_ESTABLISHED_OUTSIDE_THIS_X_K
POST_R1_EXPECTED_KNOWLEDGE_CONTRACT_CANDIDATE_NOT_EFFECTIVE
POST_R1_EXPECTED_UNIVERSE_CANDIDATE_NOT_EFFECTIVE
POST_R1_COVERAGE_OBLIGATION_CONSTRUCTION_NOT_STARTED
POST_R1_COVERAGE_DENOMINATOR_CONSTRUCTION_NOT_STARTED
POST_R1_FULFILLMENT_RULE_CONSTRUCTION_NOT_STARTED
POST_R1_FAULT_MODEL_NOT_STARTED
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_CORPUS_NOT_STARTED
POST_R1_HARNESS_NOT_STARTED
POST_R1_ADVERSARIAL_EXECUTION_NOT_STARTED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED_NOT_AUTHORIZED
CAPABILITY_ASSEMBLY_NOT_STARTED_NOT_AUTHORIZED
ACTION_LAYER_PRODUCT_EXPANSION_NOT_AUTHORIZED
INDUSTRIAL_CAPABILITY_RECONNAISSANCE_READ_ONLY_COMPLETED_SEPARATE_AUTHORITY_LINE
INDUSTRIAL_COUNTEREXAMPLE_LEADS_UNQUALIFIED_NOT_ADMITTED_NO_R1_BREACH_ESTABLISHED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

## R1 0.1终态

PR #543已经把[terminal closure与public-state contract](478-r1-terminal-closure-and-public-state-contract.md)精确合入
`main@acaddb2497c9b9e2007ef3a25f5a11812bb54338`。其original/exact-main Public CI与Browser Smoke均attempt 1 SUCCESS，完整
fresh readback、independent reconciliation与finite closeout已经成立。因此：

```text
R1_0_1_TERMINAL_CLOSED
R1_TERMINAL_CLOSURE_PUBLIC_STATE_CONTRACT_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_0_FROZEN_HISTORICAL
```

保持事实。R1 0.1冻结的是private deterministic semantic slice链：

```text
SourceSnapshot
  -> Python 3.10 CodeFacts
  -> typed structural Relations
  -> bounded overlapping ReviewSlices
  -> CoverageLedger
  -> qualified private composition / closure evidence
```

它没有声称完整public Review产品、多语言全仓理解、自动修复、外部系统集成、R2–R6或整个工程问题已经全局解决。

## PR #544与doc479/doc480资格历史

PR #544 immutable坐标为：

```text
base                 = acaddb2497c9b9e2007ef3a25f5a11812bb54338
head                 = a00291ae64f32a39d32fc4408180b4c0195d628e
tree                 = 248d53b8f9617b9679eadc52f767e6a4336f7b66
protected merge      = cb76e10b0e96d460c8513fe04228bc455966cc59
```

original Public CI `46351157246`、exact-main Public CI `46357509156`与Browser Smoke `46357509165`均attempt 1 SUCCESS
（15/15、15/15、1/1），没有rerun。fresh README/project-state/doc292/doc478/doc479/doc480 Render与AGENTS/milestones
raw observations各有唯一qualifying PASS。independent reconciliation、183-artifact finite closeout与post-closeout integrity
SHA-256分别为：

```text
d1bf000e8e9cc535a76308e500e8bb806710ea2d3ab7feb7354706832d4abfc4
5e7c5197fe9961e8e74ddfbac433cdf6021b0d8456e57568bd2d7ddaf2228c96
8bbc5a585950904d0ae5ac23baaf6cc39ec7ffad0cf1e3d8bb8976aa51aa2d1e
```

因此`POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN / R1_PROJECT_STATE_PUBLIC_PROJECTION_1_1_FROZEN_CURRENT /
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE`曾完整生效。该合并、门禁、readback、reconciliation与closeout历史保持只读；
后继真实反例不把它改写成“从未资格化”。

[目标与方法路线0.1](480-veritrail-goal-and-method-route.md)继续保存`Invariant -> Composition -> Adversarial Qualification ->
Capability Assembly`长期地图。它不依赖本次denominator修正，不授予当前外部工具接入权；大厂来源不产生truth或Verdict authority。

## 当前最小重开边界

fresh CONTROL LOOP证明doc479 §5.2与§12第2项连用时，可能只把已经到达`PropertyExercised`的execution第一次构造成分母，形成：

```text
10 applicable obligations
6 exercised
4 not reached
reported as 6 / 6
```

这会把“没测到”偷换成“不需要测”。因此当前只重开：

```text
POST_R1_COVERAGE_DENOMINATOR_BINDING
```

[文档481](481-post-r1-coverage-denominator-binding-correction-contract.md)只冻结以下关系：

```text
qualified pre-execution applicability
  -> ApplicableCoverageObligations D

qualified execution evidence bound to each obligation
  -> Q_d

sealed FulfillmentRule_d(Q_d)
  -> unique fulfilled obligations E
```

并固定：

\[
E=\{d\in D\mid FulfillmentRule_d(Q_d)=SATISFIED\},\qquad E\subseteq D
\]

\[
coverage=\frac{|distinct(E)|}{|distinct(D)|}
\]

分母成员始终是obligation，不是execution、attack、Evidence文件或callback。未触发、未物化、未到达、未消费、未exercise、
证据未资格化、履行规则未满足或harness error只能让义务停在`D \ E`；不得把它从D删除。重复命中、重复Evidence与重复execution不得
膨胀E。复合义务必须满足预先封存的role、cardinality、identity与relation要求。

Coverage fulfillment与behavior reconciliation正交：一项义务可以完整履行，同时`case_reconciliation = BREACH`；这表示反例充分执行并
发现缺陷，不表示“没有测到”。100% coverage也不替代全部case符合期望。

doc479的identity/world/four-result/Oracle/metamorphic/holdout/R1八world/authority ceiling保持原边界；doc480不修改。本文不创建或冻结：

```text
QualifiedCaseCorpus
QualifiedFaultModel
ApplicableCoverageObligations D
QualifiedExerciseEvidence
FulfilledCoverageObligations E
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
4. 适用性决定覆盖分母；实际执行与合格证据依据封存FulfillmentRule决定覆盖履行。
5. 未覆盖不得缩小分母；重复覆盖不得扩大分子。
6. Coverage fulfillment不得与case reconciliation相互替代。

## 必须继续可见的failure boundary

- PR #544 doc479 diagnostic #1的HTTP 503 / `PARTIAL` / lower cause `UNKNOWN`继续保留；
- #544的managed-worktree sidebar cap、PowerShell quoting、错误doc292路径、empty-pipe、Windows glob、旧facility模板与pre-formal
  proof-target setup errors继续保留；
- 本轮managed worktree创建成功但侧栏注册再次因thread attachment identity超过100失败；该setup failure不影响checkout identity，
  也不取得任何资格；
- R1更早全部FAIL、ERROR、CANCELLED、setup failure与UNKNOWN继续由原owner保存；
- primary audit identity继续固定为SHA-256
  `4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

## 权威边界

| 主体 | 权威 | 明确不拥有 |
| --- | --- | --- |
| Reality | 现实事实 | 被文档、case、Oracle、测试或Verdict创造 |
| 用户/人类授权者 | claim、applicability、CoverageObligation与必要Seal决定 | 被Oracle drafter、Business Layer或Core替代 |
| Definition owner | 执行前封存D成员定义与FulfillmentRule | actual execution事实或事后缩小D |
| execution/observation | 实际fault realization、reachability、consumption与PropertyExercised | obligation membership或coverage fulfillment |
| coverage accounting owner | 只按D、qualified evidence与FulfillmentRule机械构造E | 改写D、重复计数、case reconciliation或Verdict |
| independent reconciliation | fulfilled execution与sealed expectation双向逐项核账 | 用CONFORMS/BREACH改变coverage计数 |
| Core | 证据完整性、绑定、充分性及确定性裁决 | Reality事实或Provider观察权 |
| 本页 | 当前有界公开阅读投影 | source of truth、scheduler、qualification或施工授权 |

## 当前停止线

doc481全部最后门闭合以前只能记录：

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
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

doc481完整资格链闭合后只使denominator binding correction与projection 1.2生效；随后必须返回fresh CONTROL LOOP。不得在同一资格链中
创建corpus、执行攻击、接入外部系统、启动public Review、全项目复核或R2–R6。

## 本projection的冻结生效条件

doc481 final docs-only bytes、local qualification、original PR attempt 1、protected exact-head merge、新exact-main Public CI与Browser Smoke、
fresh anonymous installed-product README/本页/doc292/doc479/doc480/doc481 Render、AGENTS/milestones raw+API+exact-Git byte observations、
independent identity/denominator/authority/stop-line/retained-history reconciliation、finite closeout与post-closeout integrity全部成立后，本页才成为
`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_2_FROZEN_CURRENT`。

任何non-success必须保留；本页不得用后来PASS覆盖旧失败，也不得删除`docs/milestones.md`中的append-only历史。
