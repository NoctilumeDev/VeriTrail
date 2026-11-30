# Post-R1 Claim Inventory 0.1 candidate

日期：2026-11-30

> 当前状态：`POST_R1_CLAIM_INVENTORY_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`POST_R1_CLAIM_INVENTORY_0_1_FROZEN`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_4_FROZEN_CURRENT`。
>
> 构造基线：`main@7e6cb22f70e9098b8f156fd71534dc4e040b4119`，tree
> `dd087e9606884a801e1b8c906e3a23342ef724fc`。
>
> 影响：`L0_DOCUMENTATION / BOUNDED_CLAIM_INDEX_ONLY`。本文与配套JSON只建立可追溯的候选主张索引；不证明主张
> 正确或完整，不创建CaseDefinition、Oracle、CoverageObligation、D/E、FulfillmentRule、Fault Model、corpus、harness或
> adapter，不执行攻击，不接入外部组件，不修改R1/Core/runtime，也不启动正式human+AI全项目复核或R2–R6。

## 1. fresh CONTROL LOOP进入点

PR #546已经把[外部材料清单候选](482-post-r1-external-source-material-inventory-candidate.md)从：

```text
base                 = 698cfb9d1ff6345a4b9e6670e6fbde591d6815de
head                 = a5f97c98efd5262f111ce1fa9101cbc7b4b4e04e
protected merge      = 7e6cb22f70e9098b8f156fd71534dc4e040b4119
merge tree           = dd087e9606884a801e1b8c906e3a23342ef724fc
candidate commits    = 1
candidate files      = 6
```

精确合入。original Public CI `46414940469`、new exact-main Public CI `46424608148`与Browser Smoke
`46424607973`均为attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。README、project-state、doc482、inventory、AGENTS与
milestones的fresh raw/API/exact-git readback全部PASS；README、project-state与doc482的installed-product Render各有唯一
qualifying PASS。README前三次formal因GitHub exact-page HTTP 503得到`PARTIAL / UNKNOWN`，原identity继续保留；attempt 4才是
唯一qualifying PASS。

independent reconciliation attempt 1的proof-facility字段错误继续保留，attempt 2 PASS；其SHA-256、97-artifact finite closeout与
post-closeout integrity SHA-256分别为：

```text
ea293567fff9923c135fe15752d3d6fbd2fdf0c24c7014ca91141b115914f01c
6f5a5fe4b4a9ea6af98d82ca1f79ca206fcf04e575d10f509f57697a32f15e33
87586f8579216283d1982774b0f46ac263871a878d130ddddac9349ab49ec59d
```

因此以下事实已经成立：

```text
R1_0_1_TERMINAL_CLOSED
POST_R1_COUNTEREXAMPLE_QUALIFICATION_CONTRACT_0_1_FROZEN
POST_R1_COVERAGE_DENOMINATOR_BINDING_CORRECTION_0_1_FROZEN
POST_R1_EXTERNAL_SOURCE_MATERIAL_INVENTORY_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_3_FROZEN_CURRENT
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE
```

fresh CONTROL LOOP重读exact main、工作法、保留证据、source inventory、当前open PR和stop lines，没有发现新的R1产品反例、
未归层语义施工或与本轮重叠的active PR。按[文档292](292-post-r1-external-counterexample-benchmark-and-oracle-qualification-plan.md)
§10，当前最小合法seam是从已冻结材料提出候选Claim Inventory；这不授权跳到case expected、Oracle、D/E或攻击执行。

## 2. Claim Inventory是什么

配套[机器可读清单](post-r1-claim-inventory-0.1.json)的SHA-256为：

```text
5c21d85c96e24bacf1e943db5c12941f391c644ae1d140016424983a8305819b
```

每项claim必须同时具备：

```text
stable claim_id + definition version
single primary claim domain
atomic claim text
exact source anchor
exact project binding / explicit future boundary
admission disposition与reason codes
qualification_state
future qualification questions
```

`project_binding`回答“谁作出了当前被测承诺，以及它属于哪个冻结合同、Profile与authority owner”；当前R1主张只能从这些冻结
承诺取得身份。`source_anchor`回答“哪些外部或项目材料可以解释、挑战或帮助反证该承诺”；外部工具具备某项能力本身不能新增R1
义务。只有材料、没有项目承诺，不能进入当前R1 claim；只有项目文档、没有独立材料，也不能伪装成外部支持。

本inventory的`completeness_claim = NONE`。冻结它最多证明当前selected set被有界、可追溯地索引；不证明外部材料宇宙、R1承诺、
未来产品任务或全项目复核义务已经穷尽。

## 3. 五个domain不是五张通行证

本清单使用：

```text
FACT
RELATION
TRANSITION
INTEGRITY
BENEFIT
```

