# Post-R1首个claim-specific Oracle independence audit 0.1 candidate

日期：2026-12-03

> 当前状态：`POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_FROZEN`、
> `ORACLE_PATH_GIT2520_LS_TREE_001_ADMITTED_FOR_FALSIFIER_QUALIFICATION`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_7_FROZEN_CURRENT`。
>
> 构造基线：`main@7dca406c94b7bf0177f5e4669ad7262b9c9c7398`，tree
> `cf124764adda56b8bf3a17d32667673131bfcf70`。
>
> 影响：`L0_DOCUMENTATION / ONE_BOUNDED_CASE_CLAIM_ORACLE_PATH_AUDIT_ONLY`。本文与配套JSON只审计一个候选
> expected-universe路径相对一个具体DUT claim projector的因果独立性；不授予Oracle ground-truth或Verdict authority，不创建正式
> ExpectedKnowledgeContract、CoverageObligation、D/E、FulfillmentRule、Fault Model、corpus或harness，不执行DUT攻击，不修改
> R1/Core/runtime，不接入外部组件，也不启动正式human+AI全项目复核、Capability Assembly、Action Layer或R2–R6。

## 1. fresh CONTROL LOOP进入点

[文档487](487-veritrail-goal-route-dispatch-history-reader-visible-correction-and-freeze.md)已经通过PR #551自己的完整资格链：
original Public CI `47072331254`、exact-main Public CI `47082725185`与Browser Smoke `47082725006`均attempt 1 SUCCESS
（15/15、15/15、1/1），没有rerun；fresh anonymous exact-SHA readback为8/8 PASS，independent reconciliation为PASS，
29-artifact finite closeout与post-closeout integrity均成立。PR #549的reader-visible reconciliation失败、edited cancelled run、
synchronize failed run、本地失败candidate与proof-facility失败继续保留原identity。

因此以下状态已经生效：

```text
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_6_FROZEN_CURRENT
VERITRAIL_GOAL_ROUTE_0_2_DISPATCH_HISTORY_CORRECTION_QUALIFIED_HISTORY
```

fresh CONTROL LOOP重新核对exact main、工作法、doc292、doc479、doc481、doc484、Case JSON、DUT源码、公开PR与停止线。四个open
PR均为旧Dependabot依赖更新，不与本语义范围重叠；没有新的R1产品反例或尚未归层施工。当前最小合法seam仍是同一配对：

```text
X = CASE-GIT-2520-ROOT-TERMINAL-INVENTORY-001
K = INTEGRITY-SNAPSHOT-INVENTORY-001
```

但本轮只回答：候选expected-universe路径是否与DUT关键遗漏路径具有足够、公开、claim-specific的因果分离。它不把路线文档、
Case Qualification或materialization agreement当成Oracle资格。

## 2. Oracle independence的判定对象

本轮不要求Oracle与DUT完全不共享任何对象、工具或可信根。判定对象是：

```text
若DUT的terminal projector遗漏、重复、错误分类或按后继parser成功结果缩小universe，
候选reference path是否会沿同一关键实现路径同步产生相同错误？
```

因此：

```text
shared exact source world          != independence failure
shared declared trust root         != hidden common-mode path
different file/process/repository  != causal independence
agreement                          != oracle qualification
```

共享必须公开；关键projector、normalization或denominator路径未分离时不得宣称independent verification。

## 3. DUT exact implementation path

当前DUT SourceSnapshot路径绑定exact main中的四个blob：

| path | Git blob | SHA-256 | 角色 |
| --- | --- | --- | --- |
| `plugins/review-attention/src/veritrail_review/source_snapshot.py` | `2197376c...` | `22218039...c1e5` | acquisition编排、canonicalization与publish |
| `plugins/review-attention/src/veritrail_review/git_objects.py` | `2b2a8173...` | `73e868cc...db8c` | `cat-file`读取、raw tree parser、递归projector、kind mapping |
| `plugins/review-attention/src/veritrail_review/contracts.py` | `575fec62...` | `b44fe4f6...4e30` | SourceSnapshot document、inventory digest与producer validation |
| `plugins/review-attention/src/veritrail_review/canonical.py` | `046a8c5b...` | `92e7dbe4...b6c4` | canonical JSON与digest primitives |

DUT关键链是：

```text
Git cat-file -t / -s / <type>
  -> _read_verified_body
  -> verify_git_object_bytes
  -> _parse_commit_tree_oid
  -> _resolve_analysis_root
  -> _parse_tree
  -> _walk_tree
  -> mode/type/kind projection
  -> raw-path sort
  -> build_source_snapshot_document
  -> validate_source_snapshot_document
