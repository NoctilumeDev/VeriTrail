# Post-R1首个claim-specific Oracle falsifier qualification 0.1 candidate

日期：2026-12-03

> 当前状态：`POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_FROZEN`、
> `ORACLE_PATH_GIT2520_LS_TREE_001_QUALIFIED_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_FROZEN_CURRENT`。
>
> 构造基线：`main@59d9fe40d863eaead38ab25fcc4f4a918a51b96d`，tree
> `954a5069c9a4406ca9d3306f57464ddd08673485`。
>
> 影响：`L0_DOCUMENTATION_AND_BOUNDED_QUALIFICATION_FACILITY / SAME_X_K_ORACLE_PATH_ONLY`。本文、封存计划、
> 资格设施、测试与结果record只检验一个已准入reference path能否识别预注册的协议错误与关键record mutation；不创建或
> 封存ExpectedKnowledgeContract、expected universe、CoverageObligation、D/E、FulfillmentRule、Fault Model或DUT corpus，
> 不执行DUT攻击，不修改R1/Core/runtime产品实现，不接入外部组件，也不启动正式human+AI全项目复核、Capability Assembly、
> Action Layer或R2–R6。

## 1. fresh CONTROL LOOP进入点

[文档488](488-post-r1-first-claim-specific-oracle-independence-audit-candidate.md)已经通过PR #552自己的完整资格链。候选
`a812506798b4d7ed5c2a7e70c1f1c38f7936956a`以tree
`954a5069c9a4406ca9d3306f57464ddd08673485`精确合入
`main@59d9fe40d863eaead38ab25fcc4f4a918a51b96d`；original Public CI `47107692286`、exact-main Public CI
`47117949433`与Browser Smoke `47117949465`均attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。9/9 fresh anonymous
exact-SHA readback、6/6 raw blob match、3/3 Render读取、independent reconciliation、28-file finite closeout与
post-closeout integrity全部成立；manifest SHA-256为
`8e266e0d36b6ce565e4eabe31e7167bfa70eaf75dd04aa2e67f4d1883eaa77f3`。