每个entry只有一个primary domain；复合句必须拆开。分类只帮助后继判断“要资格化什么”，不自动获得当前scope。尤其：

- `FACT / RELATION / TRANSITION / INTEGRITY`不因名称相邻就自动进入R1；仍需绑定具体冻结承诺、Profile与owner；
- `BENEFIT`只保留有来源的长期任务或产品主张，不为凑齐分类而编造；
- Inventory entry不是CoverageObligation；清单条数不是覆盖分母；
- Inventory冻结不等于claim正确、适用性已定、case已经建立或攻击已经授权。

当前10项候选分布为：

| domain | 条目数 | 当前处置 |
| --- | ---: | --- |
| `FACT` | 4 | `CANDIDATE_IN_SCOPE` |
| `RELATION` | 1 | `CANDIDATE_IN_SCOPE` |
| `TRANSITION` | 2 | `CANDIDATE_IN_SCOPE` |
| `INTEGRITY` | 2 | `CANDIDATE_IN_SCOPE` |
| `BENEFIT` | 1 | `EXCLUDED_BY_CONTRACT / NOT_STARTED` |

## 4. 当前候选claim

| claim id | domain | bounded meaning | project binding | disposition |
| --- | --- | --- | --- | --- |
| `FACT-GIT-TREE-ENTRY-001` | FACT | exact tree entry的mode/type/object/path表面 | doc127 SourceSnapshot | `CANDIDATE_IN_SCOPE` |
| `FACT-GIT-OBJECT-READ-001` | FACT | exact Git object的type/size/content读取表面 | doc127 canonical bytes | `CANDIDATE_IN_SCOPE` |
| `FACT-PY310-AST-ANCHOR-001` | FACT | CPython 3.10 UTF-8 byte-offset与end位置语义 | doc120 raw-blob anchor | `CANDIDATE_IN_SCOPE` |
| `FACT-PY310-IMPORT-ALIAS-001` | FACT | Import/ImportFrom/alias/module/level/name/asname | doc252 fact universe | `CANDIDATE_IN_SCOPE` |
| `RELATION-PY310-IMPORT-FORM-001` | RELATION | import occurrence与alias的syntax-level结构关系 | doc299 relation conformance | `CANDIDATE_IN_SCOPE` |
| `TRANSITION-SNAPSHOT-TO-FACT-001` | TRANSITION | exact canonical snapshot bytes到CodeFacts/anchors | doc127 + doc120 | `CANDIDATE_IN_SCOPE` |
| `TRANSITION-FACT-TO-RELATION-001` | TRANSITION | same-attempt authoritative FactSet到typed Relation | doc165 + doc299 | `CANDIDATE_IN_SCOPE` |
| `INTEGRITY-SNAPSHOT-INVENTORY-001` | INTEGRITY | exact tree完整terminal universe不因下游失败缩小 | doc127 | `CANDIDATE_IN_SCOPE` |
| `INTEGRITY-STAGE-KNOWLEDGE-001` | INTEGRITY | UNKNOWN/conflict/blocker/unobserved跨stage与seam不消失 | doc267 + doc332 + doc463 | `CANDIDATE_IN_SCOPE` |
| `BENEFIT-HUMAN-REVIEW-FOCUS-001` | BENEFIT | 可复用规则可能使人更集中处理仍需判断的问题 | README + doc480 | `EXCLUDED_BY_CONTRACT` |

所有条目的完整source commit、path、blob、raw-byte SHA-256、line span、project blob、Profile、owner、admission reason与后继问题只以
配套JSON为准。表格是阅读投影，不是第二套身份。

## 5. BENEFIT登记但不进入本轮

README已经公开提出：把可事先约定的验证义务交给可复用规则，可能让人集中处理仍需判断的问题；README也同时明确这不是已经
验证的规模收益。因此本清单保留该主张，但机械固定：

```text
claim_domain = BENEFIT
lifecycle = FUTURE_TASK_OR_PRODUCT_CLAIM
current_post_r1_scope = EXCLUDED_BY_CONTRACT
qualification_state = NOT_STARTED
```

并保持：

```text
BENEFIT not_in D_post-R1
```

未来若要证明节省审查劳动、提高定位率或降低复核成本，必须另行封存用户群、任务类、对照流程、时间窗口、缺陷质量、劳动转移与
可接受tradeoff；结构事实、case coverage或反例通过不能顺手资格化效益。

## 6. 工业能力侦察与Claim Inventory分离

外部材料清单已经精确保存CodeQL Python extractor与Pyright import resolution材料。施工中一度把二者拟成
`PENDING_SCOPE_DECISION` claim；重新检查认知顺序后确认：

> 工具有某项能力，不构成VeriTrail必须提出该项claim的理由。

因此它们不进入本清单的`claims`数组，只进入`capability_reconnaissance_leads`：