```

因此DUT可能产生terminal omission/duplication的关键实现面，是VeriTrail自己的Python tree decode、递归、path assembly、mode/type/kind
projection与canonical inventory构造；单独调用另一个Python wrapper或复用`acquisition.inventory`不会形成独立参考路径。

## 4. Candidate reference path

候选reference path固定为：

```text
exact root tree 94f1ac8de654644ceff7b83c48619d420e6d37b6
  -> git ls-tree -r -z --full-tree <root-tree>
  -> parse NUL-delimited mode/type/OID/path records
  -> reject malformed or duplicate paths
  -> sort by raw path bytes
  -> retain exact mode/type/OID/path tuple set
```

inspection script SHA-256为`d434d25b0f6fbb2d6105142c590a20c7cd4a83a6694608981e3ec93f86318928`。它只使用Python
stdlib与Git CLI，不导入`veritrail_review`、DUT projector、SourceSnapshot document builder或DUT normalization。观察得到：

| 项目 | 观察 |
| --- | ---: |
| terminal entries | 4682 |
| regular blobs | 3422 |
| executable blobs | 1258 |
| symlink blobs | 1 |
| gitlinks | 1 |
| directory entries in output | 0 |
| duplicate paths | 0 |

raw `ls-tree` SHA-256为`545f7ec8186243915d027c2bcfe7b3991ccfc076df90d982bce2b419fad94a61`，与doc484保留的
materialization witness相同；本轮独立生成的sorted record JSON SHA-256为
`7cb0da80a7bd4a7df8532982c6cb49f46519de53c5df0d3ebbc7f40c748bb7c3`。这些仍只是independence audit输入，
不是qualified expected answer。

## 5. Case source version不等于runtime toolchain version

Case source identity使用Git项目的`v2.52.0` tag；本机实际执行工具是：

```text
git version 2.56.1.windows.1
C:\Program Files\Git\cmd\git.exe
SHA-256 177bc8a9af84fa3a400c694c975fda731d048279c074e1a93947ce8b067ebb48
```

候选runtime source anchor绑定`git-for-windows/git`的tag object
`1aa7addf6df78c5f63b7917c99d634c945232142`与peeled commit
`7bda9d349370004e1aec464249d784d18e58c001`。该source中`cmd_ls_tree -> repo_parse_tree_indirect -> read_tree ->
read_tree_at -> tree_entry -> show_tree_default`与`cmd_cat_file -> odb_read_object[_info]`路径可被exact blob复核。

版本文本、source tag与binary SHA是provenance，不构成source-to-binary build attestation。本轮明确保留：

```text
SOURCE_TO_BINARY_ATTESTATION_NOT_ESTABLISHED
```

后继Oracle execution必须绑定实际executable/version/hash，不能把case tag版本冒充runtime工具版本，也不能把source tag冒充已认证的
本地binary build。

## 6. claim-specific independence map

| 类别 | 本轮精确结论 |
| --- | --- |
| independent evidence roots | Git for Windows `ls-tree/read_tree/tree_entry`实现、NUL record parser、raw output bytes |
| shared trusted roots | exact Git object graph、Git object format语义、R1冻结合同、Case scope、实际Git executable/ODB |
| shared implementation | 同一Git executable的object database读取与对象解压/校验下层；同一exact repository object store |
| non-shared critical path | DUT Python `_parse_tree/_walk_tree`与kind projection；reference的Git C tree traversal与`ls-tree` record projection |
| common-mode surface | Git executable/ODB共同错误、错误root coordinate、共享mode语义前提、reference parser错误、错误地把runtime版本与case版本绑定 |
| unresolved assumptions | source-to-binary attestation未建立；critical falsifiers尚未执行；reference evidence removal/UNKNOWN传播尚未攻击 |

当前结论是：该路径对“DUT Python terminal projector共同遗漏”具有有界因果分离，足以进入下一独立资格链中的Oracle falsifier
qualification；它不对Git executable/ODB可信根自身提供独立裁决，也不证明reference answer正确。

## 7. 后继falsifier义务

任何后继Oracle资格至少必须证明candidate path能够识别：

```text
OBLIGATION_OMISSION
OBLIGATION_DUPLICATION
CROSS_SUBJECT_CONTAMINATION
DUT_PROJECTOR_REUSE
SHARED_NORMALIZATION_DEFECT
REQUIRED_EVIDENCE_REMOVAL
UNKNOWN_TO_COMPLETE
DENOMINATOR_SHRINKAGE
```

并至少对唯一symlink、唯一gitlink、一个regular、一个executable、一个directory误入、一个path/mode/type/OID drift与一个重复记录建立
critical mutation。设施崩溃、未加载mutant、目标未触达或性质未exercise，都不能冒充Oracle检出。

这些是后继资格义务，不是本轮已完成结果。本轮不创建public Oracle Schema、ExpectedKnowledgeContract、Fault Model、corpus或harness。

## 8. Authority ceiling与failure identity

本轮最多允许：

```text
BOUNDED_CAUSAL_INDEPENDENCE_PATH_IDENTIFIED
REFERENCE_PATH_ADMITTED_FOR_FALSIFIER_QUALIFICATION
```

明确不允许：

```text
ORACLE_QUALIFIED
EXPECTED_UNIVERSE_QUALIFIED
CLAIM_TRUE / CLAIM_FALSE
DUT_CONFORMS / DUT_BREACH
COVERAGE_DENOMINATOR_D_OR_FULFILLED_SET_E
POST_R1_COUNTEREXAMPLE_BASELINE_FROZEN
```

case、Oracle、DUT、harness、environment与proof-facility failure继续分层；lower trigger不确定时保持`UNKNOWN`。若后继只能通过复用
DUT关键projector得到expected universe，本路径立即归为`ORACLE_UNQUALIFIED`，不得运行DUT裁决。

## 9. 保留的setup observations

本轮第一次PowerShell哈希汇总把`foreach {}`直接接到pipe，解析阶段报`An empty pipe element is not allowed`；它发生在任何目标
读取或写入前，effect为`NONE / PROOF_FACILITY_SETUP_ERROR_RETAINED`。后继使用显式数组后成功，不覆盖原失败。

`apply_patch`首次仍以聊天原worktree为root，两个新文件因此短暂落在已完成的correction worktree。该错误在任何提交前被发现；
文件通过patch移入当前独立worktree，旧worktree恢复clean。该事实归为`PROOF_FACILITY_WORKTREE_ROOT_OBSERVATION / EFFECT_NONE`，
不归为产品失败。

首次全量local qualification helper还使用了从缩略笔记重建的upstream SHA-256 expected values；第一项doc292就与
exact-main实际字节不一致，helper在产生upstream-preservation结论前终止。后继改为直接对construction exact base执行
`git diff --exit-code`，并单独报告当前字节哈希。原失败保留为`PROOF_FACILITY_EXPECTED_DIGEST_INPUT_ERROR / EFFECT_NONE`，
后继PASS不把它改写成未发生。

第二轮local qualification在projection marker count上终止：README已用自然语言说明candidate，但没有显式的完整
`...CANDIDATE_NOT_QUALIFIED_NOT_FROZEN` marker，因此只观察到4个而不是预注册的5个projection files。这是本地candidate
publication gap；README只补充了同一已有状态，没有升级authority。原FAIL保留为
`LOCAL_PROJECTION_MARKER_MISSING_BEFORE_COMMIT / CORRECTED_WITHIN_CANDIDATE`。

复跑materialization/source-capture时，`ls-tree`观察已再次PASS；后续source-capture helper却把导出目录`git-v2.52.0`
错当成Git repository，因此在首个`rev-parse <commit>:builtin/ls-tree.c`以exit 128停止。它未形成source-capture PASS，也不改变
已完成的materialization observation。原调用保留为`PROOF_FACILITY_WRONG_SOURCE_REPOSITORY_PATH / EFFECT_NONE`；后续必须使用
同一exact `git-case` repository取得自己的capture结果。

最终local汇总helper的首次调用把`foreach ($m in [regex]::Matches(...))`压缩成了缺少`in`后空格的写法；
PowerShell在整段脚本解析阶段报`Missing 'in' after variable in foreach loop`，因此所有核账子项都没有执行。该失败保留为
`PROOF_FACILITY_FOREACH_TOKENIZATION_PARSE_ERROR / EFFECT_NONE`；修正语法后必须重新运行完整helper，不得继承部分结论。
首次补记该失败时，patch又因上下文中“后续/后继”不一致在verification阶段被拒绝，没有写入任何文件；该事实保留为
`PROOF_FACILITY_PATCH_CONTEXT_MISMATCH / EFFECT_NONE`。

本轮还观察到case source tag `v2.52.0`与runtime Git `2.56.1.windows.1`不同。该差异不是case失败或DUT失败，而是本audit必须显式
保存的toolchain provenance boundary。

## 10. 当前stop lines

在本candidate自己的全部最后门闭合以前，只允许：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_7_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
```

