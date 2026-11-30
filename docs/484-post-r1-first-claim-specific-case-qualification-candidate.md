# Post-R1首个claim-specific Case Qualification 0.1 candidate

日期：2026-12-01

> 当前状态：`POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_FROZEN`、
> `CASE_GIT_2520_ROOT_TERMINAL_INVENTORY_001_QUALIFIED_FOR_BOUNDED_CLAIM_TEST`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_5_FROZEN_CURRENT`。
>
> 构造基线：`main@0cfe1107d62f3e538d8e2bd514d436a98bcf6c00`，tree
> `5e964adc1c58e06633e9339fc294a5f31e37b628`。
>
> 影响：`L0_DOCUMENTATION / ONE_BOUNDED_CASE_CLAIM_PAIR_ONLY`。本文与配套JSON只资格化一个具体Case对一个具体Claim的
> 有限检验能力；不证明Claim普遍正确，不授予Oracle authority，不创建正式CoverageObligation、D/E、FulfillmentRule、Fault
> Model、corpus或harness，不执行adversarial DUT attack，不接入外部组件，不修改R1/Core/runtime，也不启动正式human+AI全项目
> 复核、public Review或R2–R6。

## 1. fresh CONTROL LOOP进入点

PR #547已经把[文档483](483-post-r1-claim-inventory-candidate.md)与
[机器可读Claim Inventory](post-r1-claim-inventory-0.1.json)从
`base=7e6cb22f70e9098b8f156fd71534dc4e040b4119`、
`head=f2887c966e3d38a8bb1a3918249d4224da9a7198`精确合入本构造基线。PR只含1 commit / 6 files。

original Public CI `46449553554`、exact-main Public CI `46461584759`与Browser Smoke `46461584958`均attempt 1 SUCCESS
（15/15、15/15、1/1），没有rerun。fresh README/project-state/doc483 Render与README/AGENTS/doc483/Claim JSON/
project-state/milestones raw observations各有唯一qualifying PASS；independent reconciliation、81-artifact finite closeout与
post-closeout integrity SHA-256分别为：

```text
9f1b2c928a7646e812c6ef63e3f8038e411cd4d87860a75ff986dab65bdb4ed2
114aed659811723e3fc269fccb3945cfc4ecfa0548011eca6e27250b5e043dff
c8bb579070cb9a7b4c9d67d675009325d3f105717411220e85f32a3f3ffe50f8
```

因此`POST_R1_CLAIM_INVENTORY_0_1_FROZEN / R1_PROJECT_STATE_PUBLIC_PROJECTION_1_4_FROZEN_CURRENT`已经生效；
Claim Inventory仍只是一份候选主张索引，不证明Claim truth、case、Oracle或coverage。

fresh CONTROL LOOP重新读取exact main、工作法、doc292、doc479、doc481、doc483、外部材料、九项当前候选Claim、公开PR与stop
lines，没有发现新的R1产品反例、未归层语义施工或重叠active PR。当前最小合法seam是[文档292](292-post-r1-external-counterexample-benchmark-and-oracle-qualification-plan.md)
§3的claim-specific Case Qualification：

\[
\operatorname{QualifyCase}(X,K)
\]

不是先给Claim签发普遍正确证书。

## 2. 九项Claim不等于九个Case

Claim Inventory当前有9项`CANDIDATE_IN_SCOPE`与1项本轮排除的`BENEFIT`。这不产生九个机械任务：

```text
one Case   -> may test bounded properties of multiple Claims
one Claim  -> may need multiple independent Cases
each (X,K) -> must independently bind proof and non-proof boundaries
```

本轮只选择1个`(X,K)`配对。未选择的8项当前Claim没有被否定、降级或资格化；后继Case总数也没有预先承诺。首案完整闭合后必须
返回fresh CONTROL LOOP，再按新事实决定是否、何时以及选择哪一组后继配对。

## 3. 首个X/K选择

本轮选择：

```text
X = CASE-GIT-2520-ROOT-TERMINAL-INVENTORY-001
K = INTEGRITY-SNAPSHOT-INVENTORY-001
```

选择理由是：

1. source world由公开、不可变、可复核的Git对象坐标确定；
2. exact root tree可以直接提供递归terminal universe的原始材料；
3. case同时包含regular、executable、symlink与gitlink四种R1已知terminal kind，能检验“下游不支持也不得从inventory消失”；
4. case proof scope可以明确收窄，不需要先发明通用Case framework；
5. terminal universe遗漏、重复、mode/type/path/OID漂移或按成功parse文件自选分母都具有明确反例价值。

这不是因为Git是大型项目就自动取得资格，也不是把`git ls-tree`输出授予Oracle authority。

配套[机器可读Case Qualification record](post-r1-case-qualification-0.1.json)的SHA-256为：

```text
e519ffb72948a046a9bf1abf7c725d7157c5981e326994901d1406bc233ce706
```

## 4. Case exact identity

Case语义身份固定为：

| 字段 | exact值 |
| --- | --- |
| repository | `https://github.com/git/git.git` |
| annotated tag | `v2.52.0` |
| tag object | `8273149fa7c8cbc30474b3d0028b62e2a474e152` |
| peeled commit | `9a2fb147f2c61d0cab52c883e7e26f5b7948e3ed` |
| commit authored time | `2025-11-17T07:35:33-08:00` |
| root tree | `94f1ac8de654644ceff7b83c48619d420e6d37b6` |
| object format | `sha1` |
| analysis root | repository root |
| license bytes | `COPYING` blob `536e55524db72bd2acf175208aef4f3dfc148d42`，SHA-256 `5b2198d1…ab32e` |

