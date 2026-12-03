# Post-R1首个claim-specific ExpectedKnowledgeContract与expected universe qualification 0.1候选

> 当前状态：`POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_FROZEN`、
> `POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_UNIVERSE_0_1_QUALIFIED`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_9_FROZEN_CURRENT`。
>
> 构造基线：`main@35f88161c9722868d5b205b0e9bf7f18bb9e96af`，tree
> `fc9d1d17e3fd642e13baa81326b219d409c808ac`。
>
> 影响：`L0_DOCUMENTATION_AND_BOUNDED_QUALIFICATION_FACILITY / SAME_X_K_ORACLE_EXPECTATION_ONLY`。本文、封存合同、
> 资格设施、测试与结果record只固定一个case/claim/reference-path的expected knowledge，并证明该expected universe可以在四个
> Python execution中从同一exact source world重建；不创建CoverageObligation、D/E、FulfillmentRule、Fault Model、DUT corpus或
> harness，不运行DUT，不修改R1/Core/runtime产品实现，不接入外部组件，也不启动正式human+AI全项目复核、Capability Assembly、
> Action Layer或R2–R6。

## 1. fresh CONTROL LOOP进入点

[文档489](489-post-r1-first-claim-specific-oracle-falsifier-qualification-candidate.md)已经通过PR #553自己的完整资格链：

```text
main@35f88161c9722868d5b205b0e9bf7f18bb9e96af
tree@fc9d1d17e3fd642e13baa81326b219d409c808ac
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_FALSIFIER_QUALIFICATION_0_1_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_QUALIFIED_FOR_BOUNDED_EXPECTED_UNIVERSE_CONSTRUCTION
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_FROZEN_CURRENT
```

original Public CI `47138188148`、exact-main Public CI `47151596835`与Browser Smoke `47151596757`均为attempt 1 SUCCESS；
fresh anonymous exact-SHA readback、independent reconciliation、34-artifact finite closeout与36-file post-closeout integrity成立。
closeout manifest与integrity SHA-256分别为
`f883891fd3ef766fffee9c90a887af3f987274b6fe3368572cd3bbdfec75a357`与
`3b04f6596011e39a641fab5f81912b7152a9c8df93892c9953ad1e5ea3c76783`。

fresh CONTROL LOOP没有发现新的R1产品反例，也没有新的未归层失败。当前最小未决边界是：同一`(X,K)`已经有qualified reference
path，但仍没有预先封存的ExpectedKnowledgeContract，也没有qualified expected-universe identity。若现在直接进入D/E或DUT，答案与
被测结果仍可能在执行后被重写。因此本轮只固定预期知识并资格化它的构造路径。

## 2. 两个对象必须分离

本轮建立两个不同对象：

| 对象 | 决定时点 | 职责 | 不拥有 |
| --- | --- | --- | --- |
| `ExpectedKnowledgeContract` | execution前 | 固定case、claim、source、预期record universe、构造协议、未决假设与authority ceiling | Reality、DUT Verdict、Coverage |
| `ExpectedUniverseQualificationRecord` | execution后 | 记录实际source binding、runtime、完整records artifact、expected-universe identity与资格结果 | 改写合同、扩张Claim、创建D/E |

因此：

```text
presealed expected knowledge
  != observed reconstruction result
  != future DUT actual
```

合同文件是[post-r1-expected-knowledge-contract-0.1.json](post-r1-expected-knowledge-contract-0.1.json)，其SHA-256为
`61a3feb95dc47f6d81d563c3b8036dd2913fcdf62e677b3993fd35ef74b221a7`。tracked资格结果是
[post-r1-expected-universe-qualification-0.1.json](post-r1-expected-universe-qualification-0.1.json)，其SHA-256为
`c5190b5901366fa071f11581df5e033de853dbe677bb216a3d5e432a7ae79b85`。

## 3. 封存的expected knowledge

唯一subject仍是：

```text
repository: https://github.com/git/git.git
tag object: 8273149fa7c8cbc30474b3d0028b62e2a474e152
peeled commit: 9a2fb147f2c61d0cab52c883e7e26f5b7948e3ed
root tree: 94f1ac8de654644ceff7b83c48619d420e6d37b6
object format: sha1
analysis root: repository root
```

唯一Claim仍是`INTEGRITY-SNAPSHOT-INVENTORY-001`。本轮只封存这个exact tree的terminal universe：

```text
terminal records: 4682
regular blob:     3422
executable blob:  1258
symlink blob:        1
gitlink:             1
directory:           0
duplicate path:      0

raw ls-tree SHA-256:
545f7ec8186243915d027c2bcfe7b3991ccfc076df90d982bce2b419fad94a61

