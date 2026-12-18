# 验迹：整体—局部—整体的重新定位（2026-09-15 工作札记）

这份札记以今天通过显式代理取得的 VeriTrail `origin/main@301f5248b77c67284b5e52bf287c23f286590e6b` 为当前项目坐标；此前对话、主页方法论和九仓地图用于提出问题，不替主线或运行证据作答。本轮只读源码、合同、入口和状态，没有重新执行 Core/Review 运行验收，也没有修改 VeriTrail 仓库。

## 1. 整体：验迹到底回答什么

验迹 Core 回答「给定人预先封存的条件和有来源的证据，确定性 Verdict 是什么」。现实拥有事实真相；人拥有前提、Seal 和最终处置；采集者/Provider 报告事实或推导；Core 复算裁决；Workbench 只读展示。Bundle 的哈希证明字节连续性，不证明采集者诚实或世界事实真实。这一权威分离是产品方法，而不是多仓命名习惯。

Core M0–M14 已有有界冻结/发布，稳定发行身份 `v0.13.0`；Starter 和 Authoring Skill `0.2.0` 只提供 DRAFT 入口；GitHub Evidence P0–P4 是已完成的单平台观察插件。`START_HERE.md` 有 PASS/FAIL 黄金路径、wheel-only 合成 demo 和有界 Web 项目入口；「已发布」只能在这些环境/拓扑/威胁边界内成立。Q0 是验证调度蓝图，没有实现，也没有跳门权。

Review Attention R 的产品问题是「有限人工注意力该看哪里」，而不是机器给出缺陷真值。R0/Pattern Corpus 已冻结；R1 上位合同只要求对精确 Git Snapshot 得到 Python 3.10 结构 Facts、两种 typed Relations、有界重叠 Slices 和分阶段 Coverage。它既不提供 `CALLS`/业务不变量/风险裁决，也不输出 AttentionProposal/AttentionMap/HumanDisposition/Core Verdict；R2–R6 才逐步接入更多证据、提案、人的处置和可选 Core handoff。

## 2. 局部：我们刚走到哪一个接缝

当前 R1 private runtime 已有 SourceSnapshot、Derivation Input、Budget/Execution Cell、Fact/Evidence closure 和 multi-Provider Fact composition。源码 `_multi_provider_fact_composition.py` 明确保持 `reported_relation_ids=[]`；`publisher.py` 只发布单个 SourceSnapshot，包对外入口没有注意力地图。完整 Schema fixture 能表达 Relation，不是当前 runtime 实际拥有 Relation producer 的证据。

文档 164 比较六个后继接缝并列出五项会推翻当前选题的反证：已冻结 producer、application 诚实 provenance、private proof 必须先 public SPI、upstream eligibility 必须再拆、Relation 已不再被下游消费。基于当时冻结输入，选择 Relation authority/operand continuity 是合理的共同瓶颈；facts-only real parser 和 DIAGNOSTIC publisher仍可独立推进，却不能借机填补 Relation 来源。

PR #151 合入的文档 165 只是 docs-only 合同候选。它建议在所有 Fact children terminal 并组成 exact FactSet 后，以新封存 requirement 启动 distinct Relation ProviderRun；用 relation-only 版本化 operands 绑定 `fact_set_digest`，让 Fact-stage private join 与 final overall join 分开，维持同一个 live BudgetContext。FactConflict、optional-source gap、required Fact 失败时首版不启动 Relation，但保留各自 typed upstream truth；合法空成功也不能与未启动混成 `relations=[]`。这些选择解决虚构 provenance、旧 `/0.1` operands 不连续和 required Relation/FactSet 循环等待问题。`/0.2` 仍是提案，Relation wire、算法、RelationSet admission、Slice、Coverage、完整 publisher、真实 parser/public SPI 均未授权。

因此当前项目坐标是 `R1_MULTI_PROVIDER_FACT_COMPOSITION_FROZEN / R1_RELATION_DERIVATION_PRECONTRACT_AUDITED / R1_RELATION_DERIVATION_CONTRACT_CANDIDATE / R1_RELATION_DERIVATION_IMPLEMENTATION_NOT_STARTED`，不是「Relation 已做完」。PR #151 和 main 的 CI/匿名读回证明文档候选的治理与可读取性，不是 Relation runtime 或人工注意力收益的产品证明。

## 3. 局部反哺整体：两种证明对象不能互换

Relation 接缝是内部诚实性问题：谁报告了哪条边、从哪些 exact Facts 推导、失败/未知怎样保留。R 轨最终产品收益是外部工作问题：读者是否更快、更准确地定位必须人工复核的结构。前者未闭合，后者暂时也尚无 R1 可运行 Slice 可测。以后每个窄合同都应反查「它是否仍使最小语义切片更近一步」，并在第一份真正 Slice 到来后用冻结 reference lab 加一个具体阅读任务比较：同一精确 Snapshot 上，typed lexical/import Slice 与普通文件列表/等长块相比，是否使需要补证的关系更可见，同时不诱导读者把 PARTIAL 当 COMPLETE。这是待设计的产品实验，不是当下从 docs-only 门禁继承来的 PASS。

文档 114 的能力账提醒：分离由改变工程行为的反例支持；差异消失的脚手架允许收敛。九仓方法论也是问题先于结构、事实/权威分层、失败归因和按任务选择证明成本。不能把当前大量独立合同、Public CI 数量、匿名读回流程复制成其他仓库的统一格式；反过来，也不能为了快出一个漂亮注意力界面让 application 自造 Relation 或把未知压成空集合。MiniSpringBoot 的经历提醒我们检查目的是否被研究的失败空间反客为主；PlainJournal 的第一轮前端未收束提醒我们「未完成」本身不是漂移。`dome` 保持冷处理。

我的工作坐标是：能起草、反证、验证合同及其来源，并指出产品层的未证明问题；不能代替人 Seal 前提、签 HumanDisposition，不能代替现实保证证据源真伪，不能因一个 PR 绿灯宣布 R1 产品已完成。之前的「下一步」确实走了 Relation 最小局部一步；这轮更高层的回看使后续动作应先重新复核文档 164 的反证和 R1 首个 Slice 的价值/成本，再决定是冻结候选、收窄候选，还是让正交的 facts-only parser/失败留档独立推进。

## 4. 直接来源

- [当前入口](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/START_HERE.md)；[产品定义](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/00-product-brief.md)；[证据模型](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/01-evidence-model.md)。
- [R 轨计划](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/85-post-core-review-attention-plugin-plan.md)；[R0 权威合同](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/86-review-attention-r0-contract.md)；[R1 语义切片合同](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/113-r1-deterministic-semantic-slice-contract.md)。
- [能力地图](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/114-capability-boundary-and-system-map.md)；[composition 后审计](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/164-r1-post-composition-next-closure-system-audit.md)；[Relation 合同候选](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/docs/165-r1-relation-derivation-authority-and-operand-continuity-contract.md)。
- [当前 Fact-only composition 实现](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/plugins/review-attention/src/veritrail_review/_multi_provider_fact_composition.py)；[当前单 Snapshot publisher](https://github.com/NoctilumeDev/VeriTrail/blob/301f5248b77c67284b5e52bf287c23f286590e6b/plugins/review-attention/src/veritrail_review/publisher.py)。