因此以下状态已经生效：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_ADMITTED_FOR_FALSIFIER_QUALIFICATION
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_7_FROZEN_CURRENT
```

fresh CONTROL LOOP重新核对exact main、工作法、doc292、doc479、doc481、doc484、doc488、机器可读records、DUT边界与
停止线。第一次`git ls-remote`观察收到TLS unexpected EOF；后继Git与公开GitHub API均独立观察到同一exact main
`59d9fe40d863eaead38ab25fcc4f4a918a51b96d`。该瞬时失败只作为source-coordinate observation保留，不改变main identity，
也不授权绕过资格链。

当前最小合法seam仍固定同一对象：

```text
X = CASE-GIT-2520-ROOT-TERMINAL-INVENTORY-001
K = INTEGRITY-SNAPSHOT-INVENTORY-001
Oracle path = ORACLE-PATH-GIT2520-LS-TREE-001
```

本轮只回答：该reference path在真实case world中，能否对预先封存的协议错误与关键record mutation产生已加载、已触达、
已exercise且因果可归属的拒绝。它不回答expected answer是否已取得资格，也不把Case或Oracle path的条目数变成coverage分母。

## 2. 封存计划与执行对象

[封存计划](post-r1-oracle-falsifier-qualification-plan-0.1.json)SHA-256为
`d334a41952bb5929a73dbcbc21fb43507e4c7b592d01397c5a47094ad283f9dc`。它在资格执行前固定：

- Git项目`v2.52.0` tag object `8273149fa7c8cbc30474b3d0028b62e2a474e152`；
- peeled commit `9a2fb147f2c61d0cab52c883e7e26f5b7948e3ed`；
- root tree `94f1ac8de654644ceff7b83c48619d420e6d37b6`；
- 4,682个terminal records及`3422 regular / 1258 executable / 1 symlink / 1 gitlink`；
- raw `ls-tree`摘要`545f7ec8186243915d027c2bcfe7b3991ccfc076df90d982bce2b419fad94a61`；
- canonical record摘要`427931a8ab7b5bc4b853c79c2afc4b38a28c934fba17ad3397b7bd818d121a71`；
- 8个协议falsifier、10个critical mutation与各自的预期拒绝原因；
- authority ceiling与不得在结果后缩小的required suite。

资格设施位于`scripts/post_r1_oracle_falsifier_qualification.py`，SHA-256为
`2ff3b0e9aee1d5bb5f939de78cf22599d4d6bc211fe41076aed9f18c214264e5`；测试位于
`tests/test_post_r1_oracle_falsifier_qualification.py`，SHA-256为
`bb0e2ccda8287dab7028dbb7bc89ac09ba1a0485de157b9783d077d3ebe1b993`。设施只使用Python stdlib与Git CLI，
不导入DUT package或复用DUT projector/normalization。

实际runtime仍是`git version 2.56.1.windows.1`，Git executable SHA-256为
`177bc8a9af84fa3a400c694c975fda731d048279c074e1a93947ce8b067ebb48`。因此继续保留：

```text
SOURCE_TO_BINARY_ATTESTATION_NOT_ESTABLISHED
```

source tag、runtime version与binary digest是不同provenance坐标；本轮没有把它们压成同一身份。

## 3. 预注册协议falsifiers

本轮required protocol suite固定为：

| id | 必须识别的错误 | 预期拒绝原因 |
| --- | --- | --- |
| `FALSIFIER-OBLIGATION-OMISSION` | required record遗漏 | `EXPECTED_UNIVERSE_MISMATCH` |
| `FALSIFIER-OBLIGATION-DUPLICATION` | required record重复 | `DUPLICATE_PATH` |
| `FALSIFIER-CROSS-SUBJECT-CONTAMINATION` | 其他subject混入 | `SUBJECT_IDENTITY_MISMATCH` |
| `FALSIFIER-DUT-PROJECTOR-REUSE` | reference复用DUT projector | `DUT_PROJECTOR_REUSE` |
| `FALSIFIER-SHARED-NORMALIZATION-DEFECT` | reference与DUT共享关键normalization | `SHARED_NORMALIZATION_DEFECT` |
| `FALSIFIER-REQUIRED-EVIDENCE-REMOVAL` | 必需Evidence缺失 | `REQUIRED_EVIDENCE_MISSING` |
| `FALSIFIER-UNKNOWN-TO-COMPLETE` | 缺证据却升级为完成 | `INCONSISTENT_COMPLETION_CLAIM` |
| `FALSIFIER-DENOMINATOR-SHRINKAGE` | 根据实际命中缩小要求集合 | `DENOMINATOR_SHRINKAGE` |

这8项不是DUT的CoverageObligation。它们只构成本资格设施自己的预注册required suite；未加载、未触达、未exercise、设施崩溃或
仅产生非预期拒绝，都不能计为qualified detection。

## 4. 关键record mutations

10个critical mutations分别攻击唯一symlink、唯一gitlink、一个regular、一个executable、directory误入terminal universe、path
drift、mode drift、type drift、OID drift与duplicate terminal record。每个mutation receipt必须同时满足：

```text
mutant_loaded = true
target_present = true
property_exercised = true
causal_rejection = true
```

因此“进程失败”“fixture不存在”“目标未触达”或“某个无关检查先拒绝”都不能冒充kill。suite按预注册item identity核账，重复执行或
重复Evidence不会扩大required或qualified item数。

## 5. 真实执行矩阵

修正后的同一facility在四个真实运行格中得到：

| coordinate | execution identity | Evidence SHA-256 | 结果 |
| --- | --- | --- | --- |
| CPython 3.10 normal | `a286b6559de4bbe9b2c1a528bbbd1d67336ae5d91fea5d428070052f68112751` | `ea41dda76ba0b6931edbbb05835468d453f096abc7dae5e4d418f9f32bff2639` | 18/18 QUALIFIED |
| CPython 3.10 optimized | `c7c6236f014bedce427261802ba4da612cf26b94f8e52610f7f80223bcb513a7` | `18db5628194417ade4ec6453a8bb15efdf452068fdf0eaccc70a7bba19798752` | 18/18 QUALIFIED |
| CPython 3.13 normal | `d96e3b7c009c0d6736c20aa9fa88992692fa3c69113f7ce11ffe3032face70e8` | `5741cbf20a60a0a91a74bcca5a217ea47f1078fdaf50ca1cb5cf58186bfc3b43` | 18/18 QUALIFIED |
| CPython 3.13 optimized | `3df165847174844e4227f4db2a0a57a7d89b99450971d1ba72ed322007fcb4fd` | `34868697e6f1bfd7b1eb0078064f132775cb5d24fa8e4bb0bda4a60ff1100e24` | 18/18 QUALIFIED |

四格receipt projection SHA-256均为
`1e76a753fd82c4b93e89ec4acffbe72e5ece4681f43bd48a422ccbd4c3902b2b`。机器可读结果保存在
[qualification record](post-r1-oracle-falsifier-qualification-0.1.json)。这些是candidate-stage real execution evidence，仍须由本
candidate自己的完整资格链闭合后才产生状态效力。

## 6. 首败与设施修正

第一版`encode_records`在每次循环内重新排序全部4,682条record，形成近似二次复杂度。matrix controller超过30秒观察预算；只有
CPython 3.10 normal写出旧设施结果，SHA-256为
`38a07d4ed7eb90c32b8c923378bda304ba9e9c3cad60d4b3b40c518d03d4c910`，execution identity为
`68d0be442d836ff4bf802962ba0f0e78e35f11698a9369882eaa848156b86a90`。旧facility没有把自身identity写入execution identity，
所以该结果保留为`SUPERSEDED_FACILITY_EXECUTION_RETAINED_NOT_COUNTED`；CPython 3.10 optimized owned child在识别缺陷后被终止，
没有输出Artifact。

修正只把排序移到循环外，并把facility SHA-256、Python/runtime与optimization坐标加入execution identity；没有改变sealed suite、
expected reasons或authority ceiling。后继四格PASS不覆盖原performance failure，也不把旧结果计入当前四格。

首次local cross-file Evidence核账helper又错误假定外部执行结果在top level保存`required_suite_item_count`与
`qualified_suite_item_count`。实际封存schema在`suite`下保存`required_suite_ids / qualified_suite_ids / receipts / suite_result`；
helper因此在首个coordinate停止，没有形成cross-file PASS，也没有修改Evidence。该失败保留为
`PROOF_FACILITY_RESULT_SCHEMA_ASSUMPTION_ERROR_RETAINED`；后继必须按实际schema重新执行完整四格核账。

后继核账已按实际schema完成四格file hash、execution identity、plan/facility binding与18项receipt检查；但首次重建公开
`cross_runtime_receipt_projection_sha256`时，又错误地只对Python canonical JSON的`receipts`数组取摘要。原摘要实际绑定
PowerShell ordered projection中的`suite_result / baseline / required / qualified / unqualified / receipts`，并使用
`ConvertTo-Json -Compress`字节。错误helper得到不同digest，没有形成projection reconciliation PASS，也没有修改Evidence；该失败保留为
`PROOF_FACILITY_PROJECTION_ASSUMPTION_ERROR_RETAINED`。后继必须按原投影和原序列化规则重算四格。

## 7. 本轮取得和未取得的结论

若且仅若本candidate自己的local/original/protected-merge/exact-main/readback/reconciliation/closeout链全部成立，本轮最多允许：

```text
ORACLE_PATH_GIT2520_LS_TREE_001_QUALIFIED_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION
```

其含义是：这个已通过claim-specific independence audit的路径，已经在同一case world中识别本轮预注册的18类协议/record破坏，
可以作为后继ExpectedKnowledgeContract与expected-universe构造的候选输入。它不等价于：

```text
ORACLE_QUALIFIED
EXPECTED_KNOWLEDGE_CONTRACT_FROZEN
EXPECTED_UNIVERSE_QUALIFIED_OR_SEALED
CLAIM_TRUE / CLAIM_FALSE
DUT_CONFORMS / DUT_BREACH
COVERAGE_OBLIGATION_OR_D_E_CREATED
FULFILLMENT_RULE_CREATED
FAULT_MODEL_OR_ADVERSARIAL_CORPUS_CREATED
DUT_ATTACK_EXECUTED
```

尤其，4,682条source records、18个qualification suite items、4个runtime execution与9个post-R1 Claim候选是四种不同计数单位，
都不能自动成为覆盖分母。

## 8. 当前stop lines

在本candidate自己的全部最后门闭合以前，只允许：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_ADMITTED_FOR_FALSIFIER_QUALIFICATION
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_7_FROZEN_CURRENT
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_QUALIFICATION_CANDIDATE_NOT_EFFECTIVE
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
```