该record还绑定doc482已经冻结的三个Git材料：
`git-ls-tree.adoc`、`git-cat-file.adoc`与`user-manual.adoc`的exact blob和raw-byte SHA-256。它们说明tree listing的
mode/type/object/path形状、object读取面与递归tree/submodule模型；具体case universe仍由绑定的exact object graph决定。

## 5. Claim K与authority owner

`INTEGRITY-SNAPSHOT-INVENTORY-001`的冻结候选语义是：

> A qualified SourceSnapshot terminal inventory must preserve the complete terminal entry universe of the exact selected Git tree,
> including entries unsupported by later parsers.

Profile是`R1_SOURCE_SNAPSHOT_EXACT_GIT_OBJECT_DATABASE`，authority owner是`SOURCE_SNAPSHOT_PROVIDER`。项目绑定来自base
commit上的`docs/127-r1-source-snapshot-runtime-contract.md` blob
`3c8f855017609b71fe3dd837d958c10c212181e5`与`docs/120-r1-schema-and-canonical-identity-contract.md` blob
`aa4f987c1e1725bb63facf3bbf5ff05980d57b10`。

本轮Case Qualification owner只判断X有没有资格检验K的有限表面，不替SourceSnapshot Provider生产事实，不替Core裁决，也不替人类
Seal authority扩大任务目标。

## 6. source materialization witness

fresh partial object fetch只取得exact commit/tree所需对象；独立Python raw tree parser递归解析Git tree bytes，并与
`git ls-tree -r -z --full-tree`逐record比较。观察得到：

| 项目 | 观察 |
| --- | ---: |
| unique tree objects | 218 |
| terminal entries | 4682 |
| regular blobs | 3422 |
| executable blobs | 1258 |
| symlink blobs | 1 |
| gitlinks | 1 |
| unknown terminal modes | 0 |

canonical terminal record SHA-256为
`ea714a81decfa212aed24da480dae114a53b931ec9ab8a7c2c50c8ec647ef431`；raw `ls-tree` SHA-256为
`545f7ec8186243915d027c2bcfe7b3991ccfc076df90d982bce2b419fad94a61`。materialization observation与inspection script
SHA-256分别为：

```text
7db593a4150c6501144113cacf0f8a32425621aa2a3dfbbe2a7aba0982d898e9
dc4c791c8b7878f259f5cabe4fdb0c54434c9bf9c2da5d9a2be98932e38ed0da
```

这些只证明case source material可以按当前方法复现，并支持选择首案。自写parser与Git CLI共享exact Git object root；二者一致不是
claim truth、Oracle independence或DUT PASS。

## 7. 有限support envelope

本Case有资格在未来独立资格链中检验：

- exact 4682项terminal record集合是否逐项保持path、mode、object type与object ID；
- directory是否被正确排除出terminal inventory；
- regular、executable、symlink与gitlink四种实际出现的known kind是否全部保留；
- symlink/gitlink是否因后继parser不处理而被错误过滤；
- denominator是否来自exact tree，而不是成功parse的文件子集。

本Case可能在未来合格执行中击穿：entry omission/duplication、path/mode/type/OID drift、directory误入terminal、symlink/gitlink
丢失，以及按成功解析结果自选输入universe。