```text
CAPABILITY-LEAD-CODEQL-PYTHON-EXTRACTION
CAPABILITY-LEAD-PYRIGHT-IMPORT-RESOLUTION

disposition = READ_ONLY_RECONNAISSANCE_INPUT_ONLY
new_obligation_inference = FORBIDDEN
existing_claim_falsification_feedback = REQUIRED_WHEN_QUALIFIED_EVIDENCE_CONTRADICTS_AN_EXISTING_COMMITMENT
current_post_r1_scope = EXCLUDED_BY_CONTRACT
assembly_state = NOT_STARTED
```

这允许未来独立只读地绘制工业能力地图，避免闭门重造内存/资源、dataflow、静态安全、AI review等成熟零件。侦察可以深入关键
实现、测试和issue，以判断真实输入输出、provenance、coverage、失败语义、资源边界与已知限制；“只读”限制修改行为与产物
authority，不限制阅读深度。

但必须区分两条路径：

```text
外部工具具备能力X
  -> 不能据此给当前R1新增义务X

外部材料暴露现有R1承诺的反例、共同错误路径或失效前提
  -> 必须返回CONTROL LOOP
  -> 经case / Oracle qualification处理
  -> 必要时显式reopen或version最小冻结边界
```

因此能力侦察不能未经资格程序直接改写当前claim、case、Oracle或expected universe，也不能把真实矛盾隔离到未来装配阶段。Oracle
独立性按具体claim检查共享义务投影、归一化路径、假设与common-mode failure；“此前没看过某个工具”不构成独立性。独立只读
侦察已经完成，状态是`READ_ONLY_COMPLETED_SEPARATE_AUTHORITY_LINE`；它没有仓库写入、claim、design、integration、Oracle或
Verdict authority，产物也未进入本candidate。

侦察报告了四类尚未资格化的反例线索：审查工具成功退出却遗漏实际输入、增量构建未重新捕获待分析文件、静态import解析与运行时
hook分离、遥测丢失不能解释为事件未发生。其中第一类可能攻击`INTEGRITY-SNAPSHOT-INVENTORY-001`依赖的输入完整性前提，但报告
对象使用workspace/staging语义，R1冻结输入域是exact Git tree；当前没有适用性、共同代码路径或DUT失败证据。四类线索均缺少
exact-source successor capture、case qualification、Oracle independence、DUT observation与reconciliation，因此保持
`UNQUALIFIED_EXTERNAL_LEADS_REPORTED_NO_R1_BREACH_ESTABLISHED / NOT_ADMITTED_TO_CURRENT_CLAIM_INVENTORY`。post-R1 baseline之后，
系统才可按已经冻结的能力需求反查、裁剪、包装或修改外部零件。认知可以并行，施工authority仍然串行。

## 7. Business Acceptance Criteria的Seal authority

Agent/Analyzer可以提出事实、疑点与Proposal；Business Layer可以起草任务拆分、claims、能力选择和补证计划。最终Seal仍属于用户或
明确的人类授权者，至少覆盖：

```text
task objective and subject scope
applicability and required obligations
acceptable evidence classes and UNKNOWN boundary
resource / time budget
human-review requirements
completion exit
```

Core只按Seal后的条件判断证据是否满足、未满足或仍未知；不能替用户重定义任务成功。未来可以由人预先授权bounded policy，使系统
在其范围内自动封存具体任务，但authority来源仍是前置人类授权；越界时必须回到授权者。

## 8. 正式human+AI全项目复核继续未开始

此前的系统性阅读是正式全项目复核的design/scoping input，不是其完成证据。正式复核安排在post-R1 baseline之后、Capability
Assembly之前，并且必须资格化自己的有限system scope与denominator；它不能直接继承Claim Inventory的完整性。

Claim Inventory可以提供索引、已知边界和待核账项。正式复核可以在坐标与用途完全吻合时引用既有qualified evidence，不要求机械
重跑全部历史，也不要求所有技术债清零；但它必须独立回答哪些缺口阻断下一步装配、哪些限制可以保留、哪些承诺不在当前claim set中。

当前状态严格保持：

```text
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
```

## 9. 本候选的资格不变量

1. 配套JSON必须绑定exact base、tree与已冻结source inventory SHA-256；
2. 每个claim必须是单一primary domain的原子主张，并同时有exact source anchor与project binding；
3. 所有internal binding必须指向base commit上的exact blob，不得绑定当前worktree修改后的自证字节；
4. `CANDIDATE_IN_SCOPE`只表示允许进入后继资格判断，不表示claim、applicability或case已通过；
5. `BENEFIT`必须保持`EXCLUDED_BY_CONTRACT / NOT_STARTED`，不得进入当前D/E；
6. CodeQL/Pyright只作`capability_reconnaissance_leads`，不得因工具存在而新增义务；其材料若揭示既有承诺的真实矛盾，必须反馈
   CONTROL LOOP；