并继续保持：

```text
POST_R1_ORACLE_QUALIFICATION_NOT_ESTABLISHED
POST_R1_EXPECTED_KNOWLEDGE_CONTRACT_NOT_STARTED
POST_R1_EXPECTED_UNIVERSE_NOT_QUALIFIED_NOT_SEALED
POST_R1_COVERAGE_OBLIGATION_CONSTRUCTION_NOT_STARTED
POST_R1_COVERAGE_DENOMINATOR_CONSTRUCTION_NOT_STARTED
POST_R1_FULFILLMENT_RULE_CONSTRUCTION_NOT_STARTED
POST_R1_FAULT_MODEL_NOT_STARTED
POST_R1_CORPUS_NOT_STARTED
POST_R1_HARNESS_NOT_STARTED
POST_R1_ADVERSARIAL_EXECUTION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED_NOT_AUTHORIZED
CAPABILITY_ASSEMBLY_NOT_STARTED_NOT_AUTHORIZED
ACTION_LAYER_PRODUCT_EXPANSION_NOT_AUTHORIZED
R2_R6_NOT_STARTED
```

## 9. 允许diff与完整资格链

本candidate只允许：

```text
README.md
AGENTS.md
docs/489-post-r1-first-claim-specific-oracle-falsifier-qualification-candidate.md
docs/milestones.md
docs/post-r1-oracle-falsifier-qualification-plan-0.1.json
docs/post-r1-oracle-falsifier-qualification-0.1.json
docs/project-state.md
scripts/post_r1_oracle_falsifier_qualification.py
tests/test_post_r1_oracle_falsifier_qualification.py
```

必须通过local exact-scope、plan/result JSON parse与cross-binding、facility/test identity、real four-grid execution、18个receipt的
load/reach/exercise/causal rejection、authority ceiling、UTF-8/LF/Markdown/link、upstream-byte preservation、global/local hygiene与primary
audit continuity，再建立single-purpose PR。之后仍须依次闭合original PR attempt、protected exact-head merge、新exact-main Public CI与
Browser Smoke、fresh anonymous exact-SHA readback、independent reconciliation、finite closeout与post-closeout integrity。

全部成立后，外部资格证据才可使：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_QUALIFIED_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_FROZEN_CURRENT
```

生效。随后必须返回fresh CONTROL LOOP；不得在同一资格链中顺带创建ExpectedKnowledgeContract、expected universe、D/E、
FulfillmentRule、Fault Model、corpus、harness或DUT attack，接入外部组件，启动正式global review、Capability Assembly、Action Layer或
R2–R6。