并继续保持：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_FROZEN
CASE_GIT_2520_ROOT_TERMINAL_INVENTORY_001_QUALIFIED_FOR_BOUNDED_CLAIM_TEST
POST_R1_UNIVERSAL_CLAIM_TRUTH_QUALIFICATION_NOT_ESTABLISHED
POST_R1_ORACLE_QUALIFICATION_NOT_ESTABLISHED
POST_R1_ORACLE_FALSIFIER_SUITE_NOT_STARTED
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

## 11. 允许diff与完整资格链

本candidate只允许：

```text
README.md
AGENTS.md
docs/488-post-r1-first-claim-specific-oracle-independence-audit-candidate.md
docs/post-r1-oracle-independence-audit-0.1.json
docs/project-state.md
docs/milestones.md
```

必须通过local exact-scope、JSON parse/shape、case/claim/source/runtime exact identity、independence map、shared-root disclosure、authority
ceiling、stop lines、UTF-8/LF/Markdown/link、upstream-byte preservation、global/local hygiene与primary audit continuity，再建立single-purpose
PR。之后仍须依次闭合original PR attempt、protected exact-head merge、新exact-main Public CI与Browser Smoke、fresh anonymous
installed-product readback、independent reconciliation、finite closeout与post-closeout integrity。

全部成立后，外部资格证据才可使：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_ORACLE_INDEPENDENCE_AUDIT_0_1_FROZEN
ORACLE_PATH_GIT2520_LS_TREE_001_ADMITTED_FOR_FALSIFIER_QUALIFICATION
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_7_FROZEN_CURRENT
```

生效。随后必须返回fresh CONTROL LOOP；不得在同一资格链中顺带实现Oracle、falsifier suite、D/E、FulfillmentRule、Fault Model、corpus、
harness或DUT攻击，接入外部组件，启动正式global review、Capability Assembly、Action Layer或R2–R6。