7. claim count、source count、execution count与Evidence count均不得成为CoverageDenominator；
8. JSON不得创建case result、Oracle qualification、D/E、FulfillmentRule或Verdict字段；
9. 正式human+AI全项目复核继续`NOT_STARTED`，不得继承inventory completeness；
10. doc479/doc480/doc481/doc482、external source inventory、runtime、tests、fixtures、Schema、workflow、Provider、Collector与Core
    必须保持base bytes；
11. primary `audit.json` SHA-256必须保持
    `4eb732f4af9719993b94af95227f1d91d36fde7165ec8551199f985122b7598c`。

## 10. 保留的setup与scoping correction

本轮第一次PowerShell `git rev-parse HEAD^{tree}`仍被shell误解析；quoted retry才得到exact tree。第一次按旧记忆猜测doc127、165、
252、259、267、299、332与463文件名时，四个路径不存在；`rg --files`随后找到当前exact文件名。另有两次JavaScript orchestration在
执行命令前因template literal中的反引号触发语法失败。这些分别是shell quoting、path-selection与orchestration setup error，
不是Git identity、合同缺失或产品失败，后继成功不覆盖原identity。

exact public source anchor validation attempt 1又把Git `cat-file`原文错误预期成`content or type`，实际精确文本是
`contents or other properties such as size, type or delta information`，因此在完成SHA匹配后因marker assertion失败。attempt 2修正
验证设施后，五个exact public files的raw-byte SHA-256、line availability与bounded markers全部PASS；attempt 1保持
`VALIDATION_MARKER_EXPECTATION_SETUP_ERROR / EFFECT_NONE`，不得冒充上游材料漂移。

final JSON shape validation attempt 1把PowerShell筛选器压缩成缺少显式script block的简写，造成`counts`假失败；直接打印JSON实际得到
`10 claims / 9 in-scope / 1 BENEFIT / 2 capability leads`。attempt 2改用显式`Where-Object`后，shape、唯一claim id、project blob、
capability non-injection与reconnaissance disposition全部PASS。attempt 1保持
`VALIDATION_FILTER_SYNTAX_SETUP_ERROR / EFFECT_NONE`。

最初JSON草案把CodeQL extraction与Pyright resolution列成`PENDING_SCOPE_DECISION` claim。重新检查“现在只看已有能力、以后才按
冻结需求装配”的认知边界后，这两项在提交前被移出claim set并降为只读capability lead。随后又发现最初的
`claim_injection=FORBIDDEN`过强：它可能把防止越权采用写成阻止外部事实纠错。当前修正为“不得由工具能力推导新义务；
qualified contradiction必须
反馈CONTROL LOOP”。这两次scoping correction均继续可见，不能把“尚未提交”解释为认知漂移从未发生。

## 11. 当前stop lines

在本候选自己的全部最后门闭合以前，只允许：

```text
POST_R1_CLAIM_INVENTORY_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_4_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
```

并继续保持：

```text
POST_R1_CLAIM_QUALIFICATION_NOT_STARTED
POST_R1_CASE_QUALIFICATION_NOT_STARTED
POST_R1_ORACLE_INDEPENDENCE_AUDIT_NOT_STARTED
POST_R1_ORACLE_FALSIFIER_SUITE_NOT_STARTED
POST_R1_COVERAGE_OBLIGATION_CONSTRUCTION_NOT_STARTED
POST_R1_COVERAGE_DENOMINATOR_CONSTRUCTION_NOT_STARTED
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

## 12. 允许diff与完整资格链

本candidate只允许：

```text
README.md
AGENTS.md
docs/483-post-r1-claim-inventory-candidate.md
docs/post-r1-claim-inventory-0.1.json
docs/project-state.md
docs/milestones.md
```

必须通过local exact-scope、JSON parse/schema shape、claim atomicity/dual-anchor/admission、BENEFIT exclusion、capability-lead non-injection、
UTF-8/LF/Markdown/link、exact source/project blob复算、global/local hygiene、primary audit continuity与base-byte preservation，再建立
single-purpose PR。之后仍须依次闭合original PR attempt、protected exact-head merge、新exact-main Public CI与Browser Smoke、fresh
anonymous installed-product readback、independent reconciliation、finite closeout与post-closeout integrity。

全部成立后，外部资格证据才可使：

```text
POST_R1_CLAIM_INVENTORY_0_1_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_4_FROZEN_CURRENT
```

生效。随后必须返回fresh CONTROL LOOP，重新判断最小合法seam；不得在同一资格链中顺带创建case、Oracle、D/E、Fault Model、
corpus或harness，执行攻击，把独立工业能力侦察产物未经资格带入本链、启动外部组件接入、public Review、正式全项目复核或R2–R6。