canonical record payload SHA-256:
427931a8ab7b5bc4b853c79c2afc4b38a28c934fba17ad3397b7bd818d121a71
```

计数单位是唯一`path + mode + object type + object id` terminal record。4,682不是Coverage denominator；它只是本case expected
universe中的source record数量。

## 4. 构造与资格结果

资格设施[scripts/post_r1_expected_knowledge_qualification.py](../scripts/post_r1_expected_knowledge_qualification.py)只使用Python stdlib与Git CLI，
不导入`veritrail_review` DUT。设施与测试SHA-256分别为
`9d31b0dcae7305936970df749f65ee9c51ab5898144179628c5a587c6472fe29`与
`f5b3c7100802c631bcc350d220f0fe595ecaca82de2cf59451de0ea0b7192ca4`。

四个独立execution均绑定同一合同、同一exact upstream blobs、同一case tag/commit/tree与同一Git runtime binary：

| coordinate | result SHA-256 | execution identity |
| --- | --- | --- |
| CPython 3.10 normal | `c5190b5901366fa071f11581df5e033de853dbe677bb216a3d5e432a7ae79b85` | `e7f4e3e9c5b4486c0f3e1427d4f81eab54da754bd1173052109611b8876ceac0` |
| CPython 3.10 optimized | `5fc0ebd408c1882364e093f528efa3dea08f6bcd25a93e485be94424d8ae6c80` | `23f663d9251493777a2263881f78a5a05e84a2bb6d1af74f234fd4090d9a6056` |
| CPython 3.13 normal | `e6b24443ac867ab6806732ef1ec3b6b95c27fe7955415ead9df7937f082b29a2` | `d1263101e591c3da4156efabb489bf4b0a00e7f0bb78b924a29917048e9c6b0f` |
| CPython 3.13 optimized | `9da422878589d03181ef4f3aba29b39e9a5ce840fd7620b5f5677ac1412e03c3` | `3c347c8c8329ca8d8a559fb327bf20d59ca1d55319953c282cbbe0016284379e` |

四份完整records artifact各为1,199,447 bytes，SHA-256都为
`a0f8d291574061e7e6cfd6955fa7f0ec85553a41f6be53a827a7b72bd60a0fd9`。它们不是四份独立证据根；它们是四个execution重建同一
universe的逐字节一致产物。共同expected-universe identity为
`e964f1a795d0b0731838c68c324a91da52d83806f8d35cf827d0ad670d8970f1`，共同semantic projection SHA-256为
`393ef0539f965baf000ae32501bd09cc220a574753ed1e8433d4cb19fdaef87f`。

完整records artifact保留在资格证据与finite closeout中；仓库只保存封存合同、identity、digest与一个tracked qualification result。
未来消费者必须从exact source重新生成完整records并核对digest，不能只相信4,682计数或手工摘要。

## 5. Oracle qualification边界

本轮可成立的Oracle语义只有：

```text
QUALIFIED_FOR_THIS_X_K_EXPECTED_UNIVERSE_ONLY
```

独立根、共享根、共享实现、common-mode surface与未决假设全部保留在合同中。特别是：

```text
SOURCE_TO_BINARY_BUILD_ATTESTATION_NOT_ESTABLISHED
FUTURE_DUT_WORLD_BINDING_NOT_ESTABLISHED
FUTURE_EXECUTION_PROFILE_APPLICABILITY_NOT_ESTABLISHED
```

第一个缺口不被伪造成source-to-binary证明；后两个必须由未来DUT execution与applicability qualification解决。当前资格不能外推到
unknown mode、corrupt/missing object、SHA-256 object format、resource exhaustion、所有Git path edge case或其他Claim。

## 6. 保留的qualification-facility failures

第一次测试入口错误地假设系统Python已安装`pytest`；3.10与3.13均返回`No module named pytest`。后继改用仓库既有
`unittest`入口，但不把首次依赖假设失败写成从未发生。

第一次真实construction在四格第一项、任何result/records文件写出以前，由设施结果字典中的JSON布尔字面量`true/false`触发Python
`NameError`。原证据目录保留为空；修正只把字面量改为`True/False`并在新的rev2 execution identity下重跑。后继四格PASS不覆盖这条
`QUALIFICATION_FACILITY_IMPLEMENTATION_FAILURE_RETAINED`，也不把它误报为Oracle、Case或R1 failure。

## 7. Authority ceiling与stop lines

若且仅若本candidate自己的全部最后门闭合，本轮最多允许：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_UNIVERSE_0_1_QUALIFIED
ORACLE_QUALIFIED_FOR_THIS_X_K_EXPECTED_UNIVERSE_ONLY
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_9_FROZEN_CURRENT
```

它不等价于：

```text
UNIVERSAL_CLAIM_TRUE / CLAIM_FALSE
DUT_CONFORMS / DUT_BREACH
COVERAGE_OBLIGATION_OR_D_E_CREATED
FULFILLMENT_RULE_CREATED
FAULT_MODEL_OR_ADVERSARIAL_CORPUS_CREATED
DUT_ATTACK_EXECUTED
```

当前继续保持：

```text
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

## 8. 允许diff与完整资格链

本candidate只允许：

```text
README.md
AGENTS.md
docs/490-post-r1-first-claim-specific-expected-knowledge-contract-candidate.md
docs/milestones.md
docs/post-r1-expected-knowledge-contract-0.1.json
docs/post-r1-expected-universe-qualification-0.1.json
docs/project-state.md
scripts/post_r1_expected_knowledge_qualification.py
tests/test_post_r1_expected_knowledge_qualification.py
```

必须通过local exact-scope、合同/结果JSON parse与cross-binding、facility/test identity、real four-grid construction、4,682-record artifact
逐字节一致、authority ceiling、UTF-8/LF/Markdown/link、upstream-byte preservation、global/local hygiene与primary audit continuity，再建立
single-purpose PR。之后仍须依次闭合original PR attempt、protected exact-head merge、新exact-main Public CI与Browser Smoke、fresh
anonymous exact-SHA readback、independent reconciliation、finite closeout与post-closeout integrity。

全部成立后，上述条件化状态才生效。随后必须返回fresh CONTROL LOOP；不得在同一资格链中顺带创建CoverageObligation、D/E、
FulfillmentRule、Fault Model、corpus、harness或DUT attack，接入外部组件，启动正式global review、Capability Assembly、Action Layer或
R2–R6。
