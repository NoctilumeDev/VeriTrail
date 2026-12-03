# VeriTrail / 验迹

> **做事留痕，立论有据，结论可验。**

AI说任务完成了。**但是，凭什么相信？**

验迹当前以本地运行的开源工程证据核验工作台形态交付；它的最终产品北极星是一套模型无关、工具无关的智能工程控制与资格系统。
当前实现根据事先封存的验收条件与实际证据独立计算验收结论，而不是直接把测试通过、CI绿灯或AI的完成声明当成验收通过。

如果AI让代码生产越来越快，验收却始终依赖同比例增加审查劳动，验证就可能成为新的瓶颈。
验迹希望把能够事先约定的验证义务交给可复用的规则，让人集中处理仍需判断的问题。这是长期产品方向，不是已经验证的规模收益。

它已经能够在受支持的本地环境中进行工程验收、采集真实浏览器证据、保存和复查结果、比较多次运行，
并通过 GitHub 证据插件观察公开平台事实。

源码审查辅助、运行与测试证据采集、验证调度仍处于不同研究或开发阶段，具体进度见[扩展构想与研究状态](#系统家族与未来边界)。

长期产品方向继续以“可靠、可行动地处理真实工程问题”为最高层用户价值。新的
[最终产品北极星与系统定义0.3 successor candidate](docs/491-veritrail-product-north-star-and-system-definition-0.3-successor.md)修正0.2的
产品包含关系：VeriTrail本身是模型无关、工具无关的智能工程控制与资格系统，Intent-to-Qualified-Outcome Compiler是其最终产品
形态描述，VeriTrail Core才是内部有界裁决内核。Qualification、Outcome、Task Completion与System Utility继续分别核账；外部
Agent、Analyzer和执行工具继续只是可替换能力零件。VeriTrail提供工程控制平面而不重造IDE；MCP、HTTP、CLI或本地库可以成为适配
入口，但transport不产生Task、Evidence或Verdict authority。该candidate只更新长期产品身份与防漂移标准，不创建Task IR Schema、新Claim、
Action Layer或施工授权，也不启动Capability Assembly；全部最后门闭合以前，0.2仍是当前冻结reference并与其资格历史一起保留。
PR #555已经把该candidate精确合入`main@6356f4abfa41ebe5abd548815ffc14b7b962cd1a`。final-head original Public CI
`47198157373` attempt 1为15/15 SUCCESS，exact-main Browser Smoke `47208561185` attempt 1为1/1 SUCCESS；但exact-main Public CI
`47208561088` attempt 1在Python 3.13 `-O`的M10同权威重复正向test观察到mobile loopback
`net::ERR_NO_BUFFER_SPACE`，产品正确保留`network:mobile / HostSocketNoBufferSpace`并以
`COLLECTOR_ERROR / ERROR / FAIL`停止。因此0.3资格链已经停止，fresh readback与reconciliation没有启动。精确失败边界见
[doc492](docs/492-veritrail-goal-route-0.3-exact-main-qualification-failure-boundary-audit.md)；不得rerun、放宽门禁或用PR/Browser绿灯覆盖。
当前只能记录为
`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_PR555_MERGED_EXACT_MAIN_PUBLIC_CI_FAILED_NOT_QUALIFIED_NOT_FROZEN / `
`VERITRAIL_GOAL_ROUTE_0_3_EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED / `
`R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`，0.2继续是当前冻结reference。

当前R1边界：PR #544已经把
[Post-R1 counterexample qualification contract 0.1](docs/479-post-r1-counterexample-qualification-contract.md)与
[VeriTrail目标、方法路线与能力装配边界0.1](docs/480-veritrail-goal-and-method-route.md)精确合入
`main@cb76e10b0e96d460c8513fe04228bc455966cc59`，tree `248d53b8f9617b9679eadc52f767e6a4336f7b66`。
original Public CI `46351157246`、exact-main Public CI `46357509156`与Browser Smoke `46357509165`均attempt 1 SUCCESS
（15/15、15/15、1/1），没有rerun。fresh六项Render与AGENTS/milestones raw observations各有唯一qualifying PASS；
independent reconciliation、183-artifact finite closeout与post-closeout integrity SHA-256分别为
`d1bf000e8e9cc535a76308e500e8bb806710ea2d3ab7feb7354706832d4abfc4`、
`5e7c5197fe9961e8e74ddfbac433cdf6021b0d8456e57568bd2d7ddaf2228c96`与
`8bbc5a585950904d0ae5ac23baaf6cc39ec7ffad0cf1e3d8bb8976aa51aa2d1e`。因此doc479 0.1、projection 1.1与doc480路线
reference均已冻结；#544的HTTP 503/PARTIAL/UNKNOWN及全部setup failure继续保持原identity。

fresh CONTROL LOOP随后发现doc479 §5.2与§12第2项会允许按实际到达`PropertyExercised`的execution第一次构造分母，把
“10项适用义务、6项有效检验”错误报告成`6 / 6`。该反例不改写#544资格历史，也不重开post-R1总合同；当前只重开
`POST_R1_COVERAGE_DENOMINATOR_BINDING`。新的
[coverage denominator binding correction contract 0.1](docs/481-post-r1-coverage-denominator-binding-correction-contract.md)固定：
applicability预先决定义务集合D，qualified evidence按每项sealed `FulfillmentRule`决定唯一已履行集合E，`E subset_of D`且
`coverage = |distinct(E)| / |distinct(D)|`。未覆盖不得缩小分母，重复命中不得扩大分子；coverage fulfillment与
`case_reconciliation`保持正交。

PR #545已经把doc481精确合入`main@698cfb9d1ff6345a4b9e6670e6fbde591d6815de`，tree
`3ea9c5230c387dd9f366d4b0034db2961897661b`。original/exact-main Public CI与Browser Smoke均attempt 1 SUCCESS
（15/15、15/15、1/1），fresh readback、independent reconciliation、192-artifact finite closeout与post-closeout integrity全部闭合。
因此doc481与`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_2_FROZEN_CURRENT`已经生效。

PR #546已经把[外部材料清单0.1 candidate](docs/482-post-r1-external-source-material-inventory-candidate.md)与
[机器可读inventory](docs/post-r1-external-source-material-inventory-0.1.json)精确合入
`main@7e6cb22f70e9098b8f156fd71534dc4e040b4119`，tree `dd087e9606884a801e1b8c906e3a23342ef724fc`。
original/exact-main Public CI与Browser Smoke均attempt 1 SUCCESS（15/15、15/15、1/1）；fresh raw/API/exact-git与installed-product
readback、independent reconciliation、97-artifact finite closeout及post-closeout integrity全部闭合。因此source inventory 0.1与
projection 1.3已冻结；HTTP 503/PARTIAL/UNKNOWN与setup failure继续保留原identity。

PR #547随后把[Post-R1 Claim Inventory 0.1 candidate](docs/483-post-r1-claim-inventory-candidate.md)与
[机器可读Claim Inventory](docs/post-r1-claim-inventory-0.1.json)精确合入
`main@0cfe1107d62f3e538d8e2bd514d436a98bcf6c00`，tree `5e964adc1c58e06633e9339fc294a5f31e37b628`。
original/exact-main Public CI与Browser Smoke均attempt 1 SUCCESS（15/15、15/15、1/1）；fresh installed-product/raw-byte
readback、independent reconciliation、81-artifact finite closeout与integrity均已闭合。因此Claim Inventory 0.1与projection 1.4已冻结：
10项claim中9项是当前资格候选，1项`BENEFIT`只登记并排除；entry count不是D/E。

PR #548已经把[首个claim-specific Case Qualification 0.1](docs/484-post-r1-first-claim-specific-case-qualification-candidate.md)与
[机器可读Case Qualification record](docs/post-r1-case-qualification-0.1.json)精确合入
`main@3dffc6c0d67ecfaf3346793f0d5c82331b9b22b9`，tree `356127bc7a86c6a7846576969d1c51d4dad67611`。
original/exact-main Public CI `46480490802` / `46491816458`与Browser Smoke `46491816276`均attempt 1 SUCCESS
（15/15、15/15、1/1），没有rerun；fresh readback、independent reconciliation、99-artifact finite closeout与integrity已闭合。
因此首个`(X,K)`对指定Claim的有限检验资格与projection 1.5已经冻结；它仍不证明Claim普遍正确，也不授予Oracle authority或创建D/E。

goal-route successor PR #549旧head的original Public CI `46931123375` / attempt 1在未修改的Workbench dependency audit结束为
13 SUCCESS、1 FAILURE、1 SKIPPED；更早的edited run `46929377397`存在并被后继`synchronize`按concurrency取消。独立PR #550只把
cross-spawn、glob与minimatch dev graph收敛到公告范围外，并以自己的完整资格链闭合在
`main@377273d8e5980a16cb147af7daccaec750983445`；该维护是qualified history，不回填#549。

PR #549随后从修复后main重新绑定，current-head original Public CI `47051383072`、exact-main Public CI `47059695013`与
Browser Smoke `47059695016`均attempt 1 SUCCESS（15/15、15/15、1/1），并合入
`main@9f407c3272d7181a531d56a67ed0fb8479487965`。fresh exact-SHA raw/Render readback字节也成立；但独立reconciliation发现
AGENTS与milestones把edited run错误写成“没有创建”，所以#549保持`MERGED / EXACT_MAIN_DUAL_GATES_PASS /
READBACK_BYTES_PASS / RECONCILIATION_FAILED / NOT_QUALIFIED / NOT_FROZEN`。

[dispatch-history reader-visible correction与freeze publication](docs/487-veritrail-goal-route-dispatch-history-reader-visible-correction-and-freeze.md)
随后经PR #551的original/exact-main Public CI与Browser Smoke attempt 1全绿、8/8 fresh anonymous exact-SHA readback、independent
reconciliation、29-artifact finite closeout与integrity闭合在`main@7dca406c94b7bf0177f5e4669ad7262b9c9c7398`。因此doc485现为
`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE`，projection 1.6为`FROZEN_CURRENT`；PR #549原reconciliation失败继续保留。

PR #552随后使
[首个claim-specific Oracle independence audit 0.1](docs/488-post-r1-first-claim-specific-oracle-independence-audit-candidate.md)闭合在
`main@59d9fe40d863eaead38ab25fcc4f4a918a51b96d`：original/exact-main Public CI与Browser Smoke均attempt 1 SUCCESS，9/9
fresh anonymous readback、6/6 raw blob match、3/3 Render、independent reconciliation及28-file finite closeout/integrity成立。因此
`ORACLE_PATH_GIT2520_LS_TREE_001_ADMITTED_FOR_FALSIFIER_QUALIFICATION`与projection 1.7已经生效。

PR #553已把
[首个claim-specific Oracle falsifier qualification 0.1](docs/489-post-r1-first-claim-specific-oracle-falsifier-qualification-candidate.md)
闭合在`main@35f88161c9722868d5b205b0e9bf7f18bb9e96af`：original/exact-main Public CI与Browser Smoke均attempt 1 SUCCESS，
fresh anonymous readback、independent reconciliation、finite closeout与integrity成立。因此8个协议falsifier与10个critical mutation已经
把该reference path准入有界expected-universe构造，projection 1.8已经生效；首个设施性能失败及其他proof-facility observations继续
保持原identity。

fresh CONTROL LOOP现只建立同一`(X,K,Oracle path)`的
[首个claim-specific ExpectedKnowledgeContract与expected universe qualification 0.1 candidate](docs/490-post-r1-first-claim-specific-expected-knowledge-contract-candidate.md)、
[封存合同](docs/post-r1-expected-knowledge-contract-0.1.json)与
[机器可读资格结果](docs/post-r1-expected-universe-qualification-0.1.json)。四个独立Python execution重建逐字节相同的4,682-record
artifact；首次`pytest`依赖假设错误与Python布尔字面量`NameError`继续保留。完整资格链闭合以前，当前状态只是
`POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN / `
`R1_PROJECT_STATE_PUBLIC_PROJECTION_1_9_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`；D/E、FulfillmentRule、Fault Model、DUT attack、
Capability Assembly与R2–R6仍未开始。

PR #472已使[same-attempt DerivationEvidence continuity private implementation](docs/411-r1-same-attempt-derivation-evidence-continuity-private-implementation-freeze-publication.md)
完成原始门、保护合并、exact-main双门、fresh installed-product读回与独立reconciliation，所以该有界private
implementation现在是`FROZEN`。PR #473又使[当前状态审计](docs/412-r1-review-derivation-manifest-successor-prerequisite-current-state-audit.md)
成为`CURRENT_STATE_AUDITED / QUALIFIED_HISTORY`：doc318的negative-world Coverage与same-attempt continuity旧阻断在当前exact world
已关闭，但manifest 0.2 Schema、carrier projection与consumer authority仍不存在。

PR #474已经使[implementation feasibility recovery audit](docs/413-r1-review-derivation-manifest-successor-implementation-feasibility-recovery-audit.md)
完成原始门、保护合并、exact-main双门、fresh installed-product/raw-byte observations、independent reconciliation与finite closeout；
doc413现在是`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。它证明frozen manifest role/path transport没有被反例击穿，但current private
continuity bytes不得冒充manifest Evidence，legacy Evidence 0.2也不能表达当前normal与四个qualified negative live routes。

PR #475已使[successor precontract audit](docs/414-r1-same-attempt-derivation-evidence-manifest-carrier-successor-precontract-audit.md)
完成original/exact-main双门、fresh readback、independent reconciliation与finite closeout；doc414现在是
`PRECONTRACT_AUDITED / QUALIFIED_HISTORY`。后继docs-only contract candidate PR #476只修改README、AGENTS、doc415与milestones，
但original Public CI `43728958491` attempt 1在Python 3.10 full Core regression观察到subject-drift world额外
`BROWSER_STATUS_CONFLICT`，因此PR已关闭且未合并，doc415没有进入main，也没有取得资格。

PR #477已把[original-gate failure-boundary audit](docs/416-r1-manifest-carrier-successor-original-gate-failure-boundary-audit.md)精确合入
`main@c645ee7f68537c81023b693274701c465b81ef5d`，original/exact-main Public CI均15/15 SUCCESS，Browser Smoke为1/1 SUCCESS。
fresh README、doc414与doc416 formal均PASS；但milestones唯一diagnostic与formal都按frozen P2正确终结为
`PARTIAL / CONTENT_TRUNCATED`：699273 bytes超过524288-byte上限，marker=1不能冒充完整观察。因此doc416保持
`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED / NOT_QUALIFIED_HISTORY`。

PR #478已经使[readback-target correction](docs/417-r1-manifest-carrier-failure-boundary-audit-readback-target-correction.md)完成
original/exact-main双门、corrected fresh readback、independent reconciliation与finite closeout；doc417现在是
`READBACK_TARGET_CORRECTION_AUDITED / QUALIFIED_HISTORY`。PR #479又把
[failure-boundary audit successor](docs/418-r1-manifest-carrier-original-gate-failure-boundary-audit-successor.md)精确合入
`main@36ec79c735640066d30aa5a5911e995ddd09f6d1`，并完成original/exact-main双门、fresh README/doc418 Render、
AGENTS/milestones raw/API/Git byte readback、independent reconciliation与finite closeout。因此doc418现在是
`FAILURE_BOUNDARY_AUDITED_SUCCESSOR / QUALIFIED_HISTORY`；它仍不回填doc416，也不改变PR #476的`UNKNOWN` lower cause。
PR #480随后把独立
[M10 subject-drift / Browser capture stability feasibility audit](docs/419-r1-m10-subject-drift-browser-capture-stability-feasibility-audit.md)
精确合入`main@f298b042ccb5124d117f6a82d76dbf93624a861d`；original/exact-main双门、fresh README/doc419 Render、
AGENTS/milestones raw/API/Git byte readback、independent reconciliation与finite closeout均成立。因此doc419现在是
`M10_STABILITY_FEASIBILITY_AUDITED / QUALIFIED_HISTORY`，但PR #476首败、`UNKNOWN` lower cause与保守oracle不变。fresh CONTROL LOOP
从该exact main建立独立
[test-only first-failure observation correction候选](docs/420-r1-m10-subject-drift-browser-first-failure-observation-correction.md)：
只在原exact-set断言前投影有界Browser/bootstrap现场，并保留真实Chromium witness；不改runtime、timeout、retry、Verdict、doc415或carrier。

PR #481随后以original Public CI `43780269329` attempt 1的15/15 SUCCESS精确合并该候选；但new exact-main
Public CI `43783429314` attempt 1在Python 3.13 Core regression的M10 repeatability witness中得到
`ERROR / COLLECTOR_ERROR / FAIL`，Browser error trace却为空。Browser Smoke `43783429308`仍为1/1 SUCCESS，不能覆盖required
Public CI failure；该run没有rerun，doc420保持`MERGED / NOT_QUALIFIED`且未启动fresh readback。fresh CONTROL LOOP因此建立
[repeatability exact-main failure-boundary audit](docs/421-r1-m10-repeatability-exact-main-failure-boundary-audit.md)，只保留失败identity、
`UNKNOWN` lower cause、diagnostic gap与最小后继责任，不改test、runtime、timeout、retry、workflow、oracle或carrier。

PR #483随后把doc421精确合入`main@5b15c715f6da16153a37025d5477bcf53b4b4c8c`；original/exact-main双门、fresh
README/doc420/doc421 Render、AGENTS/milestones raw/API/Git byte readback、independent reconciliation与finite closeout均成立。因此doc421
现在是`M10_REPEATABILITY_EXACT_MAIN_FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`，doc420、run `43783429314`与lower
`UNKNOWN`不回填。fresh CONTROL LOOP从该exact main建立独立
[repeatability failure-observation feasibility audit](docs/422-r1-m10-repeatability-failure-observation-feasibility-audit.md)：只验证透明
same-attempt lower-fact capture是否可行，不修改test/runtime、timeout、retry、workflow、oracle或carrier。

PR #484随后把doc422精确合入`main@c76fc0dd71de281b21a4486bd68b2aebd3375c70`；original/exact-main双门、fresh
README/doc421/doc422 Render、AGENTS/milestones raw/API/Git byte readback、independent reconciliation与finite closeout均成立。因此doc422
现在是`M10_REPEATABILITY_FAILURE_OBSERVATION_FEASIBILITY_AUDITED / QUALIFIED_HISTORY`，但doc420、run `43783429314`与lower
cause `UNKNOWN`仍不回填。fresh CONTROL LOOP从该exact main建立独立
[test-only correction 0.1 authorization publication](docs/423-r1-m10-repeatability-failure-observation-correction-authorization-publication.md)：
它只条件化授权未来在`tests/test_bootstrap_run_cli.py`中保存same-attempt bounded lower facts，不修改runtime、oracle、timeout、retry、
workflow或carrier；本文自己的全部最后门闭合以前correction仍`NOT_STARTED / NOT_AUTHORIZED`。

PR #485随后把doc423精确合入`main@e9191b14bfc9d5848b30ee07f6765fcebfb23adc`；original/exact-main Public CI分别
15/15 SUCCESS，Browser Smoke为1/1 SUCCESS，fresh README/doc421/doc422/doc423 Render与AGENTS/milestones raw-byte observations、
independent reconciliation及finite closeout全部成立。因此
`R1_M10_REPEATABILITY_FAILURE_OBSERVATION_CORRECTION_0_1_ALLOWED`已经生效；旧run、doc420与`UNKNOWN`不回填。fresh
CONTROL LOOP从该exact main建立独立
[test-only implementation candidate](docs/424-r1-m10-repeatability-failure-observation-correction-implementation-candidate.md)：只透明保留
同一attempt的bounded lifecycle/node/resource/subject/workspace/Browser diagnostics，返回同一result或重抛同一exception，且原
expected assertions不变。当前仍是`IMPLEMENTATION_CANDIDATE / NOT_QUALIFIED / NOT_FROZEN`，runtime、oracle、timeout、retry、workflow、
carrier与R2–R6均未修改或授权。

PR #486已经把该implementation candidate精确合入`main@bb2e43701315d464a49ed84471e2aa967dbd77d2`；original Public CI
`43832893740`与exact-main Public CI `43838439457`均为15/15 SUCCESS，Browser Smoke `43838439528`为1/1 SUCCESS，全部都是
attempt 1且没有rerun。fresh README/doc423/doc424 Render与AGENTS/milestones raw/API/exact-Git byte observations各自唯一PASS，
independent reconciliation及finite closeout也已成立。因此doc424现在是
`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`；旧run `43783429314`、doc420与lower
cause `UNKNOWN`仍不回填。fresh CONTROL LOOP从该exact main建立独立
[docs-only implementation freeze publication](docs/425-r1-m10-repeatability-failure-observation-correction-implementation-freeze-publication.md)。
本文自己的全部最后门闭合以前，`R1_M10_REPEATABILITY_FAILURE_OBSERVATION_CORRECTION_0_1_IMPLEMENTATION_FROZEN`不生效，carrier、
global composition authority与R2–R6仍未授权。

PR #488已经把[same-attempt DerivationEvidence manifest carrier successor合同重建](docs/426-r1-same-attempt-derivation-evidence-manifest-carrier-successor-contract-recovery.md)
精确合入`main@72b5e95ae30933d139967c94dc50f5c11c6c8a5b`；original Public CI `43866121290`、exact-main
Public CI `43872002039`与Browser Smoke `43872002011`均为attempt 1 SUCCESS。fresh README diagnostic的API/Render为
`COMPLETE / HTTP 200`，但预注册reader-visible phrase出现0次；exact source复核证明doc426入口只在默认折叠的
`<details>`第895–998行内，顶部读者可见状态没有该候选。formal与其他target均未启动，doc426因此保持
`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED / NOT_FROZEN`。fresh CONTROL LOOP只建立独立
[manifest carrier contract recovery reader-visible failure-boundary audit](docs/427-r1-manifest-carrier-contract-recovery-reader-visible-failure-boundary-audit.md)，
保存该公开投影反例与最小后继责任；不重试readback、不替换marker，也不授权Schema、carrier或Manifest runtime。

PR #489已经把doc427精确合入`main@a8e7b096ac1820b254706ffd649957c10bdbcb27`；original Public CI
`43885662766`、exact-main Public CI `43892540882`与Browser Smoke `43892540898`均为attempt 1 SUCCESS。fresh
README/doc426/doc427 Render及AGENTS/milestones raw-byte observations、independent reconciliation与finite closeout全部成立，
所以doc427现在是`READER_VISIBLE_FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`；doc426仍保持
`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED / NOT_FROZEN`。fresh CONTROL LOOP只建立独立
[public-projection correction](docs/428-r1-manifest-carrier-contract-recovery-reader-visible-public-projection-correction.md)，
不回填doc426资格，也不授权carrier runtime或恢复global composition authority。

Reader-visible correction: doc427 is qualified history; doc426 remains readback not qualified and not frozen.

PR #490已经把doc428以
`base=a8e7b096ac1820b254706ffd649957c10bdbcb27 / head=bf78c8f983f3d8b2040623e63ee0db16eff2cab6 /
tree=6bc307922a1f9b7d408d71e8d4631f3defb9089f`精确合入
`main@4b507edad080334a3958b1fc0f156f6ddd036d99`。original Public CI `43909428334`、exact-main Public CI
`43915289318`与Browser Smoke `43915289124`均为attempt 1 SUCCESS（15/15、15/15、1/1），没有rerun。fresh
README/doc426/doc427/doc428 Render及AGENTS/milestones raw-byte observations、independent reconciliation与finite closeout全部成立；
所以doc428现在是`PUBLIC_PROJECTION_CORRECTION / QUALIFIED_HISTORY`，doc426的PR #488失败world仍保持
`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED / NOT_FROZEN`。fresh CONTROL LOOP建立独立
[manifest carrier successor合同恢复冻结发布](docs/429-r1-manifest-carrier-successor-contract-recovery-freeze-publication.md)：它只以
doc426不变合同语义为冻结对象，不回填doc426历史资格，也不授权Schema、carrier或Manifest runtime。

Reader-visible freeze candidate: doc428 is qualified history; doc426 remains not qualified in its failed world; doc429 can freeze the unchanged contract only after its own complete qualification chain.

PR #491 已使[manifest carrier successor 合同恢复冻结发布](docs/429-r1-manifest-carrier-successor-contract-recovery-freeze-publication.md)
完成完整资格链并冻结合同；PR #492 随后使
[private implementation feasibility audit](docs/430-r1-manifest-carrier-successor-private-implementation-feasibility-audit.md)成为
`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。后继authorization publication PR #493因Agent在original gate终态前修正PR body的一条SHA
转录错误，触发`pull_request: edited`新run与`cancel-in-progress`；original Public CI `43974353022` attempt 1永久保持
`CANCELLED`，两个Windows aggregator随之FAIL，PR已关闭、未合并、未资格化。PR #494只把
[original-gate cancellation boundary audit](docs/432-r1-manifest-carrier-authorization-original-gate-cancellation-boundary.md)资格化为
`ORIGINAL_GATE_CANCELLATION_BOUNDARY_AUDITED / QUALIFIED_HISTORY`，没有回填#493。fresh CONTROL LOOP现建立独立
[private implementation authorization successor](docs/433-r1-manifest-carrier-successor-private-implementation-authorization-successor.md)。
PR #495已把它精确合入`main@cc8097eb2c71981802ad987f75ce07e1c3bc2d30`；original Public CI
`43995899179`、exact-main Public CI `44000762240`与Browser Smoke `44000762356`均attempt 1 SUCCESS（15/15、15/15、1/1）。
fresh README/doc430/doc432/doc433 Render与AGENTS/milestones/workflow raw-byte observations、independent reconciliation和finite closeout
全部成立，因此bounded A–J `PRIVATE_IMPLEMENTATION_ALLOWED`已经生效。fresh CONTROL LOOP从该exact main建立
[private implementation candidate](docs/434-r1-manifest-carrier-successor-private-implementation-candidate.md)：新增explicit Evidence 0.3
Schema、same-attempt private coordinate、copy-owned one-shot carrier、独立conformance与`DEMC-000..019`八世界falsifiers；旧Evidence 0.2、
Manifest 0.1与public/default composition保持不变。四格focused各20/20，完整Review Attention为694 reported，Schema/payload各26/26；
全部prequalification与setup failures按原identity保留。PR #496已以original Public CI `44040991136`、exact-main Public CI
`44046327896`与Browser Smoke `44046327995`三个attempt 1门把该candidate精确合入`main@d9d4d9ae0ae8de8ab263845e1b9c7eb744882ad3`。
fresh README/doc434 Render与milestones corrected raw-byte readback、independent reconciliation及finite closeout全部闭合；Render截断与两次
anonymous rate exhaustion `ERROR`仍保留。因此doc434现在最多是`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED /
READBACK_QUALIFIED / NOT_FROZEN`。fresh CONTROL LOOP建立独立
[private implementation freeze publication](docs/435-r1-manifest-carrier-successor-private-implementation-freeze-publication.md)；本文自己的
完整资格链闭合以前，Manifest runtime、persistence与global composition authority仍未授权。

PR #497随后使doc435完成original/exact-main双门、fresh readback、independent reconciliation与finite closeout，因此
`R1_DERIVATION_EVIDENCE_MANIFEST_CARRIER_SUCCESSOR_PRIVATE_IMPLEMENTATION_FROZEN`已经生效。第一次Manifest 0.2 feasibility
候选PR #498的original Public CI `44148053612` attempt 1却在未改写的required Workbench dependency audit观察到
`GHSA-fc5q-39xc-vjpf / picomatch`而失败；PR已关闭、未合并、未rerun，doc436不进入main也不取得资格。GitHub随后撤回该公告，
official npm audit-provider对同一exact lock的第一次观察仍返回advisory，第二次相同request才返回空集合。fresh CONTROL LOOP现建立
[picomatch公告撤回与Workbench审计源恢复候选](docs/437-r1-picomatch-advisory-withdrawal-and-workbench-audit-recovery.md)：只保存
外部裁决变化与审计源恢复，不修改依赖、lock、workflow、audit level或oracle，也不回填#498。

PR #499随后已把doc437精确合入`main@24d728065b1d165eb3e241c872606c8356fabd10`并通过original/exact-main
Public CI与Browser Smoke；但fresh installed-product formal在P1 COMPLETE后暴露P2 owned-browser cleanup阻塞：frozen 45秒窗口
过期约25分钟仍无terminal event，只有外部终止本session的Playwright driver才形成ERROR。该失败永久保留，doc437是
`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED`。fresh CONTROL LOOP只reopen
`P2_PUBLIC_RENDER_OWNED_BROWSER_LIFECYCLE_AND_CLEANUP`，建立独立
[修正合同0.2](docs/438-r1-public-render-owned-browser-lifecycle-correction-contract.md)：不提高采集预算、不改fact/coverage/Core/R1
oracle或已发布0.1.0，只冻结同一绝对deadline的owned driver containment与5秒cleanup-only release envelope。合同资格链闭合以前
runtime仍未获授权；后继source修正与GitHub Evidence 0.1.1 public release也必须分别取得自己的资格，不能从本合同自动继承。

PR #500现已把doc438精确合入`main@5fee88a3ff4d3803288c3c79e4c38498336b39ed`；original/exact-main Public CI
与Browser Smoke均为attempt 1 SUCCESS，fresh P1 API与四个raw/API/exact-Git目标、independent reconciliation及finite
closeout全部闭合。因此合同0.2已`FROZEN`且私有source实现获准。fresh CONTROL LOOP从该exact main另建
[实现候选](docs/439-r1-public-render-owned-browser-lifecycle-correction-implementation-candidate.md)：每个production session
无条件绑定自己的Playwright driver与原绝对deadline，normal cleanup取消guard，阻塞cleanup由driver containment释放；identity、
termination与guard residue全部fail closed。双Python normal/`-O` plugin full suite各189/189 PASS，wheel-only真实Chromium
5秒负向链在10秒上限内返回且owned process-tree零残留；proof脚本的`poll()`与过窄cleanup oracle错误按原attempt保留。
PR #501现已把该候选精确合入`main@36edc5119a41573be95cc3fd7c4fd0e8ff307cc7`；original/exact-main Public CI与
Browser Smoke均为attempt 1 SUCCESS，fresh exact-source wheel负生命周期、P1 API、五个raw/API/exact-Git目标、independent
reconciliation与finite closeout全部闭合。因此doc439最多成为`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED /
READBACK_QUALIFIED / NOT_FROZEN`。后继PR #502又使独立
[source冻结发布](docs/440-r1-public-render-owned-browser-lifecycle-correction-implementation-freeze-publication.md)完成original/exact-main双门、
fresh negative lifecycle、P1与六目标raw-byte readback、independent reconciliation及finite closeout，所以
`P2_PUBLIC_RENDER_OWNED_BROWSER_LIFECYCLE_CORRECTION_IMPLEMENTATION_FROZEN`已经生效。

fresh CONTROL LOOP没有把source freeze外推成public-product恢复：公开0.1.0不含修正，doc437仍未资格化。发行前复核还发现
修正后的P2 Evidence继续写`collector_version=0.1.0`，而distribution/API provenance已进入`0.1.1.dev0`；这违反“实现版本属于
provenance、规范化语义才进入facts digest”的冻结边界。PR #503已经使
[0.1.1维护发行与P2 provenance对齐合同](docs/441-r1-github-evidence-0-1-1-maintenance-release-and-p2-provenance-contract.md)
完成original/exact-main双门、fresh installed P1与四目标raw-byte readback、independent reconciliation及finite closeout；合同0.1现已
`FROZEN`，只授权从新的exact main另建release-preparation candidate。首次候选PR #504的original Public CI
`44674570733` attempt 1有13/15 job成功，但双Python wheel-only门发现candidate wheel已是0.1.1、CI仍要求
`__version__ == '0.1.1.dev0'`，因此PR已关闭且未合并，不允许rerun洗白。fresh CONTROL LOOP现从未变化的exact main重建
[0.1.1维护发行准备successor](docs/442-r1-github-evidence-0-1-1-maintenance-release-preparation-candidate.md)：除既有
distribution/import/P1/P2 provenance、发行工具与直接回归外，只把wheel-only exact acceptance binding同步到0.1.1；
normalization/facts/coverage/Core/P3/R1语义和已冻结browser lifecycle不变。当前仍无0.1.1 tag、Release或公开资产，doc437
recovery、Manifest 0.2与global composition继续停止。

首个本地successor随后固定为`2f61c0051c3a87320bd6804ebf62e17502fc9b3d`，但pre-PR复核发现发行工具仍只接受历史
Public CI `jobs=11`，会拒绝当前冻结门要求的`15/15` exact-main事实；该commit已停止、未推送且不具资格。final successor
只新增精确`jobs=15` validator、fixture与旧11拒绝回归，仍须从头重做全部资格门，不能继承`2f61c005...`的本地PASS。

PR #505随后使final successor完成original Public CI 15/15并精确合入`main@8075d61352b8f4719e625b0c48be3b6e941da6d8`；
new exact-main Public CI与Browser Smoke也为attempt 1 SUCCESS（15/15、1/1）。fresh exact-main双Python base/sdist/render
矩阵与blocked-cleanup负链均PASS，但Python 3.10唯一formal attempt 1的P1 repository probe三次均为
`NETWORK_ERROR / coverage=ERROR`；同session P2 Render为`COMPLETE`仍不能替代paired P1完整性，P3/Core未执行，Python 3.13
formal未启动。底层原因保持`UNKNOWN`，没有rerun、tag、Release或公开资产。fresh CONTROL LOOP现建立独立
[exact-main formal失败边界](docs/443-r1-github-evidence-0-1-1-release-preparation-exact-main-formal-failure-boundary.md)，只保存并
归层失败；它自己的完整资格链闭合以前不启动recovery successor。

PR #506随后使该failure boundary完成original/exact-main双门、fresh installed P1、README/doc442/doc443/milestones
raw/API/exact-Git readback、独立reconciliation与finite closeout，因此doc443现在是`AUDITED / QUALIFIED_HISTORY`；PR #505的
formal失败与`underlying_cause=UNKNOWN`保持不变。fresh CONTROL LOOP从新exact main建立
[发行准备资格恢复发布](docs/444-r1-github-evidence-0-1-1-release-preparation-qualification-recovery.md)：不修改runtime或oracle，
而是以fresh build、新Plan、两个独立collection session重新完成双Python installed-product formal、Core-only复算、candidate asset与
pre-tag核账。PR #507已使该恢复发布完成完整资格链，并授权从`main@f65b611749fe668c1dbba4d5b972c1221d76bf60`
重建final assets。受保护annotated tag `github-evidence-v0.1.1`、non-Latest Release `453384323`与四项公开资产已经串行创建；
fresh anonymous下载、双Python base/sdist/render、normal P2、blocked-cleanup负链、uninstall/Core-only、独立reconciliation与
271-artifact finite closeout全部PASS。新的
[公开发行与读回事实](docs/445-r1-github-evidence-0-1-1-public-release-readback-facts.md)只发布这些已经发生的事实；它自己的
完整资格链闭合以前，0.1.1仍不能在项目状态中标记为`RELEASED / MAINTENANCE_FROZEN`。

PR #508随后使doc445完成original/exact-main双门、fresh P1与七目标raw/API/exact-Git readback、independent
reconciliation、62-artifact finite closeout与post-closeout integrity。第一次fresh P1的
`coverage=ERROR / facts.commit=null`和旧adapter保存failure时的`AttributeError`永久保留；successor使用新的formal identity闭合，
因此`GITHUB_EVIDENCE_0_1_1_RELEASED / PUBLIC_READBACK_COMPLETE / MAINTENANCE_FROZEN`现已生效。

PR #509又把
[doc437读回资格恢复](docs/446-r1-picomatch-advisory-withdrawal-workbench-audit-readback-qualification-recovery.md)
以`base=844385457663dc95fc310a1b961aa6f4ec218d84 / head=2f180b6fba3f0016bc5a060bb9692268a59156cb /
tree=5647a18ff1322bde7f0a0698ad5b545a257dfafd`精确合入
`main@0dcfc3ac2728740bd3bf5dc3835ee2dc812ba299`。original Public CI `44873023942`、exact-main Public CI
`44876605904`与Browser Smoke `44876605956`均为attempt 1 SUCCESS（15/15、15/15、1/1）；fresh public
Core 0.13.0与GitHub Evidence 0.1.1 installed-product P1/P2 formal、六目标raw-byte observation、independent
reconciliation与finite closeout全部PASS。因此doc437现在是`AUDIT_SOURCE_RECOVERY_AUDITED / QUALIFIED_HISTORY`；
#498 original Workbench失败、公告撤回后的首个stale observation与doc437 first formal lifecycle失败继续保持原identity。

fresh CONTROL LOOP从该exact main重新核对冻结Manifest 0.2合同、当前carrier source与八个live world，并使
[Manifest 0.2 private implementation feasibility successor审计](docs/447-r1-review-derivation-manifest-0-2-private-implementation-feasibility-successor-audit.md)
完成original PR、protected merge、new exact-main双门、fresh public installed-product readback、independent reconciliation与finite
closeout；doc447现在是`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。新的
[Manifest 0.2 private implementation授权发布候选](docs/448-r1-review-derivation-manifest-0-2-private-implementation-authorization-publication.md)
只条件化发布bounded private Schema/fixture/version dispatch/conformance/projector/consumer/publisher施工权，不创建任何产品字节。该publication
自己的完整资格链闭合以前，状态是
`R1_REVIEW_DERIVATION_MANIFEST_0_2_PRIVATE_IMPLEMENTATION_AUTHORIZATION_PUBLICATION_CANDIDATE_NOT_QUALIFIED`，private
implementation仍是`NOT_STARTED / NOT_AUTHORIZED`，global composition与R2–R6继续停止。

**Public Render lifecycle correction source and GitHub Evidence 0.1.1 are frozen. PR #509 independently qualified doc437 without rewriting #498 or the first readback failure; PR #510 independently qualified the Manifest 0.2 feasibility successor. A new docs-only bounded private implementation authorization publication is now the only active candidate. Until its own last gate closes, no Schema, fixture, Manifest runtime, global-composition, public-Review, or R2–R6 authority exists.**

**project-state projection 0.7的独立freeze publication已完成全部最后门，当前状态为`FROZEN`。0.6的先前资格主张仍由exact-source反例重开且未冻结。fresh CONTROL LOOP没有把公开投影冻结偷换成完整Review产品已经成立；doc377因fresh milestones Render截断保持未资格化，doc378只成为readback target correction qualified history。PR #431已使[current-state audit successor](docs/379-r1-application-level-unified-review-coverage-output-admission-current-state-audit-successor.md)成为`CURRENT_STATE_AUDITED_SUCCESSOR / QUALIFIED_HISTORY`。PR #432与#433又分别闭合[最小合同0.1](docs/380-r1-application-level-unified-review-coverage-output-admission-contract.md)及其[冻结发布](docs/381-r1-application-level-unified-review-coverage-output-admission-contract-freeze-publication.md)，因此合同现在是`FROZEN`。PR #434随后使[private implementation feasibility audit](docs/382-r1-application-level-unified-review-coverage-output-admission-private-implementation-feasibility-audit.md)成为`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。PR #435又使[private implementation authorization publication](docs/383-r1-application-level-unified-review-coverage-output-admission-private-implementation-authorization-publication.md)完成全部最后门，因此bounded A–J `PRIVATE_IMPLEMENTATION_ALLOWED`已经生效；这仍不等于实现存在或原工程问题已经解决。首次implementation candidate PR #436的original Public CI在两个Release资产下载路径持续收到HTTP 504后失败，已关闭且未合并；新的[original-gate failure-boundary audit](docs/385-r1-unified-output-admission-implementation-original-gate-failure-boundary-audit.md)只保留并归层该失败，不回填候选资格，也不修改下载恢复oracle。**
PR #437已把doc385精确合入`main@e3c3281cb00f4bcef54ea9512e49d38064305fe6`；original Public CI与Browser Smoke分别
11/11、1/1 SUCCESS，但new exact-main Public CI `42475745171` attempt 1在Python 3.10冻结Core 0.12.2 wheel下载连续三次
15秒`TimeoutError`后耗尽有限恢复预算。因此doc385保持`MERGED / NOT_QUALIFIED`，fresh readback没有启动。新的
[exact-main qualification failure-boundary audit](docs/386-r1-unified-output-admission-failure-boundary-exact-main-qualification-audit.md)
只保存#437的新失败identity与最小后继责任；它不回填#436/#437，也不修改下载器、预算、required gate或runtime。
PR #438已经把doc386精确合入`main@ce9fa08aa62b0ffd3a87c8e4d8f61b9e49ce3d5e`，并完成original/exact-main
Public CI 11/11、Browser Smoke 1/1、fresh README/doc385/doc386 readback、独立reconciliation与finite closeout；因此doc386现在是
`EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`，而doc385与#437 failure仍不被回填。新的
[private implementation successor candidate](docs/387-r1-application-level-unified-review-coverage-output-admission-private-implementation-successor-candidate.md)
只从该exact main机械重建bounded private runtime。PR #439的original Public CI为11/11 SUCCESS并精确合入
`main@1b7350ee0adbd028c97954372e9795d98ffbd487`，但new exact-main Public CI `42505545592` attempt 1命中35分钟
outer containment而`CANCELLED`；产品assertion failure未观察，candidate regression与Subject failure未建立，lower cause仍为
`UNKNOWN`，readback/reconciliation没有启动。第一次35→45分钟maintenance PR #440又在Starter观察面真实FAILURE并关闭未合并；
独立successor PR #441才以自己的original/exact-main双门、fresh workflow raw-byte readback、independent reconciliation与finite closeout
资格化为`main@6da3fdd10e28162e05a518663b0553fcd11afe00`。三个world均不回填。fresh CONTROL LOOP已建立
[implementation exact-main qualification recovery 0.1](docs/388-r1-application-level-unified-review-coverage-output-admission-private-implementation-qualification-recovery.md)：
PR #442已经使它在六个implementation/test blob保持不变的`main@bb878885ec58f5bda7a0dad32977a3c3f02c4295`上完成
original/exact-main双门、4项fresh Render formal、2项raw-byte formal、independent reconciliation与finite closeout；因此doc388现在是
`QUALIFICATION_RECOVERY_PUBLICATION_QUALIFIED / QUALIFIED_HISTORY`，固定实现字节是
`IMPLEMENTED / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`。新的
[implementation freeze publication](docs/389-r1-application-level-unified-review-coverage-output-admission-private-implementation-freeze-publication.md)
只条件化发布该bounded private implementation；它自己的完整资格链闭合以前仍是`PUBLICATION_CANDIDATE / NOT_FROZEN`。
PR #418的exact-main Public CI `42211661846` attempt 1在required Python 3.10 Core regression真实失败，没有rerun；
decisive assertion与lower cause仍为`UNKNOWN`。PR #419虽完成自己的original/exact-main双门，但fresh readback又证明
milestones已超过frozen 524288-byte Render window；README/doc367 PASS不能与该`PARTIAL / CONTENT_TRUNCATED`拼成资格。

[文档368](docs/368-r1-public-project-state-projection-0.4-failure-boundary-readback-target-correction-audit.md)已经由PR #420完成
自己的资格链，因此成为dual failure-boundary qualified history。PR #421又把
[successor 0.5 contract](docs/369-r1-public-project-state-projection-successor-0.5-contract.md)精确合入
`main@e132e422706fa96dfa1882587a726b9b48b072c2`；original/exact-main双门、六项fresh Public Render formal、两项
raw/API/Git全字节观察、independent reconciliation与finite closeout全部成立，因此0.5先成为
`QUALIFIED_CANDIDATE / NOT_FROZEN`。独立[freeze publication](docs/370-r1-public-project-state-projection-0.5-freeze-publication.md)
随后由PR #422精确合入`main@7049de0093f5967ea3dcce65d517b5daeea4123f`；original/exact-main双门、fresh
README/project-state/doc369/doc370 formal、两项raw-byte observation、independent reconciliation与finite closeout全部成立，
所以projection/contract 0.5现在是`FROZEN`。#418/#419失败仍保留，doc366、doc367与projection 0.4仍不被回填。

Post-terminal dual-successor private implementation已经由
[implementation freeze publication](docs/371-r1-post-terminal-fact-dual-successor-private-implementation-freeze-publication.md)
的完整资格链固定为`FROZEN`；这只覆盖声明world中的private selector与既有downstream，不恢复global composition authority，也不
授权manifest、Evidence、persistence、public Review或R2–R6。PR #424随后使
[projection 0.6 contract](docs/372-r1-public-project-state-projection-successor-0.6-contract.md)成为
`QUALIFIED_CANDIDATE / NOT_FROZEN`。PR #425/doc373虽已合入且original/exact-main双门全绿，但fresh README diagnostic发现本页仍误称
0.6“尚未资格化”；formal与其他target observation均未开始，因此doc373保持`MERGED / NOT_QUALIFIED / NOT_EFFECTIVE`。
[readback contradiction correction publication](docs/374-r1-public-project-state-projection-0.6-readback-contradiction-correction-publication.md)
随后由PR #426精确合入并取得original/exact-main双门，但fresh exact-main在任何产品observation前又发现
`docs/project-state.md`本体仍把0.6写成`CANDIDATE / NOT_QUALIFIED / NOT_FROZEN`并称“尚未资格化”。因此doc374保持
`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED / NOT_EFFECTIVE`，0.6的semantic qualification被反例重开。
新的[projection 0.7 contract](docs/375-r1-public-project-state-projection-successor-0.7-contract.md)只version这个被击穿的公开投影
semantic boundary；PR #427已经完成local、original PR、protected merge、exact-main双门、六项fresh Render/API/Core formal、
两项raw/API/Git全字节观察、independent reconciliation与finite closeout，所以doc375/projection 0.7现在是
`QUALIFIED_CANDIDATE / NOT_FROZEN`。独立[0.7 freeze publication](docs/376-r1-public-project-state-projection-0.7-freeze-publication.md)
随后由PR #428完成自己的local、original PR、protected merge、exact-main双门、六项fresh Render/API/Core formal、两项
raw/API/Git全字节观察、independent reconciliation与finite closeout，所以projection/contract 0.7现在是`FROZEN`。
[application-level unified Review / Coverage output admission当前状态审计](docs/377-r1-application-level-unified-review-coverage-output-admission-current-state-audit.md)
从该新exact main证明：selector route与两类private downstream result各自成立，但current runtime仍没有同时消费
`OwnedReviewSliceCoverageComposition`与`AdmittedNegativeWorldCoverage`的共同application admission。该首次审计因readback target
错误保持未资格化；后继[readback correction](docs/378-r1-application-level-unified-output-admission-audit-readback-target-correction.md)
与独立[current-state audit successor](docs/379-r1-application-level-unified-review-coverage-output-admission-current-state-audit-successor.md)
分别闭合自己的资格链。fresh CONTROL LOOP据此建立[application output admission最小合同0.1](docs/380-r1-application-level-unified-review-coverage-output-admission-contract.md)，
只冻结private、discriminated、one-shot route/result binding。PR #432已经闭合该candidate自己的local、original PR、protected merge、
exact-main双门、fresh README/doc380 Render formal、AGENTS/milestones raw-byte observation、independent reconciliation与finite
closeout，所以doc380现在是`QUALIFIED_CONTRACT_CANDIDATE / NOT_FROZEN`。独立
[合同冻结发布](docs/381-r1-application-level-unified-review-coverage-output-admission-contract-freeze-publication.md)随后由PR #433精确合入
`main@e6af7c9e011ebd672b534505adf92f97ac325e42`；original/exact-main双门、fresh README/doc380/doc381 formal、
AGENTS/milestones raw-byte observation、independent reconciliation与finite closeout全部成立，所以合同现在是`FROZEN`。
fresh CONTROL LOOP建立[private implementation feasibility audit](docs/382-r1-application-level-unified-review-coverage-output-admission-private-implementation-feasibility-audit.md)；
PR #434已闭合其local、original PR、protected merge、exact-main双门、fresh README/doc381/doc382与raw AGENTS/milestones、
independent reconciliation和finite closeout，因此doc382现在是`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。形式可行性仍不等于
runtime存在或原工程问题已解决。新的[private implementation authorization publication](docs/383-r1-application-level-unified-review-coverage-output-admission-private-implementation-authorization-publication.md)
已经由PR #435完成original/exact-main双门、fresh installed-product readback、independent reconciliation与finite closeout，因此bounded
A–J `PRIVATE_IMPLEMENTATION_ALLOWED`已经生效；runtime在新的candidate被独立资格化并合入以前仍不是主线事实。首次candidate PR #436
的original Public CI run `42468088782` attempt 1在E3 120秒multi-asset lane与Python 3.13的Core 0.12.2单资产lane分别耗尽
HTTP 504恢复预算，Python 3.10被取消；#436已关闭且未合并，没有rerun。新的
[failure-boundary audit](docs/385-r1-unified-output-admission-implementation-original-gate-failure-boundary-audit.md)只审计该资格失败；
candidate regression、subject failure与底层网络根因均未建立，旧候选资格不被后继事实回填。
PR #437随后以original 11/11通过并精确合入`main@e3c3281…`，但exact-main Public CI `42475745171` attempt 1在Python
3.10下载冻结Core 0.12.2 wheel时三次15秒`TimeoutError`后fail closed；Browser Smoke、Python 3.13、Workbench与E3 lanes均
SUCCESS。doc385因此是`MERGED / NOT_QUALIFIED`。新的[文档386](docs/386-r1-unified-output-admission-failure-boundary-exact-main-qualification-audit.md)
只审计这个新exact-main failure；candidate regression、Subject failure、asset digest mismatch与oracle defect均未建立，lower cause
保持`UNKNOWN`。PR #438随后完成自己的11/11 original门、11/11 exact-main门、1/1 Browser门及fresh readback/reconciliation，使doc386成为
qualified history。新的[文档387](docs/387-r1-application-level-unified-review-coverage-output-admission-private-implementation-successor-candidate.md)
从`main@ce9fa08…`重建十文件bounded successor；新四格UAO/focused/full/semantic witness均PASS，但这些仍只是local witness。原工程问题、
当前证明义务与适用世界继续分开。PR #439 exact-main取消、PR #440 original失败与两个`UNKNOWN`保持原identity；独立maintenance
PR #441只资格化45分钟outer containment。PR #442/doc388随后以自己的完整链重新资格化不变实现字节，但不冻结实现，也不解决完整
Review产品问题。doc389因此只承担新的docs-only freeze publication责任，不自动恢复global composition authority。PR #443把doc389
精确合入后，exact-main Public CI `42542428301` attempt 1又在Python 3.10耗尽45分钟outer containment而`CANCELLED`；产品assertion
failure与semantic regression未建立，lower cause仍为`UNKNOWN`，doc389保持merged/not-qualified。独立PR #445只把outer budget
从45提高到55分钟，并以自己的original/exact-main双门、fresh raw workflow readback与independent reconciliation取得maintenance资格。
新的[文档390](docs/390-r1-application-level-unified-review-coverage-output-admission-private-implementation-freeze-qualification-recovery.md)
只重建freeze publication资格，不回填#443，也不改变原工程问题、proof obligation或适用world。
完整施工事实仍以[里程碑索引](docs/milestones.md)及各自 exact evidence 为准。

PR #446已经使doc390完成original/exact-main双门、fresh installed-product readback、independent reconciliation与finite closeout，
因此bounded private implementation现在是`FROZEN`；global composition authority、manifest、same-attempt Evidence、persistence、
public Review与R2–R6仍未授权。后继projection 0.8 candidate PR #447与其first failure-boundary audit PR #448分别在自己的
original Public CI中因冻结Release资产HTTP 504恢复预算耗尽而失败，均已关闭、未合并、未重跑且不具资格。独立PR #449只version
release-asset recovery proof facility，并在`main@6dd0b76184a8739e4930a517f18cb32488c459b3`完成自己的original/exact-main双门与
fresh raw-byte reconciliation；它不回填两个失败或资格化0.8。新的
[dual original-gate failure-boundary recovery audit](docs/391-r1-public-project-state-projection-0.8-dual-original-gate-failure-boundary-recovery-audit.md)
已经由PR #450从独立候选精确合入`main@69c1832a560dc24e0d4ea06f5bd2d4198518accd`，并完成original/exact-main双门、
fresh README/doc391 formal、AGENTS/milestones raw-byte observation、independent reconciliation与finite closeout；因此doc391现在只作为
`DUAL_ORIGINAL_GATE_FAILURE_BOUNDARY_RECOVERY_AUDITED / QUALIFIED_HISTORY`被消费，两个旧失败及lower cause `UNKNOWN`不被回填。

fresh CONTROL LOOP确认current bounded projection仍停在0.7 world，不能准确覆盖#446–#450形成的新事实。因此新的
[projection 0.8 reconstruction contract](docs/392-r1-public-project-state-projection-successor-0.8-reconstruction-contract.md)
只从exact `main@69c1832…`重建docs-only candidate；它不继承PR #447/#448的字节、commit、attempt或资格。PR #451已经把该fresh
candidate精确合入`main@cae001d1dbd58fb319ddaa45e6270cbb67ffa0f3`并完成original/exact-main双门、fresh README/project-state/
doc376/doc390/doc391/doc392 readback、raw AGENTS/milestones observation、independent reconciliation与finite closeout。因此0.8现在是
`QUALIFIED_CANDIDATE / NOT_FROZEN`。doc391 formal observation 1的Render `ERROR`、four coverage reasons、lower cause `UNKNOWN`、
no Core Verdict与后继postprocessor setup error继续保留；formal observation 2的PASS不覆盖或解释它们。新的
[projection 0.8 freeze publication](docs/393-r1-public-project-state-projection-0.8-freeze-publication.md)只条件化发布冻结状态；自己的全部最后门
闭合以前仍是`PUBLICATION_CANDIDATE / NOT_FROZEN`。projection 0.7继续是`FROZEN HISTORICAL`，global composition authority、
manifest、same-attempt Evidence、persistence、public Review与R2–R6仍未授权。

PR #452的完整链已经使projection 0.8与其reconstruction contract成为`FROZEN`。后继same-attempt DerivationEvidence continuity
feasibility candidate PR #453虽在exact source上得到versioned private owner的有界可行结论，但original Public CI run
`42666764972` attempt 1最终为`FAILURE`：已实例化9个job全部SUCCESS，`Acceptance Core freeze on Python 3.10`与
`Starter PASS/FAIL golden path`两个expected job没有形成identity。#453已关闭、未合并、未rerun，lower cause保持`UNKNOWN`；
candidate regression、Subject failure与product assertion failure均未建立。新的
[original-gate failure boundary](docs/395-r1-same-attempt-derivation-evidence-continuity-audit-original-gate-failure-boundary.md)
只检查资格前提、适用域与观察身份；不增加“9/9足够”的例外，不资格化doc394，也不修改workflow或Evidence runtime。

PR #454与#455的独立资格链已经使doc395成为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`、doc396成为
`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`，同时保持PR #453 closed、unmerged、original-gate failed、not-qualified与lower cause
`UNKNOWN`。PR #456又以自己的original/exact-main双门、fresh installed-product readback、raw-byte observation、independent
reconciliation与finite closeout，使
[same-attempt Evidence continuity最小合同候选](docs/397-r1-same-attempt-derivation-evidence-continuity-contract.md)成为
`QUALIFIED_CONTRACT_CANDIDATE / NOT_FROZEN`；它仍不解释或回填PR #453。

后继freeze publication PR #457因Agent在original gate终态前编辑PR body，触发同head `edited` event run与workflow concurrency，
original creation run `42740181591` attempt 1最终`CANCELLED`。#457保持关闭、未合并、not-qualified；第二run不能替代original gate，
product assertion failure没有建立。PR #458已以独立original/exact-main双门、fresh readback、reconciliation与finite closeout使
[original-gate cancellation boundary](docs/399-r1-same-attempt-evidence-continuity-freeze-publication-original-gate-cancellation-boundary.md)
成为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`，但不回填#457。

fresh CONTROL LOOP现从`main@d06c150…`独立建立
[合同冻结恢复发布](docs/400-r1-same-attempt-derivation-evidence-continuity-contract-freeze-publication-recovery.md)。它不复用#457 commit、
doc398或PR metadata；自己的original PR门、protected merge、new exact-main双门、fresh anonymous installed-product readback、独立
reconciliation与finite closeout全部成立前，合同仍未冻结，runtime仍未授权。局部合同不等于全局正确；R1完成后仍须独立检查全局可组合性。

PR #459已完成original 11/11、protected merge与new exact-main 11/11 + 1/1，但doc400唯一formal readback得到API `COMPLETE`、
公开Render HTTP 503 / `PARTIAL`，没有Core Verdict。README、doc397、doc399的formal PASS不能替代该目标，doc400因此保持
`MERGED / NOT_QUALIFIED / NOT_FROZEN`，底层原因仍为`UNKNOWN`。新的
[exact-main formal readback failure boundary](docs/401-r1-same-attempt-evidence-continuity-freeze-recovery-formal-readback-failure-boundary.md)
只保存首败、既有PASS、fail-closed分类与最小恢复边界；不重跑、不弱化oracle、不修改runtime。合同仍未冻结，R1完成后的全局组合检查义务不变。

PR #460已经用自己的original/exact-main双门、fresh README/doc401 formal、AGENTS/milestones raw-byte observations、独立
reconciliation与finite closeout，使doc401成为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`；它没有回填PR #459或解释HTTP 503。
fresh CONTROL LOOP现从`main@07e78c1…`建立
[合同冻结恢复发布 v2](docs/402-r1-same-attempt-derivation-evidence-continuity-contract-freeze-publication-recovery-v2.md)。新publication
取得自己的全部最后门以前，合同仍未冻结、runtime仍未授权；局部合同不等于全局正确，post-R1 global check义务继续独立保留。

PR #461已经把doc402精确合入`main@08ac4eff9e14d7c31e09f963105d84a923021225`。original Public CI
`42887559185`、exact-main Public CI `42893919168`与Browser Smoke `42893919002`均attempt 1 SUCCESS
（11/11、11/11、1/1）。fresh README/doc397/doc399/doc400/doc401/doc402 formal、AGENTS/milestones raw-byte observation、
independent reconciliation与199-artifact finite closeout全部成立；PR #459/doc400的HTTP 503首败与`UNKNOWN` lower cause仍按原identity
保留。因此`R1_SAME_ATTEMPT_DERIVATION_EVIDENCE_CONTINUITY_CONTRACT_FROZEN`现已生效。fresh CONTROL LOOP从新exact main建立
[private implementation feasibility audit](docs/403-r1-same-attempt-derivation-evidence-continuity-private-implementation-feasibility.md)；
该candidate自己的全部最后门以前最多只是local feasibility witness，runtime仍`NOT_STARTED / NOT_AUTHORIZED`，global composition
authority仍未恢复，R1完成后的独立global check义务不变。

PR #462已经把doc403精确合入`main@ffe57f80d3c0eef85dcb5ad39753a0d7a1abbb11`。original/exact-main Public CI与Browser
Smoke均attempt 1 SUCCESS；fresh README/doc397/doc402/doc403各有唯一qualifying formal PASS，AGENTS/milestones raw-byte observation、
independent reconciliation与172-artifact finite closeout也已闭合。README formal #1的anonymous API rate exhaustion ERROR、PR #459/doc400
HTTP 503与更早的original-gate失败仍保持原identity，不被后继PASS回填。因此doc403现在是`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。
fresh CONTROL LOOP从该exact main建立
[private implementation authorization publication](docs/404-r1-same-attempt-derivation-evidence-continuity-private-implementation-authorization-publication.md)；
它自己的全部最后门闭合以前，bounded A–J authority仍未生效，runtime仍未开始，全局composition检查仍只在R1完成后独立进行。

PR #463已经把doc404精确合入`main@b5ff07e03630d57060384883d28a49dc57bdf0df`。original Public CI
`42981105555`、exact-main Public CI `42986054505`与Browser Smoke `42986054537`均attempt 1 SUCCESS
（11/11、11/11、1/1）；fresh README/doc397/doc402/doc403/doc404 installed-product readback、AGENTS/milestones raw-byte
observation、independent reconciliation与finite closeout全部闭合。因此bounded private implementation authority已经生效，但global
composition authority仍未恢复。fresh CONTROL LOOP从该exact main建立
[same-attempt continuity private implementation candidate](docs/405-r1-same-attempt-derivation-evidence-continuity-private-implementation-candidate.md)：
四格semantic projection逐字节一致，focused四格各152/152，完整Review Attention四格各674/674；全部预资格缺陷与测试设施失败按
原identity保留。本文仍只是未合入、未exact-main验证、未readback资格化、未冻结的implementation candidate；R1完成后的独立人类+AI
全局组合检查义务不变。

PR #464随后把doc405 private implementation candidate精确合入`main@a41b8ba3575419e754099725b5e1616af6cd1af4`。original与
exact-main Public CI均11/11 SUCCESS，但exact-main Browser Smoke `43040847817` attempt 1在安装Chromium时遇到Ubuntu mirror DNS
setup failure，产品build/smoke没有启动，lower cause保持`UNKNOWN`；doc405因此`MERGED / NOT_QUALIFIED / NOT_FROZEN`。后继PR #465尝试
建立该Browser failure boundary audit，但其original Public CI `43056337145` attempt 1的Python 3.10 aggregated lane明确超过55分钟job
timeout而`CANCELLED`；#465已关闭、未合并、未rerun，candidate regression与被取消步骤的产品结果均未建立。

[original Public CI timeout failure boundary audit](docs/407-r1-same-attempt-continuity-original-public-ci-timeout-failure-boundary-audit.md)
已经由PR #466的original 11/11、protected merge `272d581cd8fb5e652ee6cd5d1077c45aaf1d442d`、new exact-main 11/11与Browser
1/1、fresh readback、independent reconciliation及finite closeout完整闭合，状态为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`；它不回填
PR #465或doc405。fresh CONTROL LOOP进一步确认15→20→25→30→35→45→55的同一aggregate timeout模型已经重复被suite增长或真实variance
追上，因此新的[Review Attention topology containment maintenance](docs/408-r1-public-ci-review-attention-topology-containment-maintenance.md)
不再提高55分钟：它把Python 3.10/3.13 × normal/`-O`四个完整Review Attention suites拆成独立45分钟cells，并让名字不变的既有required
Python checks以`always()`和显式success assertion fail-closed地消费四格结果。PR #467的original/exact-main Public CI均15/15，Browser
Smoke 1/1，fresh readback、reconciliation与finite closeout全部闭合，因此该topology maintenance已经`FROZEN`；它仍不资格化doc405。

fresh doc406 recovery PR #468的三格Review Attention成功，但Python 3.10 `-O`在`DEC-001`第四个negative world产生1个ERROR，新的required
barrier正确fail closed；#468已关闭、未合并、未rerun，lower cause保持`UNKNOWN`。当前
[semantic fixture clock correction](docs/409-r1-same-attempt-continuity-dec001-semantic-fixture-clock-correction.md)不再提高60秒fixture budget，
只把`DEC-001`的纯语义证明从host wall time解耦；真实deadline/cancellation oracle与全部runtime bytes不变。PR #469的original Public CI
`43651437482`与exact-main Public CI `43654317129`均15/15 SUCCESS，Browser Smoke `43654317045`为1/1 SUCCESS；fresh readback、
independent reconciliation `13e54d9f1f55c68118d2392cc191edf084b344c2e902b78421bf3ff67aa80ea3`、140-artifact closeout
`9b5cac60266ae8264ca12472aa83d33f9acbb76979897a22a8d1147885e79c64`与finite integrity
`bd6c6e492768a62a17a8399da94d46083b3e7a6fa112daae865a8540ccd8941f`全部闭合，因此该correction已经`FROZEN`。milestones
diagnostic #1的`PARTIAL / CONTENT_TRUNCATED`与README formal #1的anonymous rate exhaustion ERROR保持原identity。

fresh CONTROL LOOP从`main@e17f7e6f42f715b1a478390cfcce7b5cc3e0a7e7`独立重建
[doc406 Browser首败边界审计 recovery v2](docs/406-r1-same-attempt-continuity-private-implementation-exact-main-browser-smoke-failure-boundary-audit.md)。
它只条件化发布PR #464 `43040847817`的失败identity、资格影响与`UNKNOWN` lower cause；不得复用PR #465/#468的commit、attempt或资格，
不得把doc408/doc409的后继成功写成首败已修复。该candidate自己的完整资格链闭合以前仍是`RECOVERY_V2_CANDIDATE / NOT_QUALIFIED`，
doc405保持`MERGED / NOT_QUALIFIED / NOT_FROZEN`。

PR #471随后把doc410资格恢复publication精确合入`main@ca4fe8bc7ef8ab47f675efa3adf02f02265cded5`。original与exact-main
Public CI均15/15 SUCCESS，Browser Smoke为1/1 SUCCESS；fresh doc405/doc406/doc409/doc410 Render与README/AGENTS/milestones/
六个source-test raw/API/exact-Git observations、independent reconciliation及finite closeout全部闭合。README line 887 marker不在GitHub
冻结Render窗口内的diagnostic、首次摘要抄写setup error与所有旧失败仍按原identity保留；raw bytes没有冒充Render completeness。因此doc405
现在是`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`。fresh CONTROL LOOP建立独立
[same-attempt DerivationEvidence continuity private implementation freeze publication](docs/411-r1-same-attempt-derivation-evidence-continuity-private-implementation-freeze-publication.md)；
该publication自己的最后门闭合以前，`FROZEN`不生效，global composition、manifest/public Review与R2–R6仍未授权。

**工程验收 · 证据核验 · 本地优先 · 插件扩展 · 结果可复查**

[![Public CI](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/ci.yml/badge.svg)](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/ci.yml) [![Browser Smoke](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/browser-smoke.yml/badge.svg)](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/browser-smoke.yml) [![Python 3.10 and 3.13](https://img.shields.io/badge/Python-3.10%20%7C%203.13-3776AB?logo=python&logoColor=white)](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/ci.yml) [![Core v0.13.0](https://img.shields.io/badge/Core-v0.13.0-0B4B50)](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0) [![GitHub Evidence v0.1.0](https://img.shields.io/badge/GitHub%20Evidence-v0.1.0-6F42C1?logo=github)](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.0) [![License](https://img.shields.io/github/license/NoctilumeDev/VeriTrail)](LICENSE)

## 看一个例子

**CI全绿，为什么仍然不能宣布交付？**

事先封存的验收条件要求：在真实浏览器中打开首页，点击指定入口后显示预期页面，并保留对应证据。

这次只运行了单元测试。测试全部通过，CI显示绿色，但约定的浏览器检查没有执行。

验迹不会拿已有测试的成功，代替缺失的浏览器证据。在这个只有缺证的示意案例中，结果应是 `PENDING`（尚待补证），而不是 `PASS`。

**已运行的检查通过，不等于约定的验收义务全部得到证明。**

测试和CI可以产生证据，也可以承载这套流程；验迹负责按照封存规则计算验收结论，最终是否交付仍由人决定。

条件是否完整、证据来源是否可靠，仍要结合具体项目复查。

## 十秒认识 VeriTrail

[![验迹的核验路径：先约定检查条件，收集实际证据，按原条件核验，保存结论与依据供人复查](docs/assets/veritrail-at-a-glance.svg)](docs/assets/veritrail-at-a-glance.svg)

[打开大图](docs/assets/veritrail-at-a-glance.svg)

**接下来：** [亲手试一次](START_HERE.md) · [查看目前支持什么](#已交付能力与边界) · [了解扩展方向](#系统家族与未来边界) · [阅读技术文档](#阅读路径)

## 已交付能力与边界

<details>
<summary><strong>已有功能与使用入口</strong></summary>

## 选择入口

| 我现在要做什么 | 从这里进入 | 你会得到什么 |
| --- | --- | --- |
| 十分钟认识验迹 | [从这里开始](START_HERE.md) | 同一预注册标准下的一次真实 `PASS` 和一次故意 `FAIL` |
| 接入一个本地 Web 项目 | [Starter 0.2.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/starter-v0.2.0) | 有界 `single-webapp` / `static-site` 草案；保持 `DRAFT / NOT SEALED` |
| 用 AI 协助填写合同 | [Authoring Skill 0.2.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/authoring-skill-v0.2.0) | 有限 Preset 识别、缺失信息追问和候选草案；不封存、不裁决 |
| 直接使用稳定内核 | [Core 0.13.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0) | Plan、Evidence、四 Verdict、Acceptance Bundle、合成首跑与本地只读 Workbench |
| 采集公开 GitHub 事实 | [GitHub Evidence Plugin 0.1.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.0) | 只读 API / Public Render Evidence 与 Core handoff |


Core 的 M0–M14 已形成单机可验证闭环，覆盖 sealed Plan、资源预检、真实 Chromium Evidence、只读
Workbench、不可变 Catalog、同计划比较、四角色配对、批次矩阵、可信有界命令、完整项目自举、真实
项目链路与最终发布。每项能力只对其冻结合同中的环境、拓扑与威胁边界成立。

### M0–M14 能力索引

| Milestone | Capability | Status |
| --- | --- | --- |
| M0 | 封存计划、证据导入与确定性裁决 | `FROZEN` |
| M1 | 启动前资源与环境预检 | `FROZEN` |
| M2 | 有界真实 Chromium 证据 | `FROZEN` |
| M3 | 只读 Vue 证据工作台 | `FROZEN` |
| M4 | 本地 Run Catalog 与轻量自举 | `FROZEN` |
| M5 | 有界运行编排与静态目标生命周期 | `FROZEN` |
| M6 | 同计划复跑确定性比较 | `FROZEN` |
| M7 | 预注册四角色配对反事实分析 | `FROZEN` |
| M8 | 全因子批次矩阵与固定种子扰动 | `FROZEN` |
| M9 | 受控项目命令执行 | `FROZEN` |
| M10 | 有界完整项目自举 | `FROZEN` |
| M11 | 真实项目功能全链路 | `FROZEN` |
| M12 | Palace Evidence Workbench | `FROZEN` |
| M13 | 系统与分层代码质量终审 | `FROZEN` |
| M14 | 整改后终局复验与发布收束 | `FROZEN / RELEASED` |

移动端历史连续性反例已在
[M12 Workbench 历史连续性维护合同](docs/232-m12-workbench-history-continuity-maintenance-contract.md)
中显式重开最小 `L0_PRESENTATION + BOUNDED_L1_COMPONENT` 边界。它当前只是独立维护候选；历史
`m12-v0.13.0`、Core、Evidence、Catalog 与 Verdict 冻结事实均未改变。

## 开始使用

第一次接触请优先走 [START_HERE](START_HERE.md) 的十分钟 PASS / 故意 FAIL 黄金路径。下面是源码
工作区的最小 Core 入口；浏览器采集和 Windows 受控进程能力保持可选安装。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install --editable ".[browser,command-windows]"
.\.venv\Scripts\python.exe -m playwright install chromium
```

封存一个最小计划并计算 Run：

```powershell
.\.venv\Scripts\veritrail.exe seal `
  --plan examples\minimal\plan.json `
  --output artifacts\m0-sealed-plan.json

.\.venv\Scripts\veritrail.exe evaluate `
  --plan artifacts\m0-sealed-plan.json `
  --evidence examples\minimal\evidence-pass.json `
  --run-id my-first-run `
  --output artifacts\my-first-run
```

开发者需要复现 Public CI、Starter、Authoring Skill、Workbench 或发布资产时，请按
[贡献指南](CONTRIBUTING.md)和[里程碑索引](docs/milestones.md)中的对应合同运行完整矩阵；首页不复制整套
发布门禁命令。

</details>

## 系统家族与未来边界

<details>
<summary><strong>扩展构想与研究状态</strong></summary>

## 当前状态

已有产品、内部机制与候选问题分别列出；下面是成熟度摘要，不把路线图当成实现证据。
完整状态标识、资格链与保留失败见[首页工程记录保留页](docs/readme-engineering-records.md#精确状态与施工记录)及[里程碑索引](docs/milestones.md)。

### 已交付产品

- **Core / M**：计划、证据、运行、裁决与不可变 Bundle。当前为 `v0.13.0 RELEASED / MAINTENANCE_FROZEN`，M0–M14 已冻结。见[发布事实](docs/106-core-v0.13.0-release-readback-facts.md)。
- **Entry / E**：Starter 与 Authoring Skill `0.2.0 RELEASED`，只生成并校验草案。见[入口层发布说明](docs/70-entry-layer-e3-0.2-release-notes.md)。
- **Platform / P**：观察外部平台事实。GitHub Evidence `0.1.0` 已发布；其他平台仍为候选，插件不成为新的事实中心。见[插件合同](docs/78-github-evidence-plugin-contract.md)与[发布读回](docs/108-p4-github-evidence-release-readback-facts.md)。

### 研究与候选方向

- **Review / R — 源码审查辅助**：确定性源码事实、语义切片与未来注意力提案。部分 private 机制已冻结，完整产品未发布。
  Parse private A–H 与 Parse → Fact consumer private A–J 已冻结，完整 Review 产品仍未发布。
  [Fact 当前状态再审计](docs/251-r1-fact-projection-fulfillment-current-state-audit.md)已完成自己的资格链；
  [完整 Fact 全集与履责最小合同](docs/252-r1-fact-projection-universe-and-fulfillment-contract.md)已由
  [独立冻结发布](docs/253-r1-fact-projection-fulfillment-contract-freeze-publication.md)闭合为 frozen 事实；
  [私有实现可行性审计](docs/254-r1-fact-projection-fulfillment-private-implementation-feasibility-audit.md)已闭合为 qualified history。
  [私有实现授权发布](docs/255-r1-fact-projection-fulfillment-private-implementation-authorization-publication.md)的最后门已闭合，
  fresh CONTROL LOOP 与独立阶段确认后进入的[完整 Fact 私有实现候选](docs/256-r1-fact-projection-fulfillment-private-implementation-candidate.md)
  已由[独立冻结发布](docs/257-r1-fact-projection-fulfillment-private-implementation-freeze-publication.md)闭合为 frozen
  upstream。[Fact → Coverage handoff 当前状态审计](docs/258-r1-fact-to-coverage-same-attempt-handoff-current-state-audit.md)
  已闭合为 qualified history；[最小 handoff 合同](docs/259-r1-fact-to-coverage-same-attempt-handoff-contract.md)
  已由[独立冻结发布](docs/260-r1-fact-to-coverage-handoff-contract-freeze-publication.md)闭合为 frozen 事实；
  [私有实现可行性审计](docs/261-r1-fact-to-coverage-handoff-private-implementation-feasibility-audit.md)已完成自己的资格链；
  [私有实现授权发布](docs/262-r1-fact-to-coverage-handoff-private-implementation-authorization-publication.md)的最后门已闭合，
  fresh CONTROL LOOP 后进入的[私有实现候选](docs/263-r1-fact-to-coverage-handoff-private-implementation-candidate.md)
  已由[独立冻结发布](docs/264-r1-fact-to-coverage-handoff-private-implementation-freeze-publication.md)闭合为 frozen upstream；
  [ReviewSliceSet / Coverage composition 状态审计](docs/265-r1-review-slice-set-coverage-composition-current-state-audit.md)
  与[composition precontract audit](docs/266-r1-review-slice-set-coverage-composition-precontract-audit.md)均已完成自己的资格链；
  [composition qualification 最小合同](docs/267-r1-review-slice-set-coverage-composition-qualification-contract.md)
  已由[独立冻结发布](docs/268-r1-review-slice-set-coverage-qualification-contract-freeze-publication.md)闭合为 frozen 事实。
  [vocabulary correction 状态审计](docs/269-r1-review-slice-set-coverage-vocabulary-correction-current-state-audit.md)
  已成为 qualified history；[vocabulary correction 最小合同](docs/270-r1-review-slice-set-coverage-vocabulary-correction-contract.md)
  已由[独立冻结发布](docs/271-r1-review-slice-set-coverage-vocabulary-correction-contract-freeze-publication.md)闭合为 frozen
  事实。[Schema correction 可行性审计](docs/272-r1-review-slice-set-coverage-schema-correction-feasibility-audit.md)
  已成为 qualified history；[Schema correction 最小合同](docs/273-r1-review-slice-set-coverage-schema-correction-contract.md)
  已由[独立冻结发布](docs/274-r1-review-slice-set-coverage-schema-correction-contract-freeze-publication.md)闭合为 frozen 事实。
  #317 的旧审计候选没有取得资格；Browser fixture resource-isolation maintenance 完整闭合后，fresh CONTROL LOOP 从
  `main@5b0ba6d…` 重新生成的[root-binding 状态审计](docs/279-r1-review-slice-set-coverage-schema-root-binding-current-state-audit.md)
  已成为 qualified history。它证明 projection-blocked handoff保留 `fact_set = null`，而 frozen CoverageLedger root仍要求
  `fact_set_digest`。[root-binding correction 前合同审计](docs/280-r1-review-slice-set-coverage-root-binding-correction-precontract-audit.md)
  已成为 qualified history，进一步证明 Fact / Relation / ReviewSlice 三段 qualified absence 与 manifest negative-world topology
  是不同 seam。[root-binding correction 最小合同候选](docs/281-r1-review-slice-set-coverage-root-binding-correction-contract.md)
  已在 `main@e0de755…` 完成自己的资格链，并由
  [独立冻结发布](docs/282-r1-review-slice-set-coverage-root-binding-correction-contract-freeze-publication.md)闭合为 frozen
  事实。fresh CONTROL LOOP 进入的
  [CoverageLedger 0.3 child Schema / conformance 可行性审计](docs/283-r1-review-coverage-ledger-0-3-schema-conformance-feasibility-audit.md)：
  已完成自己的资格链，只证明有限 child shape、versioned conformance 与 private history inputs 可行。
  [独立实现授权发布](docs/284-r1-review-coverage-ledger-0-3-schema-conformance-implementation-authorization-publication.md)
  的最后门已经闭合，`ALLOWED` 已生效；fresh CONTROL LOOP 后进入的
  [Schema / conformance 私有实现候选](docs/285-r1-review-coverage-ledger-0-3-schema-conformance-implementation-candidate.md)
  只实现 bounded A–J，现已合入并完成 exact-main、fresh 产品读回与独立对账；
  [独立冻结发布](docs/286-r1-review-coverage-ledger-0-3-schema-conformance-implementation-freeze-publication.md)
  的最后门已经闭合，private child implementation现已 frozen；fresh CONTROL LOOP 进入的
  [ReviewSliceSet / Coverage composition 私有实现可行性审计](docs/287-r1-review-slice-set-coverage-composition-private-implementation-feasibility-audit.md)
  已完成自己的资格链；
  [独立实现授权发布](docs/288-r1-review-slice-set-coverage-composition-private-implementation-authorization-publication.md)，
  的最后门已经闭合，历史`ALLOWED`已生效。施工前反例随后证明current Fact applicability、Relation domain与exact
  handoff FactSet不存在共同可接受世界，触发doc287停止线；
  [Fact handoff → Relation exact-input interoperability可行性修正审计](docs/289-r1-fact-handoff-relation-exact-input-interoperability-feasibility-correction-audit.md)
  已完成自己的资格链。
  [same-policy / full-FactSet / per-product correction最小合同候选](docs/290-r1-fact-handoff-relation-exact-input-interoperability-correction-contract.md)
  已在`main@33b4aa37…`完成候选资格；
  [独立冻结发布](docs/291-r1-fact-handoff-relation-exact-input-interoperability-correction-contract-freeze-publication.md)
  随后在`main@0e325016…`闭合自己的original/exact-main门、fresh README/doc290/doc291/milestones读回与独立对账，
  correction contract现已frozen。fresh CONTROL LOOP随后发现其§5把Fact stage owner写成仓库中不存在的
  `review-fact-derivation`，而当前Fact runtime实际只承认required `python-ast`与optional `python-ast-advisory`；
  [stage applicability capability identity修正审计](docs/293-r1-fact-relation-stage-applicability-capability-identity-correction-audit.md)
  已在`main@0dd06e0e…`完成exact-main双门、fresh README/doc293/milestones读回与独立对账，形成qualified history；
  [stage-owner identity修正合同候选](docs/294-r1-fact-relation-stage-applicability-capability-identity-correction-contract.md)
  只把parent与stage-applicability function提升为`/0.2`，以actual capability identities建立跨stage无遗漏、无重叠的ownership
  partition。该候选已在`main@289b4962…`完成exact-main双门、fresh README/doc294/milestones读回与独立对账；
  [独立冻结发布](docs/295-r1-fact-relation-stage-applicability-capability-identity-correction-contract-freeze-publication.md)
  已在`main@b293b263…`完成自己的original/exact-main门、fresh README/doc294/doc295/milestones读回与独立对账，修正合同现已
  frozen。fresh CONTROL LOOP进入的
  [corrected successor私有实现可行性审计](docs/296-r1-fact-relation-corrected-successor-private-implementation-feasibility-audit.md)
  证明exact input与claimed Fact handoff可在原BudgetContext内机械join，现有Relation Provider algorithms可在完整FactSet与
  application-owned obligation assignment下复用；但current Relation domain/request carrier不足，必须增加有限、可区分的private
  successor boundary。本审计已在`main@e8171b93…`完成exact-main双门、fresh产品读回与独立对账，成为qualified history；
  [独立实现授权发布](docs/297-r1-fact-relation-corrected-successor-private-implementation-authorization-publication.md)
  已在`main@cd74cfd8…`闭合自己的original/exact-main门、fresh README/doc296/doc297/milestones读回与独立对账，bounded
  authority曾生效。施工前完整import-form world随后命中doc296/doc297停止线：current Provider只支持top-level、single-alias
  `ast.Import`，不能履行frozen profile对全部`IMPORT_DECLARATION`的责任；
  [Provider import-form conformance修正可行性审计](docs/298-r1-relation-provider-import-form-conformance-correction-feasibility-audit.md)
  已在`main@85bb228…`完成exact-main双门、fresh README/doc298/milestones读回与独立对账，成为qualified history。
  [最小修正合同候选](docs/299-r1-relation-provider-import-form-conformance-correction-contract.md)
  冻结完整import-form universe、versioned CPython 3.10.6 occurrence语义、AST occurrence与authoritative Fact双向核账、
  complete assignment execution、legacy ordinal/bytes兼容与fail-closed边界；它已在`main@79be6a2…`完成exact-main双门、
  fresh README/doc299/milestones读回与独立对账，成为qualified contract candidate。当前
  [独立冻结发布](docs/300-r1-relation-provider-import-form-conformance-correction-contract-freeze-publication.md)
  已在`main@68e6fa0…`闭合original/exact-main门、fresh README/doc299/doc300/milestones读回与独立对账，correction
  contract现已frozen。fresh CONTROL LOOP进入的
  [corrected Provider successor私有实现可行性审计](docs/301-r1-relation-provider-import-form-conformance-corrected-successor-private-implementation-feasibility-audit.md)
  证明一个versioned private binding、3.10 occurrence projection、双向Fact核账与legacy-compatible ordinal可以复用现有
  request/canonicalizer/qualification primitives。该candidate由PR #346合入`main@bd0cb983…`，但new exact-main Public CI
  `39321768248` attempt 1的required Starter job命中`net::ERR_NO_BUFFER_SPACE`并以10/11 FAILED终结；original failure与
  Artifact保持，fresh产品读回没有启动，feasibility未取得资格。[exact-main资格失败边界审计](docs/302-r1-relation-provider-import-form-successor-feasibility-exact-main-qualification-failure-boundary-audit.md)
  已在`main@869e819…`闭合original/exact-main门、fresh README/doc302/milestones读回与独立对账，成为qualified history；
  它不重开正确工作的Browser分类、required lane或oracle，也不把后继PASS回填#346。fresh CONTROL LOOP现在进入
  [独立feasibility恢复候选](docs/303-r1-relation-provider-import-form-conformance-corrected-successor-private-implementation-feasibility-recovery.md)：
  它以#346失败与doc302 closeout为新增资格输入，在current exact main重新执行semantic audit并承担完整独立资格链。旧授权历史仍不可消费；
  该候选已由PR #348合入`main@0f0c93a…`，并完成original/exact-main门、fresh README/doc303/milestones读回与独立对账，现为
  qualified feasibility history。随后
  [独立实现授权发布](docs/304-r1-relation-provider-import-form-conformance-corrected-successor-private-implementation-authorization-publication.md)
  由PR #349合入`main@4411c02c…`，original/exact-main门、fresh README/doc303/doc304/milestones读回与独立对账全部闭合，
  bounded private Provider successor A–J authority现已生效。fresh CONTROL LOOP进入
  [private implementation candidate](docs/305-r1-relation-provider-import-form-conformance-corrected-successor-private-implementation-candidate.md)：
  它以versioned private identity实现完整import-form occurrence、双向Fact核账、per-path MODULE closure、完整assignment与legacy-compatible
  ordinal，并在Python 3.10 / 3.13 × normal / `-O`完成focused/full regressions与semantic comparison。该candidate已由PR #350合入
  `main@b4438d29…`，original/exact-main门、fresh README/doc305/milestones读回与independent reconciliation全部闭合，现为
  `IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`。当前
  [独立冻结发布](docs/306-r1-relation-provider-import-form-conformance-corrected-successor-private-implementation-freeze-publication.md)
  已在`main@6cbd7ae…`闭合original/exact-main门、fresh README/doc305/doc306/milestones读回与独立对账，corrected Provider
  successor private implementation现已frozen。fresh CONTROL LOOP进入
  [Fact handoff → Relation corrected successor authority recovery当前状态审计](docs/307-r1-fact-relation-corrected-successor-authority-recovery-current-state-audit.md)
  已在`main@2a461ad…`闭合original/exact-main门、fresh README/doc307/milestones读回与independent reconciliation，成为
  `CURRENT_STATE_AUDITED / QUALIFIED_HISTORY`；匿名额度耗尽的README formal #1完整保留，reset后的fresh formal #2才取得PASS。
  [独立authority recovery publication](docs/308-r1-fact-relation-corrected-successor-authority-recovery-publication.md)
  已由PR #353合入`main@aabab17…`，original/exact-main门、fresh README/doc307/doc308/milestones读回、independent reconciliation
  与finite closeout全部闭合，bounded private implementation authority现已生效。fresh CONTROL LOOP进入
  [private transition implementation candidate](docs/309-r1-fact-handoff-relation-corrected-successor-private-transition-implementation-candidate.md)：
  它在同一sealed Policy、完整Fact handoff与original live BudgetContext上构造冻结stage ownership、per-product closure、三类total Fact
  partition与complete successor obligation universe，复用冻结的import-form Provider并独立核对assignment、terminal与same-attempt
  provenance。该candidate已由PR #354精确合入`main@eadccc6…`；original/exact-main门、fresh README/doc309/milestones读回、
  independent reconciliation与finite closeout全部闭合，现为`EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`。首个
  milestones diagnostic的navigation ERROR、后继独立diagnostic COMPLETE与closeout stdout self-capture mismatch均按原身份保留。
  [独立冻结发布](docs/310-r1-fact-handoff-relation-corrected-successor-private-transition-implementation-freeze-publication.md)
  已由PR #355合入`main@e88310c…`，original/exact-main门、fresh README/doc309/doc310/milestones读回、independent
  reconciliation与finite closeout全部闭合，Fact → Relation corrected successor private implementation现已frozen。fresh
  CONTROL LOOP进入
  [ReviewSliceSet / Coverage composition authority recovery当前状态审计](docs/311-r1-review-slice-set-coverage-composition-authority-recovery-current-state-audit.md)：
  新transition admission与continuation保持exact inputs、original context/eligibility和complete RelationSet，但current Slice入口只接受
  legacy `OwnedRelationQualificationContinuation`，对两者均正确fail closed。该审计已由PR #356合入`main@35e99a8…`；
  original/exact-main门、fresh README/doc311/milestones读回、independent reconciliation与finite closeout全部闭合，现为
  `CURRENT_STATE_AUDITED / QUALIFIED_HISTORY`。setup1/2 marker投影问题与setup3的三个formal non-success均按原identity保留。
  fresh CONTROL LOOP进入
  [独立authority recovery publication](docs/312-r1-review-slice-set-coverage-composition-authority-recovery-publication.md)：
  它只条件化授权application-owned、versioned、one-shot的Relation transition → Slice bridge，要求独立重验exact continuation、
  admission/history/inputs/context/eligibility和complete RelationSet，再签发successor Slice authority。该publication已由PR #357
  精确合入`main@3633319…`；original/exact-main门、fresh README/doc311/doc312/milestones读回、independent reconciliation与finite
  closeout全部闭合，新的bounded private implementation authority现已生效。fresh CONTROL LOOP进入
  [ReviewSliceSet / Coverage composition 私有实现候选](docs/313-r1-review-slice-set-coverage-composition-private-implementation-candidate.md)：
  它消费exact one-shot transition continuation，独立重验complete RelationSet和same-attempt live authority，构造完整Slice
  denominator、versioned private ReviewSliceSet与seven-stage CoverageLedger witness。该candidate已由PR #358精确合入
  `main@7ae964f…`；original/exact-main门、fresh README/doc313/milestones读回、independent reconciliation、finite closeout与
  finite integrity全部闭合，现为`EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`。第一次freeze publication PR #359的
  original dependency audit因`vite@8.2.2`命中`GHSA-698v-4r3x-3vcv`而失败，已关闭且未合并；该失败不归因为R1 runtime或docs
  regression，也不允许rerun回填。独立PR #360把Vite更新到8.2.4，并在original/exact-main双门、fresh installed Workbench readback
  与independent reconciliation后合入`main@3d2b230…`。fresh CONTROL LOOP从该新exact main重建
  [独立冻结发布](docs/314-r1-review-slice-set-coverage-composition-private-implementation-freeze-publication.md)已由PR #361合入
  `main@add5a8c…`；original/exact-main双门、fresh README/doc313/doc314/milestones读回、independent reconciliation与finite
  closeout全部闭合，private composition implementation现已frozen。fresh CONTROL LOOP进入
  [manifest negative-world successor可行性审计](docs/315-r1-review-derivation-manifest-negative-world-successor-feasibility-audit.md)：
  它只审 immutable 0.1 topology、八个0.3 root worlds、实际存在文件的presence projection与cross-artifact falsifiers；现已完成
  自己的资格链，成为qualified history。fresh CONTROL LOOP进入
  [manifest negative-world successor最小合同候选](docs/316-r1-review-derivation-manifest-negative-world-successor-contract.md)，
  选择0.2/`COVERAGE` transport、固定role/path/cardinality与独立cross-artifact conformance。该candidate已由PR #363精确合入
  `main@a0dd817…`；original/exact-main双门、fresh README/doc315/doc316/milestones读回、independent reconciliation与
  184-artifact finite closeout全部闭合，现为`QUALIFIED_CONTRACT_CANDIDATE / NOT_FROZEN`。fresh CONTROL LOOP进入
  [独立合同冻结发布](docs/317-r1-review-derivation-manifest-negative-world-successor-contract-freeze-publication.md)；其完整资格链已在
  `main@8cdd613…`闭合，0.2 successor contract现为`FROZEN`。fresh CONTROL LOOP随后进入
  [实现可行性修正审计](docs/318-r1-review-derivation-manifest-negative-world-successor-implementation-feasibility-correction-audit.md)：
  current runtime没有四个Fact阻断world的owned Coverage结果，corrected path也没有same-attempt Evidence carrier；因此
  manifest implementation保持`NOT_STARTED / NOT_AUTHORIZED`，下一最小seam是negative-world Coverage authority recovery审计。
  该审计的资格链已在`main@03b6d49…`闭合。fresh CONTROL LOOP进入
  [negative-world Coverage authority recovery修正审计](docs/319-r1-negative-world-coverage-authority-recovery-audit.md)：normal
  Relation path保留原始`DerivationInputSet`，但只接受`NORMAL_FULFILLED`；0.1 Fact→Coverage handoff能保留Fact终态与digest，
  不能枚举四个Fact阻断world所需的完整Snapshot inventory、Policy scope或证明旁路input属于原始same-attempt object graph。
  [Fact→Coverage exact-input successor私有实现可行性审计](docs/320-r1-fact-to-coverage-exact-input-successor-private-implementation-feasibility-audit.md)
  已在`main@b8a1ecd…`完成original/exact-main双门、fresh README/doc319/doc320/milestones读回、independent reconciliation与
  finite closeout，现为`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。首个live parent input accessor候选仍由required Provider
  failure反例否定；parent-owned terminal validation后交付bound original `DerivationInputSet`的候选成立。fresh CONTROL LOOP进入
  [0.2 successor最小合同候选](docs/321-r1-fact-to-coverage-exact-input-handoff-successor-contract.md)已在
  `main@9727dc3…`完成original/exact-main双门、fresh README/doc320/doc321/milestones读回、independent reconciliation与
  finite closeout，现为`QUALIFIED_CONTRACT_CANDIDATE / NOT_FROZEN`。它冻结五终态、三分母world、original input/object
  seal、shared one-shot、live context与fail-closed边界。fresh CONTROL LOOP进入
  [合同冻结发布](docs/322-r1-fact-to-coverage-exact-input-successor-contract-freeze-publication.md)，并在`main@b2626e8…`
  完成original/exact-main双门、fresh README/doc321/doc322/milestones读回、independent reconciliation与finite closeout；
  `R1_FACT_TO_COVERAGE_HANDOFF_EXACT_INPUT_SUCCESSOR_CONTRACT_FROZEN`已经生效。第一次implementation authorization
  PR #372因Vitest/undici advisory关闭且未合并。独立PR #373修正依赖后合入`main@5aeb53e…`，但其exact-main Public CI
  `40478059827` attempt 1在未改动的Python 3.10 M10正向fixture中观察到`PASS -> FAIL`，因此maintenance保持
  `MERGED / NOT_QUALIFIED`，authorization仍未生效。
  [exact-main资格失败边界审计](docs/324-r1-workbench-vitest-undici-maintenance-exact-main-qualification-failure-boundary-audit.md)
  已在`main@c850332…`完成自己的original/exact-main双门、fresh README/doc324/milestones读回、independent
  reconciliation与finite closeout，现为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`；precise decisive assertion仍保持
  `UNKNOWN_NOT_RETAINED_BY_TEST_OUTPUT`，不回填#372/#373。fresh CONTROL LOOP进入
  [maintenance资格恢复](docs/325-r1-workbench-vitest-undici-maintenance-qualification-recovery.md)已由PR #376精确合入
  `main@ebeb890…`，完成original/exact-main双门、fresh README/doc324/doc325/milestones读回、independent
  reconciliation与finite closeout，现为`MAINTENANCE_QUALIFICATION_RECOVERY_AUDITED / QUALIFIED_HISTORY`；它不解释或
  回填#372/#373。fresh CONTROL LOOP随后建立
  [Fact→Coverage successor私有实现授权恢复发布](docs/326-r1-fact-to-coverage-exact-input-successor-private-implementation-authorization-recovery-publication.md)。
  PR #377的original Public CI `40506198552` attempt 1为11/11 SUCCESS，并以exact head `7c9ba8b…`合入
  `main@310285a…`；Browser Smoke `40510081338` attempt 1为1/1 SUCCESS，但exact-main Public CI
  `40510081408` attempt 1在required Starter job `122222945703`观察到desktop console
  `net::ERR_NO_BUFFER_SPACE`，以10/11 FAILURE终结。既有oracle正确拒绝，精确失败resource与底层host原因均保持UNKNOWN；
  installed-product readback没有启动，文档326保持`MERGED / NOT_QUALIFIED`。fresh CONTROL LOOP进入
  [exact-main资格失败边界审计](docs/327-r1-fact-to-coverage-successor-authorization-recovery-exact-main-qualification-failure-boundary-audit.md)，
  PR #378的original/exact-main双门、fresh README/doc326/doc327/milestones readback、independent reconciliation与finite
  closeout均已闭合；formal README #1额度ERROR继续保留，文档327现为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`，且不
  回填#377。新的
  [authorization recovery successor publication](docs/328-r1-fact-to-coverage-exact-input-successor-private-implementation-authorization-recovery-successor-publication.md)
  已由PR #379完成original/exact-main双门、fresh七目标readback、independent reconciliation与finite closeout，bounded A–I
  `PRIVATE_IMPLEMENTATION_ALLOWED`已经生效。fresh CONTROL LOOP进入
  [private implementation candidate](docs/329-r1-fact-to-coverage-exact-input-successor-private-implementation-candidate.md)：它以
  terminal-bound parent accessor交付原始`DerivationInputSet`与`BudgetContext`，把successor纳入shared one-shot，并在每次
  carrier read重验input seal、canonical bytes、blob map、五digest、source与live context。PR #380已完成original/exact-main
  双门、fresh三目标installed-product readback、independent reconciliation与finite closeout；candidate现为exact-main verified /
  readback qualified但仍未FROZEN。新的
  [implementation freeze publication](docs/330-r1-fact-to-coverage-exact-input-successor-private-implementation-freeze-publication.md)
  已由PR #381完成original/exact-main双门、fresh README/doc329/doc330/milestones读回、independent reconciliation与finite
  closeout；`PRIVATE_IMPLEMENTATION_FROZEN`已经生效，但不创建Coverage producer或恢复旧composition authority。fresh
  CONTROL LOOP进入
  [negative-world Coverage authority recovery exact-input后继审计](docs/331-r1-negative-world-coverage-authority-recovery-after-exact-input-audit.md)：
  0.2 carrier已经关闭doc319的原始input-authority blocker，CoverageLedger 0.3也已有四类负世界语义，但current runtime仍没有消费
  carrier的application-owned Coverage producer/admission；下一最小边界是独立producer合同，而不是重开Ledger或positive composition。新的
  [negative-world Coverage authority recovery合同](docs/332-r1-negative-world-coverage-authority-recovery-contract.md)进一步冻结carrier消费、完整
  denominator、branch-specific absent roots、0.3 candidate、独立复算与same-attempt admission；尤其禁止producer把自己缩小后的
  projections同时交给validation-only conformance来自证。PR #383的完整资格链已在`main@a170489…`使它成为
  `QUALIFIED_CONTRACT_CANDIDATE / NOT_FROZEN`。新的
  [独立合同冻结发布](docs/333-r1-negative-world-coverage-authority-recovery-contract-freeze-publication.md)已由PR #384完成
  original/exact-main双门、fresh四目标readback、independent reconciliation与finite closeout；
  `CONTRACT_FROZEN`已经生效，但runtime仍未授权。fresh CONTROL LOOP进入
  [private implementation feasibility audit](docs/334-r1-negative-world-coverage-authority-recovery-private-implementation-feasibility-audit.md)：
  七个live denominator world、三个common-mode falsifier与既有one-shot/phase-commit primitive证明冻结合同内存在有界实现面；
  PR #385已完成original/exact-main双门、fresh README/doc333/doc334/milestones读回、independent reconciliation与finite
  closeout；保留的Windows path-length、public-render与proof-facility失败均未被后继PASS覆盖。因此doc334现在是
  `FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。fresh CONTROL LOOP进入
  [private implementation authorization publication](docs/335-r1-negative-world-coverage-authority-recovery-private-implementation-authorization-publication.md)：
  PR #386已完成original/exact-main双门、fresh四目标readback、independent reconciliation与finite closeout，因此只在bounded A–J内
  `PRIVATE_IMPLEMENTATION_ALLOWED`已经生效。fresh CONTROL LOOP进入
  [private implementation candidate](docs/336-r1-negative-world-coverage-authority-recovery-private-implementation-candidate.md)：它实现完整
  seven-stage denominator、branch-specific absent roots、独立validator与same-attempt one-shot admission。PR #387已完成original/exact-main
  双门、fresh README/doc336/milestones readback、independent reconciliation与finite closeout；candidate现为exact-main verified /
  readback qualified但仍未FROZEN。首次doc337 publication的original Public CI在固定30分钟外层job上限终结为CANCELLED，PR #388已
  关闭且未合并；独立PR #389只把聚合Python job上限30→35分钟并完整取得original/exact-main门。新的版本化
  [implementation freeze successor publication](docs/338-r1-negative-world-coverage-authority-recovery-private-implementation-freeze-successor-publication.md)
  已由PR #390合入`main@4baf572…`，original/exact-main双门、fresh README/doc336/doc338/milestones读回、independent
  reconciliation与finite closeout全部闭合，`PRIVATE_IMPLEMENTATION_FROZEN`现已生效，#388仍不被回填。fresh CONTROL LOOP进入
  [Review / Coverage composition authority recovery当前状态审计](docs/339-r1-review-coverage-composition-authority-recovery-current-state-audit.md)：
  positive与negative实现分别在互斥terminal applicability内成立，但Fact handoff domain在terminal branch已知前就被固定，wrong-route
  fallback还会烧毁共享one-shot。PR #391的original/exact-main双门、fresh README/doc339/milestones读回、independent reconciliation与
  finite closeout现已闭合，因此doc339成为`CURRENT_STATE_AUDITED / QUALIFIED_HISTORY`；两个匿名额度formal ERROR继续保留。fresh
  CONTROL LOOP进入新的
  [post-terminal Fact dual-successor authority recovery合同](docs/340-r1-post-terminal-fact-dual-successor-authority-recovery-contract.md)：
  它只允许新versioned private successor在完整Fact terminal source重验后，从共享one-shot中签发Relation或exact-input二者之一；
  pre-terminal、wrong-route、fallback、replay、copy-equal与common-mode branch rewrite全部fail closed。PR #392已完成
  original/exact-main双门、fresh README/doc340/milestones读回、independent reconciliation与finite closeout，因此doc340现在是
  `QUALIFIED_CONTRACT_CANDIDATE / NOT_FROZEN`；milestones diagnostic #1的public-render response-body ERROR与reconciliation
  attempt 1的schema-key setup error均以原identity保留。fresh CONTROL LOOP进入独立
  [contract freeze publication](docs/341-r1-post-terminal-fact-dual-successor-authority-recovery-contract-freeze-publication.md)：
  PR #393已完成original/exact-main双门、fresh README/doc340/doc341/milestones读回、independent reconciliation与finite
  closeout；保留的Python bootstrap、public-bytes、anonymous rate、marker drift、active-pointer与reconciliation setup failures均未被
  后继PASS覆盖，因此`CONTRACT_FROZEN`现已生效，runtime仍`NOT_STARTED / NOT_AUTHORIZED`。fresh CONTROL LOOP进入
  [private implementation feasibility audit](docs/342-r1-post-terminal-fact-dual-successor-private-implementation-feasibility-audit.md)：
  current Fact terminal source已经独立重建五分支，closure已有single shared claim slot，positive Relation与negative exact-input downstream
  也分别拥有自己的验证入口；read-only audit因此证明一个new private selector、exact domain factory与claimed-source adapter构成bounded
  implementation surface。PR #394已经完成original/exact-main双门、fresh README/doc341/doc342/milestones readback、independent
  reconciliation与finite closeout，因此doc342现为`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`。第一次docs-only authorization使用doc343
  身份，但PR #395 original Public CI `41811545926` attempt 1在required Workbench live dependency audit观察到16个moderate advisory后失败；
  该PR未rerun、已关闭且未合并。clean exact base复现相同audit failure，因此authorization content/candidate regression均未建立，外部
  advisory激活原因保持`UNKNOWN`。fresh CONTROL LOOP进入独立
  [Workbench dependency audit recovery](docs/344-r1-workbench-dependency-audit-recovery.md)：只把`glob`/`minimatch` dev graph收敛到patched
  exact coordinates并保持原audit oracle、workflow、Workbench source与R1 semantics不变。PR #396的original/exact-main双门、fresh
  README/doc342/doc344/milestones readback、independent reconciliation与finite closeout已经闭合，因此maintenance现在是qualified
  history，doc343仍只属于失败world且不得复用。fresh CONTROL LOOP从新exact main建立
  [versioned implementation authorization successor 0.2](docs/345-r1-post-terminal-fact-dual-successor-private-implementation-authorization-successor-publication.md)：
  PR #397已完成original/exact-main双门、fresh README/doc342/doc344/doc345/milestones readback、independent reconciliation与
  finite closeout，因此`PRIVATE_IMPLEMENTATION_ALLOWED`已经生效。fresh CONTROL LOOP从新exact main建立
  [private implementation candidate](docs/346-r1-post-terminal-fact-dual-successor-private-implementation-candidate.md)：它实现新private
  selector/shared one-shot、normal Relation claimed-source与negative exact-input 0.2 delegation，并保持旧public/default paths不变。
  PR #398已完成original/exact-main双门，但fresh milestones Public Render diagnostic因526260 bytes超过frozen 524288-byte上限而
  正确终结为`PARTIAL / CONTENT_TRUNCATED`，formal没有运行；因此candidate只能是`MERGED / EXACT_MAIN_DUAL_GATES_PASS /
  READBACK_NOT_QUALIFIED / NOT_FROZEN`。第一次public project-state projection recovery使用doc347身份，PR #399 original Public CI
  `41908195831` attempt 1在未改动的Python 3.13 Review Attention path中因fixture `git cat-file`耗尽剩余3.1687451秒
  acquisition budget而FAIL；产品正确映射`SAFETY_BUDGET_EXHAUSTED`。该PR未rerun、已关闭且未合并；candidate regression与
  product defect均未建立，runner/subprocess stall底层原因保持`UNKNOWN`。独立
  [gate failure-boundary audit](docs/348-r1-public-state-projection-recovery-gate-failure-boundary-audit.md)已由PR #400合入
  `main@34de942…`并完成original/exact-main双门、fresh changed-target observations、independent reconciliation与finite
  closeout，现为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`；它不回填#398/#399。fresh CONTROL LOOP从该新exact main建立
  [versioned recovery successor 0.2](docs/349-r1-public-project-state-projection-recovery-successor-contract.md)及
  [有界当前状态投影](docs/project-state.md)。PR #401的original/exact-main双门均PASS，但README formal #1观察到封存marker在
  rendered text中为零，产品fail closed为`FORMAL_READBACK_ERROR`；因此doc349与projection 0.2保持
  `MERGED / READBACK_NOT_QUALIFIED / NOT_FROZEN`。精确失败见[文档350](docs/350-r1-public-state-projection-successor-readback-failure-boundary-audit.md)；
  PR #402随后把该失败审计合入`main@4fd9a78…`并通过original/exact-main双门，但fresh README formal在marker已稳定出现一次、
  API/Render均`COMPLETE`且cleanup完成后，于acceptance-bundle evidence持久化时对271字符本地目标路径触发`FileNotFoundError`；
  Core Verdict未形成，剩余目标未运行。该失败由[文档351](docs/351-r1-public-state-projection-audit-readback-bundle-persistence-failure-boundary.md)
  独立归层。PR #403随后使doc351成为`FAILURE_BOUNDARY_AUDITED / QUALIFIED_HISTORY`，但长路径是否为单一根因仍是
  `UNKNOWN`，doc350仍是`MERGED / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED / NOT_FROZEN`。fresh CONTROL LOOP建立的
  doc350 recovery publication 0.1由PR #404受审；其docs-only候选未修改workflow/runtime/tests/oracle，original Public CI attempt 1
  却在required Python 3.10 job耗尽`.github/workflows/ci.yml`的35分钟外层预算时被取消。该PR未rerun、已关闭且未合并；
  [文档353](docs/353-r1-public-state-projection-doc350-recovery-original-gate-cancellation-boundary.md)只保存该失败边界，
  candidate semantic regression未建立，底层duration variance原因保持`UNKNOWN`。
  完整milestones保持原历史责任，投影不拥有事实、资格、调度或施工授权。后继failure-chain recovery、release-download
  maintenance与projection 0.3 candidate/freeze publication均已各自完成资格链；PR #416合入
  `main@e0ab9d0679f1706cdde3103ef0e1076baa681b59`后，fresh第四个root的README/project-state/doc363/doc364各有唯一
  formal PASS，AGENTS/milestones raw/API/Git逐字节一致，因此`R1_PROJECT_STATE_PUBLIC_PROJECTION_0_3_FROZEN`现已生效。
  这不会自动回填#398。fresh CONTROL LOOP确认#398五个implementation/test blob及doc340/doc341/doc342/doc345/doc346从
  merge到当前main均未漂移，故建立独立
  [readback qualification recovery 0.1](docs/365-r1-post-terminal-fact-dual-successor-private-implementation-readback-qualification-recovery.md)：
  它只version旧milestones Render target为frozen bounded projection 0.3，自己的完整链闭合后最多恢复
  `IMPLEMENTED / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`，仍不直接冻结实现或授权后续runtime seam。
  PR #417已经使这项readback qualification生效；后继0.4真实失败链经doc368取得qualified history，0.5 successor与PR #422
  独立freeze publication又完成完整资格链。PR #423随后把
  [private implementation freeze publication](docs/371-r1-post-terminal-fact-dual-successor-private-implementation-freeze-publication.md)
  精确合入`main@12d170633657871985727be6cf68d031534faf16`并闭合original/exact-main双门。第一个fresh root的README
  marker在rendered text中出现零次，formal以proof-target selection error停止且没有Core Verdict；该身份永久保留。第二个fresh
  root的README/project-state/doc346/doc365/doc370/doc371各自唯一formal PASS，AGENTS/milestones全字节一致，因此固定private
  dual-successor实现现在是`FROZEN`。这不把局部证明漂移成完整Review产品证明，也不恢复global composition authority。
  新事实使0.5成为历史投影；fresh CONTROL LOOP建立
  [project-state projection successor 0.6 contract](docs/372-r1-public-project-state-projection-successor-0.6-contract.md)，只重绑当前有界公开状态。
  PR #424已经闭合candidate自己的original/exact-main双门、fresh installed-product readback与独立reconciliation；0.6现为
  `QUALIFIED_CANDIDATE / NOT_FROZEN`。PR #425/doc373的fresh README diagnostic发现公开状态自相矛盾，故该publication没有资格化或
  生效。后继只由独立[readback contradiction correction publication](docs/374-r1-public-project-state-projection-0.6-readback-contradiction-correction-publication.md)
  承担，不能把doc373的绿门或另选marker解释为0.6已经冻结。
- **Quick / Q — 验证调度与 Evidence 安全复用**：`Q0_BLUEPRINT_FROZEN / Q_IMPLEMENTATION_NOT_STARTED / NO_GATE_SKIP_AUTHORITY`。
  缺失或卸载时退回完整串行验证，语义不变。见[Q0 冻结记录](docs/119-q0-verification-scheduling-final-freeze-closure.md)。
- **Operations Evidence / O — 运行与系统状态观察**：候选只读问题面；没有插件、Provider、Schema、动作权或运行时。
  见[O0 问题定位](docs/180-o0-operations-evidence-problem-framing.md)。
- **Test Evidence / T — 测试发现、执行与报告身份观察**：候选只读问题面；测试选择、执行、重试与 fixture authority 仍为 `UNKNOWN`。
  见[T0 问题定位](docs/181-t0-test-evidence-problem-framing.md)。

R/Q 是独立职责，不统称为证据插件。O/T 也没有因为进入这张表而取得实现权。

### 与独立系统的关系

VeriTrail 不是把所有能力都吸进 Core 的“超级平台”。跨系统关系应通过稳定合同、不可变 Artifact 和
可替换 adapter 建立：

| 独立系统 | 负责 | 关系边界 |
| --- | --- | --- |
| [JPyxis](https://github.com/NoctilumeDev/JPyxis) | 异构计算中的控制、定义与运行时分权 | 未来可通过 execution receipt / Evidence adapter 对接，不是当前集成声明 |
| [FlowKernel](https://github.com/NoctilumeDev/FlowKernel) | 不可靠策略与确定性权限、资源、隔离边界 | 独立 Planned 仓库；不是当前可运行依赖 |

这些关系是认知地图，不是当前集成声明。一个独立系统最多通过不可变 Artifact / Evidence adapter 接入
VeriTrail；事件可以跨界，状态所有权、执行入口、凭据与 Verdict 权不能跨界。

拆分也不由模块数量、业务名词或数据库数量机械决定。这里采用的原则是：**最小闭环内部允许与同一
不变量一致的强耦合；闭环之间必须通过稳定合同强解耦。**边界未知时先建立可验证的最小闭环，等待真实
反例暴露 state ownership、事务、失败恢复和独立生命周期压力。完整判据见
[能力边界与系统认知地图](docs/114-capability-boundary-and-system-map.md)。

</details>

## 深入阅读

<details>
<summary><strong>工作原理与安全边界</strong></summary>

VeriTrail（验迹）把事先封存的验收条件、来自真实执行或外部平台的证据，以及确定性裁决分开保存。
它帮助独立开发者和小型团队回答：**这次到底证明了什么，依据是什么，边界在哪里，失败应回到哪一层排查。**

![VeriTrail 架构关系：现实经 Evidence Producer 形成标准 Evidence；人封存 Plan；Plan 与 Evidence 只在 Core 中相遇并导出 Verdict 与不可变 Bundle；Workbench 支持最终人工处置；R 分配审查注意力，Q 调度证明工作，但二者均无 Verdict 权。](docs/assets/veritrail-architecture.svg)

<p align="center"><sub>中轴实线是证据与裁决链，两翼虚线是可替换的辅助能力；图中两端的 Human authority 属于同一权威域。</sub></p>

这不是一条把所有能力串成单体流水线的图。Core 只消费 sealed Plan 与标准 Evidence；R 面向人的审查
注意力，Q 面向证明义务的执行效率，两者都不能获得 Core Verdict 权。Workbench 负责展示和验真，
不在浏览器里重新裁决。

图中的 Evidence producer 是一个权威角色，不等于某个固定插件。当前已交付的是 GitHub Evidence P 轨；
[O0 Operations Evidence](docs/180-o0-operations-evidence-problem-framing.md) 与
[T0 Test Evidence](docs/181-t0-test-evidence-problem-framing.md) 只保存新的候选观察问题，没有运行时、
公共 Schema 或产品坐标。架构图因此只画通用只读 Evidence 边界，不把 O/T 预演成已实现模块。

| 责任 | 谁拥有 | 明确不拥有 |
| --- | --- | --- |
| 前提、目标与 Seal 决定 | Human authority | 世界终极真相 |
| 事实采集与来源说明 | Evidence producer / plugin | 验收标准与 Verdict |
| 证据充分性与确定性裁决 | VeriTrail Core | 外部事实、执行资源与人工处置 |
| 最终处置 | Human authority | 改写历史 Evidence 或伪造确定性 |

> **现实拥有真相，VeriTrail 只拥有裁决纪律。**

## 系统分层

各层通过版本化合同和不可变 Artifact 组合；依赖不等于 ownership，消费也不等于继承状态机。
这里说明职责，不重复记录各轨施工进度；成熟度见[当前状态](#当前状态)。

| 层 | 回答的问题 | 主要产物 | 权限边界 |
| --- | --- | --- | --- |
| Entry / Authoring | 怎样更容易起草一个可检查的计划？ | `DRAFT / NOT_SEALED` Plan | 不 Seal、不运行、不裁决 |
| Evidence | 真实执行或外部平台观察到了什么？ | 标准 Evidence + provenance | Producer 只报告事实，不能输出 Verdict-like 结论 |
| Core | 给定 Plan 与 Evidence，条件是否满足？ | `PASS / FAIL / INCONCLUSIVE / PENDING` + Bundle | 只使用版本化规则，不拥有世界真相 |
| Workbench | 人怎样读懂并复核这些 Artifact？ | 本地只读视图 | 不写回、不重新裁决 |
| Review Attention / R | 人应该优先看哪些源码关系与切片？ | Review Artifact / Attention Proposal | 不决定缺陷真值，不取得 Core Verdict 权 |
| Verification Scheduling / Q | 既定证明义务怎样减少无效重算？ | 候选 Schedule / Evidence reuse binding | 不改变证明义务与 Verification semantics，没有 Gate 跳过权 |

![VeriTrail 宫阙验迹工作台：本地 Run 目录](docs/assets/veritrail-workbench-catalog.png)

<p align="center"><sub>Workbench 是证据的只读阅读面；宫阙视觉语言不改变任何裁决语义。</sub></p>

## 它解决什么

工程项目很容易把局部绿灯误当成整体完成：单元测试通过，但真实浏览器存在失败请求；单实例正常，
多实例出现重复副作用；一次压测写着“并发 1000”，却没有说明总请求、同时在途、RPS 或热点竞争数。

VeriTrail 不替代测试框架、CI、浏览器或监控。它在这些工具之上建立一条可复算的验收链：

```text
sealed Plan / Profile
  -> resource and environment preflight
  -> bounded target lifecycle
  -> structured Evidence collection
  -> deterministic Core evaluation
  -> immutable Bundle and Catalog
  -> comparison / paired / batch analysis where applicable
  -> owned cleanup and residual verification
```

核心方法只有五条：冻结基线；一次只改变一个主要变量；用显式组合矩阵验证交互；用固定种子寻找并
复现偶发问题；最后用真实链路验证系统结论。资源限制可以停止升压，但不能降低一致性与安全不变量。

## 结论语言

运行是否结束和证据能否支持结论是两件事，因此必须分开保存：

| Dimension | Values | Meaning |
| --- | --- | --- |
| ExecutionStatus | `PLANNED / RUNNING / COMPLETED / ABORTED / ERROR` | 实验是否完整执行 |
| Verdict | `PASS / FAIL / INCONCLUSIVE / PENDING` | 当前证据能否支持判断 |

- `PASS`：适用证据齐全，硬性不变量成立；
- `FAIL`：至少一个硬性不变量被可复现证据否定；
- `INCONCLUSIVE`：变量污染、环境漂移或证据冲突导致无法归因；
- `PENDING`：尚未取得计划要求的真实证据；
- `ABORTED` 是运行状态。资源停止线触发时保存现场，不伪造 `PASS / FAIL`。

上表说明 `ExperimentPlan` 的实验裁决语义；`AcceptancePlan` 另有独立的证据绑定、充分性与完整性判定路径。
两者都不从执行完成直接推导 `PASS`，但不能混用裁决规则。实现分别见
[ExperimentPlan 裁决](src/veritrail/verdict.py)与[AcceptancePlan 裁决](src/veritrail/acceptance_evaluation.py)。

## 公开证据与安全边界

`Public CI` 和 `Browser Smoke` 提供平台对齐、双 Python、构建、真实 Chromium 与公开资产读回的快速
基线。它们不能替代物理键盘、完整真实项目、受控宿主机资源停止线或清理读回；GitHub 绿灯不自动等于
整个里程碑 `PASS`。

VeriTrail 的安全边界同样是有界的：

- 默认只接受显式回环目标，不读取浏览器 Profile，不持久化 Cookie、Authorization 或响应正文；
- Plan、Evidence、报告与附件通过规范化 JSON、清单和 SHA-256 建立可复核关系；
- M9/M10 只运行结构化、经预览摘要批准的可信本地命令，不接受 Shell 字符串；新版 Preview 还绑定
  精确受保护源码状态，并在启动前复核，边界见[获批源码状态连续性维护合同](docs/168-approved-source-state-continuity-maintenance-contract.md)；
- Windows Job Object、listener owner 与资源上限限制误杀和残留，但不构成恶意代码沙箱；
- AI 可以提出关注候选、解释异常或建议补证，不能确认缺陷真值，也不能决定 `PASS / FAIL`。

## 信任与认识论上限

VeriTrail 擅长发现封存坐标之后的漂移、错绑、漏证据与规则不一致；它不能仅凭一条内部自洽的证据链
证明最初事实真实，也不能裁定提出者的观点在终极意义上正确。

```text
Consistency != Authenticity != Truth
Verification Correctness != Specification Correctness
Not responsible for Truth != Not responsible for Uncertainty
```

现实若模糊、不完整、冲突或不可判，系统必须保留这种不确定性。精确边界见
[产品定义](docs/00-product-brief.md)与[GitHub Evidence Plugin 合同](docs/78-github-evidence-plugin-contract.md)。
简单说：**它防的是漂移，不是阴谋；它负责的是裁决秩序，不是真理本身。**

</details>

## 阅读路径

<details>
<summary><strong>工程历史与技术文档</strong></summary>

### 第一次来

1. [十分钟 PASS / 故意 FAIL](START_HERE.md)
2. [产品定义](docs/00-product-brief.md)
3. [证据与实验模型](docs/01-evidence-model.md)

### 想理解系统边界

1. [架构与安全边界](docs/02-architecture.md)
2. [验收标准](docs/03-acceptance.md)
3. [能力边界与系统认知地图](docs/114-capability-boundary-and-system-map.md)

### 想知道当前主线之外保留了哪些问题

- [Product Delivery D0：真实任务入口的问题定位](docs/166-d0-product-delivery-problem-framing.md)与
  [Cu0：工程记忆注意力投影的问题定位](docs/167-cu0-engineering-memory-attention-projection-problem-framing.md)
  是 2026-09-15 的候选认知记录，不授权施工；Review Attention R 仍是当前串行施工主线，继续遵守自身合同门禁。
- [O0 Operations Evidence：运行事实观察的问题定位](docs/180-o0-operations-evidence-problem-framing.md)与
  [T0 Test Evidence：测试事实观察的问题定位](docs/181-t0-test-evidence-problem-framing.md)是 2026-09-21
  从 Core 通用性复核中保留下来的候选方向。两者都不改 Core，也未冻结“两个插件”的最终部署形状。
- [Q0 Quick Verification Scheduling 冻结记录](docs/119-q0-verification-scheduling-final-freeze-closure.md)
  已经存在；新的优先顺序不改写 Q0，也不启动 Q 实现。
- [Post-R1 外部错题本 Benchmark 与 Oracle 资格计划](docs/292-post-r1-external-counterexample-benchmark-and-oracle-qualification-plan.md)
  保存 R1 完整闭合后的外部反例攻击方法、claim-specific Oracle independence、common-mode falsifiers 与 Attention
  效益边界。它当前为 `PLANNED / NOT_STARTED`，不改变 R1 主线，也不启动 R2、R3 或公共 Benchmark 产品。

### 想看外部方法参照

- [Vera 方法参照：可吸收经验与边界记录](docs/related-work-vera-method-note.md)只保存一次
  related-work 对照：它区分可迁移的方法、不可照搬的裁决语义与尚未成立的组合假设，不修改 R1
  doc189 A–H，不授权 Q、O、T、Core、Schema、publisher、adapter 或 benchmark 施工。

### 想复核工程事实

- [里程碑冻结历史与完整文档索引](docs/milestones.md)：集中查询冻结边界、来源坐标和保留失败；
- [有界当前项目状态公开投影](docs/project-state.md)：提供短的current-state阅读面；它不是事实权威、状态机或施工调度器；
- [首页工程记录保留页](docs/readme-engineering-records.md)：保留从本次候选首页迁出的长篇记录，以及原来的 106 项工程事实入口；
- [M14 最终验证与发布事实](docs/56-m14-final-validation-and-release-facts.md)与[GitHub Evidence Plugin 发布读回](docs/108-p4-github-evidence-release-readback-facts.md)：复核已交付产品；
- [Parse → Fact consumer A–J 冻结发布](docs/250-r1-parse-to-fact-consumer-private-implementation-freeze-publication.md)与[Fact 当前状态再审计及条件化后继计划](docs/251-r1-fact-projection-fulfillment-current-state-audit.md)：区分已有 product-use proof 与尚未建立的完整 Fact 履责；
- [Fact projection universe / fulfillment 合同候选](docs/252-r1-fact-projection-universe-and-fulfillment-contract.md)：复核全集 owner、五类投影、逐 Provider 责任与 successor admission 的最小语义边界；
- [Fact projection universe / fulfillment 独立冻结发布](docs/253-r1-fact-projection-fulfillment-contract-freeze-publication.md)：保留已资格化合同字节，区分 frozen target、生效门与尚未授权的实现；
- [Fact 私有实现可行性审计历史](docs/254-r1-fact-projection-fulfillment-private-implementation-feasibility-audit.md)：区分真实 Parse products、有限五类模型、verifier falsifier 与尚未开始的 successor runtime；
- [Fact 私有实现条件授权](docs/255-r1-fact-projection-fulfillment-private-implementation-authorization-publication.md)：保存审计资格，限定有限私有施工面；自己的最后门未闭合前 ALLOWED 不生效；
- [Fact 私有实现候选](docs/256-r1-fact-projection-fulfillment-private-implementation-candidate.md)：保存 private A–J 的实现、反证、完整资格矩阵与候选读回；
- [Fact 私有实现独立冻结发布](docs/257-r1-fact-projection-fulfillment-private-implementation-freeze-publication.md)：以自己的最后门条件化发布 private implementation frozen 状态，不授权后继 Coverage；
- [Fact → Coverage same-attempt handoff 当前状态审计](docs/258-r1-fact-to-coverage-same-attempt-handoff-current-state-audit.md)：复核 frozen Fact history、现有 continuation surface、negative worlds 与后继 Coverage vocabulary seam；不创建 handoff 合同或 runtime；
- [Fact → Coverage same-attempt handoff 最小合同候选](docs/259-r1-fact-to-coverage-same-attempt-handoff-contract.md)：冻结 claim owner、完整 history、negative branches、U slot 与 one-shot authority；不启动 runtime 或 Coverage；
- [Fact → Coverage same-attempt handoff 合同独立冻结发布](docs/260-r1-fact-to-coverage-handoff-contract-freeze-publication.md)：保留 doc259 已资格化字节，条件化发布 frozen target；不授权 handoff 实现、persistence 或 Coverage；
- [Fact → Coverage handoff 私有实现可行性审计](docs/261-r1-fact-to-coverage-handoff-private-implementation-feasibility-audit.md)：复核完整 Fact history、safe-negative worlds、one-shot source 与现有 runtime primitives；不修改 runtime；
- [Fact → Coverage handoff 私有实现授权发布](docs/262-r1-fact-to-coverage-handoff-private-implementation-authorization-publication.md)：限定 bounded A–J 施工面；自己的最后门闭合以前 `ALLOWED` 不生效；
- [Fact → Coverage handoff 私有实现候选](docs/263-r1-fact-to-coverage-handoff-private-implementation-candidate.md)：保存 A–J 实现、FCHC falsifier、六世界矩阵、完整资格门与 retained failures；
- [Fact → Coverage handoff 私有实现独立冻结发布](docs/264-r1-fact-to-coverage-handoff-private-implementation-freeze-publication.md)：保留 doc263 已资格化字节，条件化发布 private implementation frozen 状态；不启动 Coverage；
- [ReviewSliceSet / Coverage composition 当前状态审计](docs/265-r1-review-slice-set-coverage-composition-current-state-audit.md)：复核 frozen Fact handoff、独立 Relation/Slice history、U-slot identity/disposition 与 seven-stage cross-stage join；不创建合同、runtime 或 Schema；
- [ReviewSliceSet / Coverage composition precontract audit](docs/266-r1-review-slice-set-coverage-composition-precontract-audit.md)：收敛 exact-input/live-authority join、denominator owner、admission 顺序与 version stop；不创建合同或 runtime；
- [ReviewSliceSet / Coverage composition qualification 最小合同候选](docs/267-r1-review-slice-set-coverage-composition-qualification-contract.md)：冻结 single-attempt composition、applicability、transition proof、ReviewSliceSet admission 与 Coverage qualification；不授权 Schema correction、runtime 或 publication；
- [ReviewSliceSet / Coverage composition qualification 合同独立冻结发布](docs/268-r1-review-slice-set-coverage-qualification-contract-freeze-publication.md)：保留 doc267 已资格化字节，条件化发布 frozen target；不授权 vocabulary correction、runtime 或 persistence；
- [ReviewSliceSet / Coverage vocabulary correction 当前状态审计](docs/269-r1-review-slice-set-coverage-vocabulary-correction-current-state-audit.md)：复核 0.1 reason/disposition 缺口与 immutable version stop；不修改 Schema 或 runtime；
- [ReviewSliceSet / Coverage vocabulary correction 最小合同候选](docs/270-r1-review-slice-set-coverage-vocabulary-correction-contract.md)：冻结 carrier-neutral terminal/family/reason 语义、0.1 immutability 与 successor stop；不选择 public Schema 或 runtime；
- [ReviewSliceSet / Coverage vocabulary correction 合同独立冻结发布](docs/271-r1-review-slice-set-coverage-vocabulary-correction-contract-freeze-publication.md)：保留 doc270 已资格化字节，条件化发布 frozen target；不授权 successor Schema、composition runtime 或 persistence；
- [ReviewSliceSet / Coverage Schema correction 可行性审计](docs/272-r1-review-slice-set-coverage-schema-correction-feasibility-audit.md)：复核有限 child successor、manifest/consumer dispatch、versioned conformance 与 0.1 immutability；不创建 Schema、runtime 或 persistence；
- [ReviewSliceSet / Coverage Schema correction 最小合同候选](docs/273-r1-review-slice-set-coverage-schema-correction-contract.md)：冻结 CoverageLedger 0.2 child identity、最小 blocker carrier、versioned conformance、dispatch 与 0.1 immutability；不授权 Schema 实现、composition runtime 或 persistence；
- [ReviewSliceSet / Coverage Schema correction 合同独立冻结发布](docs/274-r1-review-slice-set-coverage-schema-correction-contract-freeze-publication.md)：保留 doc273 已资格化字节并闭合 frozen 状态；不自动授权 Schema implementation；
- [M10 Browser fixture resource-isolation maintenance](docs/278-m10-browser-hard-failure-fixture-resource-isolation-maintenance.md)：隔离普通 Browser semantic worlds 与 production-style host-memory 门，保留 #317/#318 首败与未知根因；
- [ReviewSliceSet / Coverage Schema root binding 当前状态审计](docs/279-r1-review-slice-set-coverage-schema-root-binding-current-state-audit.md)：从维护后的 exact main 重新复核 projection-blocked FactSet absence 与 frozen ledger root 的必填 digest 接缝；不修改合同、Schema 或 runtime；
- [ReviewSliceSet / Coverage root binding correction 前合同审计](docs/280-r1-review-slice-set-coverage-root-binding-correction-precontract-audit.md)：把单字段缺口扩展为 Fact / Relation / ReviewSlice 三段 present/absence root chain 与独立 manifest topology seam；不选择 carrier 或版本；
- [ReviewSliceSet / Coverage root binding correction 最小合同候选](docs/281-r1-review-slice-set-coverage-root-binding-correction-contract.md)：冻结 CoverageLedger 0.3 ordered root chain、versioned terminal-history projection、present/qualified-absence/qualified-unknown 语义、conformance 与 version/manifest stop；不授权 Schema 或 runtime；
- [ReviewSliceSet / Coverage root binding correction 合同独立冻结发布](docs/282-r1-review-slice-set-coverage-root-binding-correction-contract-freeze-publication.md)：保留 doc281 已资格化字节，条件化发布 frozen target；不授权 Schema、composition runtime、manifest successor 或 persistence；
- [CoverageLedger 0.3 child Schema / conformance 可行性审计](docs/283-r1-review-coverage-ledger-0-3-schema-conformance-feasibility-audit.md)：复核有限 root fragment、current private history、versioned conformance 与 manifest 独立停止线；不创建 Schema、runtime 或 successor；
- [CoverageLedger 0.3 child Schema / conformance 实现授权发布](docs/284-r1-review-coverage-ledger-0-3-schema-conformance-implementation-authorization-publication.md)：限定 bounded A–J 施工面；自己的最后门闭合以前 `ALLOWED` 不生效，不授权 composition、manifest successor 或 persistence；
- [CoverageLedger 0.3 child Schema / conformance 私有实现候选](docs/285-r1-review-coverage-ledger-0-3-schema-conformance-implementation-candidate.md)：实现 exact 0.3 child、closed terminal-history vectors、validation-only conformance、八个规范世界与直接 falsifier；候选资格后来闭合，但不因此取得 frozen 或 composition authority；
- [CoverageLedger 0.3 child Schema / conformance 私有实现独立冻结发布](docs/286-r1-review-coverage-ledger-0-3-schema-conformance-implementation-freeze-publication.md)：保留doc285已资格化实现字节；其完整资格门已闭合，private implementation现已frozen，但不授权composition、manifest successor或persistence；
- [ReviewSliceSet / Coverage composition 私有实现可行性审计](docs/287-r1-review-slice-set-coverage-composition-private-implementation-feasibility-audit.md)：核对one-shot Fact handoff、legacy Relation/Slice authority path、低层可复用primitive、0.3 conformance与manifest topology；只形成bounded successor可行性候选，不授权实现；
- [ReviewSliceSet / Coverage composition 私有实现授权发布](docs/288-r1-review-slice-set-coverage-composition-private-implementation-authorization-publication.md)：保存doc287已资格化可行性，条件化授权bounded A–J private successor；自己的最后门闭合以前`ALLOWED`不生效；
- [ReviewSliceSet / Coverage composition authority recovery 当前状态审计](docs/311-r1-review-slice-set-coverage-composition-authority-recovery-current-state-audit.md)：从冻结Fact → Relation transition重验旧composition stop condition，确认current Slice exact-type gate正确拒绝新continuation，并把下一最小seam收敛为versioned Relation → Slice bridge的docs-only authority recovery publication；不授权runtime、manifest、persistence或public Review；
- [ReviewSliceSet / Coverage composition authority recovery publication](docs/312-r1-review-slice-set-coverage-composition-authority-recovery-publication.md)：保存doc311已资格化current-state audit，条件化授权bounded private Relation transition → Slice bridge与后续composition A–J；自己的最后门闭合以前`ALLOWED`不生效，不选择manifest/persistence或启动public Review；
- [ReviewSliceSet / Coverage composition 私有实现候选](docs/313-r1-review-slice-set-coverage-composition-private-implementation-candidate.md)：消费exact transition continuation，独立重验complete RelationSet与same-attempt authority，构造complete Slice denominator、private ReviewSliceSet successor及seven-stage Coverage witness；candidate已取得exact-main与fresh readback资格，但仍为NOT_FROZEN；
- [ReviewSliceSet / Coverage composition 私有实现冻结发布](docs/314-r1-review-slice-set-coverage-composition-private-implementation-freeze-publication.md)：保留doc313已资格化实现字节、#359失败identity与#360独立maintenance资格，从维护后的新exact main条件化重建private implementation frozen target；自己的完整资格链闭合前不得声称FROZEN，也不选择manifest/persistence或启动public Review；
- [Review derivation manifest negative-world successor 可行性审计](docs/315-r1-review-derivation-manifest-negative-world-successor-feasibility-audit.md)：从已冻结composition重验immutable 0.1 COMPLETE/DIAGNOSTIC topology与八个CoverageLedger 0.3 worlds，证明不制造placeholder的versioned transport successor存在有限解；不选择正式版本、Schema、persistence或public product；
- [Review derivation manifest successor 前提当前状态审计](docs/412-r1-review-derivation-manifest-successor-prerequisite-current-state-audit.md)：从冻结negative Coverage与same-attempt continuity重验旧停止条件；当前已成为qualified history，但不授权manifest实现；
- [Review derivation manifest successor implementation feasibility recovery audit](docs/413-r1-review-derivation-manifest-successor-implementation-feasibility-recovery-audit.md)：区分仍有效的manifest transport、不可直接公开的private continuity与缺失的versioned Evidence carrier；候选自己的完整门闭合以前不授权successor或manifest runtime；
- [same-attempt DerivationEvidence continuity implementation qualification recovery publication](docs/410-r1-same-attempt-derivation-evidence-continuity-private-implementation-qualification-recovery-publication.md)：PR #470已经把doc406 Browser首败边界审计资格化；当前五个private runtime文件与PR #464逐字节相同，唯一test变化是doc409已冻结的DEC-001证明时钟修正。本文从`main@818b64a...`建立独立docs-only资格恢复候选，最多把doc405提升为`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED`；自己的完整门闭合以前doc405仍`NOT_QUALIFIED / NOT_FROZEN`，也不恢复global composition或启动manifest/public Review/R2–R6；
- [same-attempt DerivationEvidence continuity private implementation freeze publication](docs/411-r1-same-attempt-derivation-evidence-continuity-private-implementation-freeze-publication.md)：保存PR #471已经资格化的doc405 exact source/test与全部首败边界，条件化发布同一private implementation frozen target；自己的完整门闭合以前仍为candidate，不恢复global composition或启动manifest/public Review/R2–R6；
- [M10 repeatability failure-observation correction 0.1 implementation冻结发布](docs/425-r1-m10-repeatability-failure-observation-correction-implementation-freeze-publication.md)：PR #487已完成original/exact-main双门、fresh installed-product readback、independent reconciliation与finite closeout，因此该有界test proof-facility correction现已`FROZEN`；PR #481的产品失败与lower cause `UNKNOWN`保持不变；
- [same-attempt DerivationEvidence manifest carrier successor最小合同0.1重建](docs/426-r1-same-attempt-derivation-evidence-manifest-carrier-successor-contract-recovery.md)：在旧PR #476原始Public CI失败且关闭未合并后，从新的exact main独立重建同一最小合同内容；PR #488 world保持readback未资格化，但同一不变合同语义已由后继doc429独立资格链冻结；这不回填旧候选，也不直接授权Schema、carrier、Manifest runtime或global composition；
- [manifest carrier contract recovery reader-visible failure-boundary audit](docs/427-r1-manifest-carrier-contract-recovery-reader-visible-failure-boundary-audit.md)：保存PR #488双门通过后README reader-visible diagnostic的0次命中、默认折叠details边界与有限失败closeout；不回填doc426，也不在同一刀修正或冻结合同；
- [manifest carrier contract recovery reader-visible public-projection correction](docs/428-r1-manifest-carrier-contract-recovery-reader-visible-public-projection-correction.md)：资格化reader-visible失败的最小公开投影修正；doc426的失败world继续保持未资格化，carrier runtime与global composition authority仍未授权；
- [manifest carrier successor合同恢复冻结发布](docs/429-r1-manifest-carrier-successor-contract-recovery-freeze-publication.md)：PR #491已闭合自己的完整资格链并冻结doc426不变合同语义；PR #488失败历史继续保留，该冻结不直接启动实现；
- [manifest carrier successor private implementation feasibility audit](docs/430-r1-manifest-carrier-successor-private-implementation-feasibility-audit.md)：PR #492已闭合完整资格链并成为`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`；该历史不创建Evidence 0.3、carrier或Manifest runtime，也不自动授权实现；
- [manifest carrier successor implementation authorization original-gate cancellation boundary](docs/432-r1-manifest-carrier-authorization-original-gate-cancellation-boundary.md)：保存PR #493 original creation run被PR body `edited` event并发取消、两个Windows aggregator failure与关闭未合并身份；不使用第二run回填，也不在同一刀重建authorization；
- [manifest carrier successor private implementation authorization successor](docs/433-r1-manifest-carrier-successor-private-implementation-authorization-successor.md)：PR #495已完成完整资格链，使bounded A–J `PRIVATE_IMPLEMENTATION_ALLOWED`生效；PR #493 retained CANCELLED/FAILURE world不回填；
- [manifest carrier successor private implementation candidate](docs/434-r1-manifest-carrier-successor-private-implementation-candidate.md)：实现explicit Evidence 0.3、same-attempt exact coordinate、copy-owned one-shot carrier、独立conformance与八个live-world falsifiers；PR #496已使它成为`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`，所有readback non-success继续保留；
- [manifest carrier successor private implementation freeze publication](docs/435-r1-manifest-carrier-successor-private-implementation-freeze-publication.md)：PR #497已完成original/exact-main双门、fresh readback、independent reconciliation与finite closeout，因此bounded private implementation现已`FROZEN`；
- [picomatch公告撤回与Workbench审计源恢复](docs/437-r1-picomatch-advisory-withdrawal-and-workbench-audit-recovery.md)：保留PR #498 required audit失败与关闭未合并identity，记录同一exact lock在公告撤回后先继续返回advisory、后恢复为空集合的外部审计源变化；不修改依赖、lock、audit oracle或回填旧失败；
- [Public Render owned-browser生命周期修正合同0.2](docs/438-r1-public-render-owned-browser-lifecycle-correction-contract.md)：保留PR #499 fresh formal超出45秒窗口后cleanup长期阻塞与外部containment identity，只reopen P2 owned lifecycle/cleanup；合同冻结以前runtime未获授权，已发布0.1.0保持不可移动；
- [Public Render owned-browser生命周期修正实现候选](docs/439-r1-public-render-owned-browser-lifecycle-correction-implementation-candidate.md)：从doc438冻结后的exact main重建同deadline driver guard、五类同步cleanup阻塞与真实wheel-only零残留witness；PR #501已使它成为`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`，不能冒充public 0.1.1或恢复doc437/Manifest 0.2；
- [Public Render owned-browser生命周期修正实现冻结发布](docs/440-r1-public-render-owned-browser-lifecycle-correction-implementation-freeze-publication.md)：自己的完整资格链已经闭合，doc439 exact source现为`IMPLEMENTATION_FROZEN`；该冻结不创建0.1.1 Release，也不恢复doc437、Manifest 0.2或global composition authority；
- [GitHub Evidence 0.1.1维护发行与P2 provenance对齐合同](docs/441-r1-github-evidence-0-1-1-maintenance-release-and-p2-provenance-contract.md)：从#502已冻结source重新执行CONTROL LOOP，保存P2 implementation provenance仍为0.1.0的发行前缺口，并条件化冻结0.1.1版本/资产/tag/Release/installed-product边界；合同闭合以前不改源码、不创建发行物；
- [GitHub Evidence 0.1.1维护发行准备候选](docs/442-r1-github-evidence-0-1-1-maintenance-release-preparation-candidate.md)：保存#504 original失败、首个local successor停止事实与final successor的bounded source/product/pre-tag资格边界；不创建tag或Release；
- [GitHub Evidence 0.1.1发行准备exact-main formal失败边界](docs/443-r1-github-evidence-0-1-1-release-preparation-exact-main-formal-failure-boundary.md)：保存PR #505双门通过后Python 3.10 fresh formal的P1三次`NETWORK_ERROR / ERROR`、同session P2 COMPLETE与未执行P3/Core；底层原因保持UNKNOWN，不rerun或修改runtime；
- [GitHub Evidence 0.1.1发行准备资格恢复发布](docs/444-r1-github-evidence-0-1-1-release-preparation-qualification-recovery.md)：保存PR #506已资格化的failure boundary，并条件化发布fresh exact-main recovery的双Python formal、Core-only、candidate asset与pre-tag闭环；自身资格链闭合以前仍不创建tag、Release或公开资产；
- [GitHub Evidence 0.1.1公开发行与读回事实](docs/445-r1-github-evidence-0-1-1-public-release-readback-facts.md)：记录PR #507闭合后的final asset重建、protected annotated tag、non-Latest Release、四项匿名下载、双Python installed-product lifecycle、独立reconciliation与finite closeout；自身资格链闭合以前不把Release存在偷换成项目状态已冻结；
- [picomatch公告撤回与Workbench审计恢复读回资格恢复](docs/446-r1-picomatch-advisory-withdrawal-workbench-audit-readback-qualification-recovery.md)：记录PR #509已以新的public installed-product P1/P2 formal、六目标readback与独立reconciliation使doc437成为`AUDIT_SOURCE_RECOVERY_AUDITED / QUALIFIED_HISTORY`；#498与doc437 first formal失败继续保持原identity；
- [Review Derivation Manifest 0.2 private implementation feasibility successor审计](docs/447-r1-review-derivation-manifest-0-2-private-implementation-feasibility-successor-audit.md)：从doc437资格恢复后的exact main重新核对冻结合同、carrier source与八个live world；PR #510完整资格链闭合后已成为`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`，仍不创建Schema、fixture、Manifest runtime或授予后续权力；
- [Review Derivation Manifest 0.2 private implementation授权发布](docs/448-r1-review-derivation-manifest-0-2-private-implementation-authorization-publication.md)：记录doc447已成为qualified history，并条件化发布bounded A–J private implementation authority；自身完整资格链闭合以前仍是candidate，不创建产品字节或授权global composition、public Review、R2–R6；
- [Review Derivation Manifest 0.2 original CI budget failure boundary](docs/450-r1-review-derivation-manifest-0-2-original-ci-budget-failure-boundary.md)：保存PR #512两个Python 3.10 cells在45分钟outer budget处被取消、required aggregators fail closed与关闭未合并identity；不重跑、不修改workflow/runtime/tests，也不预选后继修正；
- [Review Derivation Manifest 0.2 CI预算恢复测试支撑拓扑审计](docs/451-r1-review-derivation-manifest-0-2-ci-budget-recovery-test-support-topology-audit.md)：在doc450资格化后比较original job steps、逐测试成本与不可资格化原型，选择只消除candidate test未消费world的最小后继边界；不提高timeout、不改runtime/Schema/oracle，也不直接授权implementation successor；
- [Review Derivation Manifest 0.2测试支撑构造拓扑修正发布](docs/452-r1-review-derivation-manifest-0-2-test-support-construction-topology-correction-publication.md)：在doc451资格化后条件化冻结candidate-only test按需构造world的唯一修正边界；不删除测试、不缩小八world denominator、不改变workflow/runtime/Schema/fixture/oracle；
- [SourceSnapshot测试环境模拟机制反例与最小修正发布](docs/453-r1-source-snapshot-test-environment-patch-correction-publication.md)：保存Manifest successor full matrix四格与serial v2的真实`git init`失败，归层既有合同测试对Windows进程环境的恢复交互，并条件化授权只替换该环境模拟机制；不修改runtime、workflow、Schema、fixture、oracle或Manifest产品字节；
- [SourceSnapshot测试环境模拟修正实现冻结发布](docs/454-r1-source-snapshot-test-environment-correction-implementation-freeze-publication.md)：记录PR #517单文件实现的local/original/exact-main双门、fresh readback与独立reconciliation已经成立，并条件化发布同一实现的`FROZEN`状态；publication本身不增加产品字节或Manifest/global composition/public Review/R2–R6 authority；
- [Review Derivation Manifest 0.2 Core regression binding failure boundary](docs/456-r1-review-derivation-manifest-0-2-core-regression-binding-failure-boundary.md)：保存PR #519两套required Python Core regression因RAE-017仍假设Schema目录永远只有0.1而失败、四个downstream门SKIPPED与关闭未合并identity；不重跑、不修改测试或产品，并把最小重开边界限制为versioned schema set acceptance binding；
- [R1 global composition authority当前状态审计](docs/462-r1-global-composition-authority-current-state-audit.md)：从Manifest 0.2 private implementation冻结后的exact main核对八个live worlds与完整private chain；局部组件可机械组合，但global application owner、public export/CLI/publisher与global authority不存在；候选资格化以后也只允许另建versioned docs-only authority contract；
- [R1 versioned global composition authority contract](docs/463-r1-versioned-global-composition-authority-contract.md)：条件化冻结唯一private global owner、exact frozen input denominator、八world同attempt顺序、failure/resource closure、private result admission与Core/public停止线；候选未资格化、未冻结且不授权runtime；
- [R1 global composition authority contract冻结发布](docs/464-r1-global-composition-authority-contract-freeze-publication.md)：PR #529完整资格链闭合后已经使`R1_GLOBAL_COMPOSITION_AUTHORITY_CONTRACT_FROZEN`生效；不把合同冻结解释成runtime存在或实现授权；
- [R1 global composition authority private implementation feasibility audit](docs/465-r1-global-composition-authority-private-implementation-feasibility-audit.md)：PR #530完整资格链闭合后已成为`FEASIBILITY_AUDITED / QUALIFIED_HISTORY`；只证明一个private owner模块和一个focused test模块在冻结边界内可行；
- [R1 global composition authority private implementation授权发布](docs/466-r1-global-composition-authority-private-implementation-authorization-publication.md)：条件化发布doc463/464与doc465允许的bounded A–J施工权；自身最后门闭合前仍为candidate且implementation保持未开始、未授权；
- [R1 global composition authority private implementation候选](docs/467-r1-global-composition-authority-private-implementation-candidate.md)：PR #536完整资格链闭合后现为`IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN`；PR #532首败保持原identity；
- [CI budget correction history](docs/468-r1-global-composition-authority-exact-main-ci-budget-correction.md)：保留PR #532 original 15/15 SUCCESS、protected merge与exact-main Public CI attempt 1在45分钟外层预算被取消的独立身份；只把Review Attention job外层预算对齐到当前725-test suite，不删测试、不改inner deadline或required barrier，也不回填doc467资格；
- [CI budget correction reader-visible failure-boundary audit](docs/469-r1-global-composition-ci-budget-correction-reader-visible-failure-boundary-audit.md)：保存PR #533 README marker=0反例并已成为qualified history；不回填doc468/doc467；
- [CI budget correction reader-visible public-projection correction](docs/470-r1-global-composition-ci-budget-correction-reader-visible-public-projection-correction.md)：PR #535完整资格链闭合后已使reader-visible projection与bounded CI correction取得资格；doc467仍未资格化、未冻结；
- [global composition authority private implementation qualification recovery publication](docs/471-r1-global-composition-authority-private-implementation-qualification-recovery-publication.md)：PR #536完整资格链已闭合，并使doc467成为exact-main verified/readback qualified/not frozen；不回填PR #532首败；
- [global composition authority private implementation freeze publication](docs/472-r1-global-composition-authority-private-implementation-freeze-publication.md)：只条件化发布经#536资格化的相同private source/test为`FROZEN`；自身完整资格链闭合以前仍为candidate，不授权public Review、外部集成或R2–R6；
- [Parse authorization exact-main CI 夹具观察修正](docs/242-r1-parse-authorization-ci-fixture-observation-correction.md)：保留独立失败观察与维护入口，不用后继成功覆盖历史。

## 发布坐标

- 当前 Latest Core：[`v0.13.0`](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0)，详见
  [0.13.0 Release Notes](docs/103-v0.13.0-release-notes.md)与
  [发布与公开读回事实](docs/106-core-v0.13.0-release-readback-facts.md)；
- 历史维护坐标：`v0.12.0 / v0.12.1 / v0.12.2` 均不可移动；
- GitHub Evidence Plugin：[`github-evidence-v0.1.0`](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.0)，
  为 non-Latest 独立 Release；
- Starter 与 Authoring Skill：独立 `0.2.0` 坐标，并继续保持其 Core 0.12.x 兼容边界；
- [Core 0.12.2 发布与公开读回事实](docs/76-core-v0.12.2-release-readback-facts.md)继续保存旧维护线的精确证据。

已发布标签、资产和历史失败不得移动、重制或用后续绿灯覆盖。完整坐标与摘要见
[里程碑与文档索引](docs/milestones.md)。

</details>

## 项目来源与协作

VeriTrail 的方法来自受限单机上的真实工程实践：单变量验证因果、组合 Profile 覆盖交互、固定种子复现
偶发故障，并在资源停止线内守住一致性。PlainJournal 的 M0–M8 冻结基线是重要参考案例，但 VeriTrail
不把任何电商服务、中间件或业务状态机硬编码为产品前提。

- 提交可复现缺陷、边界明确的能力提案或 Pull Request 前，请阅读[贡献指南](CONTRIBUTING.md)；
- 重要 milestone 或 release 退出前，按[仓库遗留物收口门禁](docs/hygiene.md)清理无 owner 的可重建残留；
- 参与公开讨论与评审时，请遵守[社区行为准则](CODE_OF_CONDUCT.md)；
- 安全问题不要公开披露，请按[安全策略](SECURITY.md)使用私下报告路径。

## License

[Apache License 2.0](LICENSE)
