# Post-R1 external source material inventory 0.1 candidate

日期：2026-11-30

> 当前状态：`POST_R1_EXTERNAL_SOURCE_MATERIAL_INVENTORY_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_EXTERNAL_SOURCE_MATERIAL_INVENTORY_0_1_FROZEN`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_3_FROZEN_CURRENT`。
>
> 构造基线：`main@698cfb9d1ff6345a4b9e6670e6fbde591d6815de`，tree
> `3ea9c5230c387dd9f366d4b0034db2961897661b`。
>
> 影响：`L0_DOCUMENTATION / EXTERNAL_SOURCE_MATERIAL_INVENTORY_ONLY`。本文和配套JSON只固定公开材料的exact source、
> raw-byte digest与许可边界；不写expected，不创建CaseDefinition、Claim Inventory、Oracle、D/E、Fault Model、corpus、harness、
> Provider或public Review，不执行DUT，不接入外部工具，不修改R1/Core/runtime，也不启动R2–R6。

## 1. fresh CONTROL LOOP进入点

PR #545已经把[文档481](481-post-r1-coverage-denominator-binding-correction-contract.md)从：

```text
base                 = cb76e10b0e96d460c8513fe04228bc455966cc59
head                 = c49cbfd77a1a896793c3f608b81b12bbf0bc8969
protected merge      = 698cfb9d1ff6345a4b9e6670e6fbde591d6815de
merge tree           = 3ea9c5230c387dd9f366d4b0034db2961897661b
candidate commits    = 1
candidate files      = 5
```

精确合入。original Public CI `46387992189`、new exact-main Public CI `46396263597`与Browser Smoke
`46396263617`均为attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。fresh installed-product readback、independent
reconciliation、192-artifact finite closeout与post-closeout integrity全部闭合；后三项SHA-256分别为：

```text
8336abe8ffadb0bc7da7096d526f0eeecc583f41a2c6135649247874ce85bb46
a31c6e1d69140e982f7e7ab48f77563a9d9f657735ab083d1f5b847839dfe191
6b8564bf0dcddcb4bf4d1126bfb9a8a600f028c31905df8a9269b807af0a831b
```

因此以下事实已成立：

```text
R1_0_1_TERMINAL_CLOSED
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN
POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_2_FROZEN_CURRENT
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE
```

fresh CONTROL LOOP重读exact main、保留证据、open PR与当前stop lines，没有发现新的R1产品反例、未归层语义施工或与本轮重叠的
active PR。下一最小合法seam来自[文档292](292-post-r1-external-counterexample-benchmark-and-oracle-qualification-plan.md)§10第1步：

> 枚举公开事故、工具限制、论文、规范与工程错题；只记录exact source，不先写expected。

因此本轮不预设Corpus、Fault Model、Oracle或harness，只建立可复核的外部材料清单。

## 2. 对象与authority ceiling

本轮对象是[机器可读inventory](post-r1-external-source-material-inventory-0.1.json)，每个entry只拥有：

```text
upstream repository
exact commit
annotated tag object / peeled commit（若适用）
selected path
Git blob/tree identity
public raw-byte length与SHA-256（文件材料）
exact license material
material role
```

它不拥有：

```text
expected outcome
claim correctness
case applicability
ground truth
Oracle independence / qualification
CoverageObligation / D / E / FulfillmentRule
R1 product Verdict
external component integration authority
```

上游名望、维护者身份、工具流行度或“来自大厂”都不增加authority。branch/tag标签只作locator；identity始终落在exact commit与
selected immutable bytes/tree上。

本inventory是围绕当前R1私有链的有界初始材料集，`completeness_claim = NONE`。后继发现的新事故、规范、论文或工程错题可以按
自己的exact source identity另行进入后继inventory；0.1 `FROZEN`只冻结已选材料的坐标与边界，不宣称外部材料宇宙已经穷尽。

## 3. 入选材料

| source | exact coordinate | bounded material surface | license boundary | 当前身份 |
| --- | --- | --- | --- | --- |
| CPython 3.10.21 | tag object `1165e614…` / commit `3a19c2f…` | AST、import语句/系统文档与upstream AST tests | exact `LICENSE` blob | language/upstream material only |
| Git 2.52.0 | tag object `8273149…` / commit `9a2fb14…` | tree enumeration、object read与object/tree user manual | exact `COPYING` blob | source-control material only |
| CodeQL Python extractor | commit `46b68fc…` | extractor pipeline说明与tests tree | root MIT + extractor PSF notice | independent implementation material only |
| Pyright | commit `2981f9f…` | import resolution说明、resolver与parser源码 | exact `LICENSE.txt` blob | independent implementation material only |

四组材料与每个文件的完整commit、blob、bytes和SHA-256位于配套JSON；该候选JSON的SHA-256为
`8aa220d9bb60d16c693ba2817b65d682b84fdb55ae1193bc95183c367e790c9e`。仓库不复制上游源码正文，只保存公开坐标与摘要。

## 4. 为什么是这四组，而不是expected

- CPython材料与R1首个Python 3.10 Profile的语法、AST、import form和UTF-8 byte-offset观察面直接相邻；它仍不自动成为某项
  claim的ground truth。
- Git材料与SourceSnapshot使用的tree/object plumbing相邻；它不证明R1的snapshot实现正确，也不决定未来case expected。
- CodeQL与Pyright提供不同实现路线的候选比较材料；二者都不能因“独立工具”或“大厂来源”取得Oracle资格，更不能多数投票。
- 当前清单不从材料内容推导claim，也不选择哪些差异是bug、允许差异或不适用。那些决定属于后继独立资格步骤。

## 5. 未纳入的本地线索

用户提供的本地C/SQLite工程包可以作为未来跨语言/系统级思路线索，但本轮没有观察到显式许可，且R1 0.1 Profile只支持
Python 3.10结构语义。因此它不进入本inventory；仓库不复制其私有字节、绝对路径或测试结果。`NOT_ADMITTED`不表示材料错误，
只表示当前authority与许可条件不足。

## 6. 资格不变量

本inventory候选必须同时满足：

1. 每个source entry绑定exact repository与exact commit；moving label不能单独作为identity；
2. 每个文件材料的Git blob、公开raw-byte length与SHA-256可独立复算；tree材料绑定exact Git tree；
3. 每组材料绑定exact license bytes；缺license、坐标漂移或bytes不一致时不得静默续期；
4. JSON中不存在`expected`、`verdict`、`case_passed`、`oracle_qualified`或coverage分母/分子字段；
5. 配套文档不得把material role改写成truth、ground truth、claim或Oracle authority；
6. `completeness_claim`必须保持`NONE`；冻结selected set不得冒充外部材料穷尽；
7. 未纳入材料继续保持未纳入，不得因本地存在或测试全绿被暗中视为qualified source；
8. doc479/doc480/doc481、runtime、tests、fixtures、Schema、workflow、Provider、Collector与Core保持base bytes；
9. primary `audit.json` SHA-256保持
   `4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