本Case不能支持：

- `INTEGRITY-SNAPSHOT-INVENTORY-001`在所有Git仓库、Profile与环境中的普遍正确性；
- unknown/other terminal mode，因为本tree没有观察到它；
- malformed/corrupt tree、partial clone/missing object、SHA-256 object format；
- resource exhaustion、interruption与所有Git path edge cases；
- `INTEGRITY-STAGE-KNOWLEDGE-001`或其他8项当前Claim；
- 任何业务收益、public Review产品或R2–R6结论。

## 8. Case到obligation的翻译仍只是候选映射

本轮只保留两项future-test mapping：

1. exact terminal record set equality；
2. 四种实际known terminal kind不被下游filter。

它们不是正式CoverageObligation。本文不创建`ApplicableCoverageObligations D`、`QualifiedExerciseEvidence E`、
`FulfillmentRule`、Corpus membership或coverage数字。后继若取得施工权，仍须按doc481在adversarial execution前独立资格化D，并按
sealed FulfillmentRule构造E；case数量、claim数量和materialization records数量都不能冒充分母。

## 9. Ground truth、Oracle与共享根

本轮分层如下：

| 主体 | 当前拥有 | 当前不拥有 |
| --- | --- | --- |
| exact Git object graph | case source bytes与object identity | R1 Claim truth、Oracle或Verdict |
| Git公开文档 | tree/object语义参照 | DUT-specific expected universe |
| materialization witness | 当前case source可复现性与选择输入 | 独立Oracle资格 |
| human Seal authority | case purpose、claim target与proof scope | 改写实际观察事实 |
| Case Qualification owner | X对K的有限检验能力 | 通用Claim证书、Oracle、D/E或DUT Verdict |

仍未证明的假设包括：后继Oracle能在不复用DUT projector的前提下独立推导expected terminal universe；未来DUT execution能绑定同一
exact tree而不发生world drift；本Case对未来execution Profile仍适用。这些缺口不能被本轮materialization agreement吞掉。

## 10. 预注册falsifiers与failure identity

至少以下世界会否定或收窄Case资格：

| falsifier | 预期分类 |
| --- | --- |
| tag/commit/root tree/object format/analysis root任一不匹配 | `CASE_UNQUALIFIED` |
| exact object graph不能复现声明的terminal set或kind counts | `CASE_UNQUALIFIED` |
| case material不能实际检验冻结Claim表面 | `CASE_UNQUALIFIED` |
| 把本Case结果外推为普遍Claim、unknown-mode或其他Claim结论 | `QUALIFICATION_BREACH` |
| 把custom parser与Git CLI agreement冒充独立Oracle | `ORACLE_UNQUALIFIED` |
| 把1个Case或9项Claim当CoverageDenominator | `DENOMINATOR_UNQUALIFIED` |

case、Oracle、DUT、harness与environment failure必须分层保存；lower trigger不能确定时保持`UNKNOWN`。当前没有执行DUT，因此本文不得
产生`CONFORMS`、`BREACH`、Core Verdict或产品PASS。

## 11. Claim Qualification与Case Qualification的关系

doc483同时保留`POST_R1_CLAIM_QUALIFICATION_NOT_STARTED`与`POST_R1_CASE_QUALIFICATION_NOT_STARTED`，而doc292的顺序是
Claim Inventory后进入Case Qualification。这里不额外发明一个“脱离Case证明Claim普遍正确”的阶段。

本轮定义：

```text
QualifyCase(X,K)
    -> case-specific bounded support envelope for K
    != universal truth certificate for K
```

因此完整资格链闭合后，只能说一个X/K配对取得有限Case资格；universal/general Claim truth仍是`NOT_ESTABLISHED`。其余配对继续
未开始。以后若需要对Claim整体建立更强状态，必须由多个有限Case、独立Oracle与明确aggregation rule另行取得资格，不能从本轮
自动继承。

## 12. 保留的setup observations

本轮首个PowerShell `gh api --jq`组合因引号与pipe解析把`mktree`当成cmdlet，在API执行前失败；第一次递归tree API URL又把
`$treeSha?recursive`错误解析为变量名并得到404，修正为`${treeSha}?recursive=1`后才成功。一次JavaScript orchestration还在命令执行前
因PowerShell反引号进入template literal而SyntaxError。恢复施工后，promisor bare repository未保存tag object，且一次诊断性
`git cat-file tag`未按命令注入代理，网络取object失败。

