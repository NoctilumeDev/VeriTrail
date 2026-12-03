# VeriTrail goal-route 0.2 dispatch-history reader-visible correction and freeze publication

日期：2026-12-03

> 当前状态：`VERITRAIL_GOAL_ROUTE_0_2_DISPATCH_HISTORY_CORRECTION_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE`与
> `R1_PROJECT_STATE_PUBLIC_PROJECTION_1_6_FROZEN_CURRENT`。
>
> 精确输入：`main@9f407c3272d7181a531d56a67ed0fb8479487965`，tree
> `c5ffe9adbb2c32045a2d026df4ff1599bcc1cd2e`。
>
> 影响：`L0_DOCUMENTATION / READER_VISIBLE_DISPATCH_HISTORY_CORRECTION_AND_FREEZE_PUBLICATION_ONLY`。
> 本文不修改[目标、产品分层与方法路线0.2 successor](485-veritrail-goal-and-method-route-0.2-successor.md)的产品语义，
> 不回填PR #549失败世界，不创建Claim、Oracle、D/E、Fault Model、corpus、harness、runtime或新产品能力，也不授权
> Capability Assembly。

## 1. 触发反例

PR #549最终已经合入上述exact main；其current-head original Public CI `47051383072` / attempt 1为15/15 SUCCESS，
exact-main Public CI `47059695013` / attempt 1为15/15 SUCCESS，Browser Smoke `47059695016` / attempt 1为1/1 SUCCESS。
README、AGENTS、doc485、milestones与project-state的fresh anonymous exact-SHA raw-byte readback，以及README、doc485和
project-state的Render读取也已完成。

这些绿色门和字节读回没有取得最终资格，因为独立reconciliation在读者可见投影中发现同一事件的矛盾：

```text
AGENTS / milestones former projection：edited_event -> NO_WORKFLOW_RUN_CREATED
milestones 后文：edited run 46929377397 被后继 synchronize 取消
GitHub retained fact：run 46929377397 确实存在，event=pull_request，conclusion=cancelled
```

所以PR #549的精确状态只能是：

```text
MERGED
EXACT_MAIN_DUAL_GATES_PASS
READBACK_BYTES_PASS
INDEPENDENT_RECONCILIATION_FAILED
NOT_QUALIFIED
NOT_FROZEN
```

这不是doc485北极星语义反例，也不是workflow、dependency或worktree故障的新归因。它只击穿了
`DISPATCH_HISTORY_READER_VISIBLE_PROJECTION`。

## 2. 事件身份的最小正确表达

本修正只允许把公开投影收敛为以下有限事实：

1. PR #549首个head `ee1b45b40a892bd34768352df7caf6bcb5c8a875`建立后，最初检查时没有立即观察到`opened` run；
   lower cause保持`UNKNOWN`，不得把瞬时未观察升级成“该事件从未创建run”；
2. 后继`pull_request edited`事件建立了Public CI run `46929377397` / attempt 1，绑定同一旧head；
3. 该edited run后来被后继`synchronize`活动按workflow concurrency取消；它的取消不删除其run identity；
4. synchronize run `46931123375` / attempt 1在旧goal-route head上以13 SUCCESS、1 FAILURE、1 SKIPPED结束，唯一根失败是
   Workbench dependency audit；
5. 独立PR #550修复共享dependency地基并取得自己的qualified history，但不回填上述两个PR #549 run；
6. 从修复后main重绑定的PR #549 current head `c452bfd100b935265eec8e6c7ae11b275c3ad5c6`完成自己的original gate，
   再以protected exact-head merge进入`main@9f407c3272d7181a531d56a67ed0fb8479487965`；
7. current-head PASS、exact-main PASS和readback PASS都不得覆盖本轮reader-visible reconciliation failure。

因此必须分开：

```text
temporarily not observed
  != never created

run created and later cancelled
  != no run created

later synchronize success
  != prior edited identity erased

gate/readback success
  != independent reconciliation success
```

## 3. 保留的失败世界

本次失败世界已在外部closeout root
`C:\Users\lenovo\.codex\tmp\veritrail-goal-route-0.2-closeout`完成有限封存：

- independent reconciliation：`FAIL / READER_VISIBLE_DISPATCH_HISTORY_CONTRADICTION`，SHA-256
  `c6b5fbf171e59693d249e24e185901e3f86ec7db92327fc6b9da6e02441587ab`；
- finite denominator：23个对象；
- finite-closeout manifest SHA-256：
  `aaef997d62b5ff322529bed6f9f3aff6a265263064f045797810bbb8236b5f78`；