## 7. 保留的setup failure

本轮首次GitHub Contents API命令因PowerShell变量插值错误对四个source均返回HTTP 404；下一次orchestrator构造又在调用前触发
JavaScript `ReferenceError`；首次PowerShell `git rev-parse HEAD^{tree}`也被错误解析。它们分别是capture-command、orchestration与
shell-quoting setup failure，不是上游source absence、Git identity或产品失败。后继成功复算不覆盖这些原identity。

managed worktree首次侧栏注册又因本聊天已达到100个attachment identity失败；checkout本身成功。60个过期活动worktree/旧PR
链接随后被解除，checkout与GitHub PR没有删除；39个archived recoverable snapshot保留。新worktree在41个attachment identity下
成功挂载。这个cleanup不删除任何R1证据或项目文件，也不构成inventory资格。

## 8. 当前stop lines

在本候选自己的全部最后门闭合以前，只允许：

```text
POST_R1_EXTERNAL_SOURCE_MATERIAL_INVENTORY_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_3_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
```

并继续保持：

```text
POST_R1_CLAIM_INVENTORY_NOT_STARTED
POST_R1_CASE_QUALIFICATION_NOT_STARTED
POST_R1_ORACLE_INDEPENDENCE_AUDIT_NOT_STARTED
POST_R1_ORACLE_FALSIFIER_SUITE_NOT_STARTED
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_CORPUS_NOT_STARTED
POST_R1_HARNESS_NOT_STARTED
POST_R1_ADVERSARIAL_EXECUTION_NOT_STARTED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

## 9. 允许diff与完整资格链

本candidate只允许：

```text
README.md
AGENTS.md
docs/482-post-r1-external-source-material-inventory-candidate.md
docs/post-r1-external-source-material-inventory-0.1.json
docs/project-state.md
docs/milestones.md
```

必须通过local exact-scope、JSON parse/schema shape、UTF-8/LF/Markdown/link、source-coordinate/raw-byte/license复算、global/local hygiene、
primary audit continuity与base-byte preservation，再建立single-purpose PR。之后仍须依次闭合original PR attempt、protected exact-head
merge、新exact-main Public CI与Browser Smoke、fresh anonymous installed-product readback、independent reconciliation、finite closeout与
post-closeout integrity。

全部成立后，外部资格证据才可使：

```text
POST_R1_EXTERNAL_SOURCE_MATERIAL_INVENTORY_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_3_FROZEN_CURRENT
```

生效。随后必须返回fresh CONTROL LOOP，重新判断最小合法seam；不得在同一资格链中顺带创建Claim Inventory、case、Oracle、D/E、
corpus或harness，执行攻击，接入CodeQL/Pyright或其他外部组件，启动public Review、全项目human+AI复核或R2–R6。