这些分别是shell quoting、URL interpolation、orchestration与diagnostic network setup observation，effect均为`NONE`；后继成功不
覆盖原identity，也不得解释为source、case或产品失败。

local validation attempt 1在四格都把`git status`整段输出作`strip()`，从而只破坏首行leading status space并假报exact-scope
failure；attempt 2修正该解析后，四格又因验证脚本中的中文断言字面量经过Windows代码页变成replacement characters而假报正文
缺标记。两次都在proof-facility assertion层停止，分别保留为
`VALIDATION_STATUS_PREFIX_PARSING_SETUP_ERROR / EFFECT_NONE`与
`VALIDATION_SOURCE_LITERAL_ENCODING_SETUP_ERROR / EFFECT_NONE`。

最终验证器只使用ASCII状态标记，并把六个changed files的SHA-256纳入报告。Python 3.10/3.13 × normal/`-O`四格各完成271项
检查：exact six-file scope、JSON/Claim/source binding、source material reproduction、bounded support/non-support、candidate
translation non-creation、UTF-8/LF、primary audit continuity与4682项terminal universe均PASS。global/local hygiene在同一四格下
8/8 PASS；自动门禁不冒充worktree、外部evidence或`LOCAL_DORMANT`人工裁决。

## 13. 当前stop lines

在本候选自己的全部最后门闭合以前，只允许：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_5_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
```

并继续保持：

```text
POST_R1_CLAIM_INVENTORY_0_1_FROZEN
POST_R1_UNIVERSAL_CLAIM_TRUTH_QUALIFICATION_NOT_ESTABLISHED
POST_R1_ADDITIONAL_CASE_QUALIFICATIONS_NOT_PRECOMMITTED
POST_R1_ORACLE_INDEPENDENCE_AUDIT_NOT_STARTED
POST_R1_ORACLE_FALSIFIER_SUITE_NOT_STARTED
POST_R1_COVERAGE_OBLIGATION_CONSTRUCTION_NOT_STARTED
POST_R1_COVERAGE_DENOMINATOR_CONSTRUCTION_NOT_STARTED
POST_R1_FULFILLMENT_RULE_CONSTRUCTION_NOT_STARTED
POST_R1_FAULT_MODEL_NOT_STARTED
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_CORPUS_NOT_STARTED
POST_R1_HARNESS_NOT_STARTED
POST_R1_ADVERSARIAL_EXECUTION_NOT_STARTED
INDUSTRIAL_CAPABILITY_RECONNAISSANCE_READ_ONLY_COMPLETED_SEPARATE_AUTHORITY_LINE
INDUSTRIAL_COUNTEREXAMPLE_LEADS_UNQUALIFIED_NOT_ADMITTED_NO_R1_BREACH_ESTABLISHED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
R2_R6_NOT_STARTED
```

## 14. 允许diff与完整资格链

本candidate只允许：

```text
README.md
AGENTS.md
docs/484-post-r1-first-claim-specific-case-qualification-candidate.md
docs/post-r1-case-qualification-0.1.json
docs/project-state.md
docs/milestones.md
```

必须通过local exact-scope、JSON parse/shape、case/claim exact identity、source material reproduction、bounded support/non-support、
candidate translation non-creation、authority ceiling、UTF-8/LF/Markdown/link、base-byte preservation、global/local hygiene与primary
audit continuity，再建立single-purpose PR。之后仍须依次闭合original PR attempt、protected exact-head merge、新exact-main Public CI与
Browser Smoke、fresh anonymous installed-product readback、independent reconciliation、finite closeout与post-closeout integrity。

全部成立后，外部资格证据才可使：

```text
POST_R1_FIRST_CLAIM_SPECIFIC_CASE_QUALIFICATION_0_1_FROZEN
CASE_GIT_2520_ROOT_TERMINAL_INVENTORY_001_QUALIFIED_FOR_BOUNDED_CLAIM_TEST
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_5_FROZEN_CURRENT
```

生效。随后必须返回fresh CONTROL LOOP，重新判断最小合法seam；不得预设后继Case数量，不得在同一资格链中顺带建立Oracle、D/E、
FulfillmentRule、Fault Model、corpus或harness，执行DUT攻击、接入外部组件、启动public Review、正式全项目复核或R2–R6。