- post-closeout integrity：`PASS`，其文件SHA-256为
  `5d13a028478f0b48a2354ca417b91fd83a68847bda48fd0168d2e2c8750da03f`。

这个integrity PASS只证明失败证据集合在封存后没有漂移；它不把doc485或projection 1.6升级为PASS。

同时保留：opened阶段未立即观察到run、edited cancelled run、synchronize dependency failure、monitor API/TLS瞬时失败、
GraphQL EOF、premerge wrapper无有效stdout、首轮reconciliation checker过度断言、以及未引号包裹`HEAD^{tree}`的PowerShell解析失败。
后继修正不得把这些事实写成从未发生。

## 4. 修正边界

本candidate只允许：

1. 在AGENTS与milestones中把错误的“edited后仍没有创建run”改为精确事件链；
2. 在README与project-state中公开PR #549的合入、门禁、读回与reconciliation失败状态；
3. 新增本文，规定reader-visible correction自己的资格链与条件化freeze effect；
4. 保持doc485、doc480、doc484与Case Qualification JSON逐字节不变；
5. 保持Oracle、Coverage、Fault Model、corpus、harness、adversarial execution、global review与Capability Assembly停止线。

本candidate不允许：

```text
workflow or dependency change
runtime / test / Schema / JSON change
doc485 product-semantics rewrite
old run deletion or reinterpretation
qualification by later PASS inheritance
Oracle or external-component construction
Action Layer or Capability Assembly authorization
```

## 5. Local gates

local candidate必须同时证明：

1. edited surface精确等于`README.md / AGENTS.md / doc487 / docs/project-state.md / docs/milestones.md`；
2. `git diff --check`、UTF-8 no-BOM、LF与final-LF检查通过；
3. 新增relative links全部存在；
4. doc485、doc480、doc484与`post-r1-case-qualification-0.1.json`的exact bytes不变；
5. 两处错误的`edited ... 仍没有创建run`表述归零；
6. README、AGENTS、doc487、project-state与milestones一致保留edited run、synchronize run、#549失败资格和停止线；
7. 不存在source、workflow、dependency、runtime、test、Schema、JSON、Core、Provider、Analyzer或Action Layer变化。

local PASS只资格化candidate bytes，不替代original PR gates、protected exact-head merge、新exact-main gates、fresh readback、
independent reconciliation、finite closeout或post-closeout integrity。

## 6. Final qualification pipeline

本文只有在以下全部成立后才产生条件化freeze effect：

1. candidate exact base、head、tree、commit denominator与五文件scope封存；
2. original Public CI由candidate exact head、attempt 1、完整required-job denominator取得SUCCESS；
3. 合并前重新确认base、head、current main、scope、无冲突且没有新的反证；
4. 通过受保护分支规则按exact expected head合入；
5. 新exact main的Public CI与Browser Smoke各以自己的attempt 1完整通过；
6. README、doc487与project-state走fresh anonymous exact-SHA Render与raw-byte readback，AGENTS与milestones走fresh anonymous
   exact-SHA raw-byte readback；
7. independent reconciliation逐项核对事件身份、状态、doc485不变语义、authority ceiling与停止线；
8. finite closeout覆盖全部预先声明对象，post-closeout integrity无漂移。

任一门失败时，本文、doc485与projection 1.6都保持`NOT_QUALIFIED_NOT_FROZEN`；不得用rerun、后继PASS、手工解释或缩小
denominator洗白。

## 7. 条件化效力与停止线

全部最后门闭合后，本文只产生以下效力：

```text
VERITRAIL_GOAL_ROUTE_0_2_DISPATCH_HISTORY_CORRECTION_QUALIFIED_HISTORY
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_6_FROZEN_CURRENT
PR_549_READER_VISIBLE_RECONCILIATION_FAILURE_RETAINED
WORKBENCH_DEPENDENCY_AUDIT_DEC2026_RECOVERY_QUALIFIED_HISTORY
```

这里冻结的是doc485不变的长期产品方向，以及已经纠正的public projection；不把PR #549原失败world改成qualified world。

随后必须返回fresh CONTROL LOOP。本文不自动授权：

```text
POST_R1_ORACLE_INDEPENDENCE_AUDIT
POST_R1_ORACLE_FALSIFIER_SUITE
CoverageObligation / D / E / FulfillmentRule
Fault Model / corpus / harness / adversarial execution
autonomous long-running post-R1 program
formal human+AI global review
external component installation, fork or modification
Capability Assembly
Action Layer product expansion
```

