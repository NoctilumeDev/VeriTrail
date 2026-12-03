# VeriTrail 产品北极星 0.3 exact-main 资格失败边界审计

日期：2026-12-04

> 当前状态：`VERITRAIL_GOAL_ROUTE_0_3_EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED`。
>
> 构造坐标：`main@6356f4abfa41ebe5abd548815ffc14b7b962cd1a`，tree
> `b4f4577119a76f01cdf20626c2b8515a87e0bb1e`。
>
> 受审对象：[产品北极星与系统定义 0.3 successor](491-veritrail-product-north-star-and-system-definition-0.3-successor.md)
> 经 PR #555 合入以后，在 exact-main Public CI `47208561088` attempt 1 中形成的 required-gate failure。
>
> 影响：`L0_DOCUMENTATION / QUALIFICATION_FAILURE_BOUNDARY_ONLY`。本文只保存失败 identity、资格影响、已成立的
> 产品分类、`UNKNOWN` 上限与最小后继责任；不修改 doc491、Core runtime、tests、fixtures、workflow、Browser collector、
> timeout、retry、Schema、Verdict、post-R1 合同或 machine-readable record，也不授权 Capability Assembly、外部组件接入、
> Action Layer、Task IR、MCP API 或后继 post-R1 seam。

## 1. CONTROL LOOP 触发事实

doc491 只 version bump `PRODUCT_IDENTITY_AND_CONTAINMENT`：VeriTrail 是最终的模型无关、工具无关智能工程控制与资格系统；
`Intent-to-Qualified-Outcome Compiler` 是 VeriTrail 最终产品形态的统一描述；VeriTrail Core 才是内部有界裁决内核。

本次候选的精确 source chain 为：

```text
base       = 6e27b51f6694a45ccfaf3c118d84ef688e45d598
head       = 7ec13f8883208aebb65942c89d668dab8db47a40
merge      = 6356f4abfa41ebe5abd548815ffc14b7b962cd1a
merge tree = b4f4577119a76f01cdf20626c2b8515a87e0bb1e
parents    = 6e27b51f6694a45ccfaf3c118d84ef688e45d598
             7ec13f8883208aebb65942c89d668dab8db47a40
files      = README.md
             AGENTS.md
             docs/491-veritrail-product-north-star-and-system-definition-0.3-successor.md
             docs/project-state.md
             docs/milestones.md
```

本地首轮 marker reconciliation 因 doc491 没有在当前状态块写出 projection 2.0 精确 candidate marker 而失败；同一
candidate 修正后通过。该首败已保留在 doc491 与 milestones，后继成功没有把它改写成从未发生。

PR #555 final head 的 qualifying original Public CI 是 `47198157373` attempt 1：15/15 SUCCESS。更早的
`47198111331` 因同一 final head 上后继 `edited` 事件取得 concurrency 而被取消；其 cancellation-world 下游 failure 不属于
doc491 内容失败，也不被删除或改名为 PASS。PR 最终只使用 `47198157373` 作为 original qualification witness，并以 exact-head
约束完成受保护 merge。

## 2. exact-main 双门不是全绿

合入以后，两条 exact-main workflow 都绑定 merge commit
`6356f4abfa41ebe5abd548815ffc14b7b962cd1a`，且均为 attempt 1：

| 门 | Run | 结果 |
| --- | ---: | --- |
| Browser Smoke | `47208561185` | 1/1 SUCCESS |
| Public CI | `47208561088` | FAILURE |

Public CI 的最终 job 分布是：

```text
SUCCESS = 7
FAILURE = 1
SKIPPED = 4
```

四个 Review Attention 单元、Workbench、E3 release acceptance 与 Python 3.10 on Windows 均 SUCCESS。失败 job 为：

```text
job id      = 144644684886
job         = Python 3.13 on Windows
failed step = Run Core regression tests with assertions disabled
command     = python -O -m unittest -v
failed test = tests.test_bootstrap_run_cli.BootstrapRunCliTests.
              test_same_sealed_authorities_repeat_without_residual_contamination
```

四个后继 distribution/acceptance group 因前驱不是全绿而 SKIPPED。它们没有执行，不能按“未观察到失败”写成 PASS。

Public CI 结构化记录 SHA-256 为：

```text
f66979a54ba8570d1eeb04bc12cf684569cffd7e9eb26698811e80c2c6297fa1
```

failed job log 的 LF-normalized UTF-8 SHA-256 为：

```text
21497cb3496f9ec5d9f6b83511498d0cca4f0b40ba7d75859f2ae0a5595d4d19
```

第一次在 run 尚未终结时读取 failed log，GitHub 只返回“run is still in progress”；这是 preterminal observation limitation，
不改变失败身份。run 终结后才取得完整 568-line failed log。

## 3. 首败的直接事实

失败 assertion 要求 repeatability positive world 的第一次运行为：

```text
execution_status = COMPLETED
verdict           = PASS
browser errors    = empty
```

实际第一次运行保留：

```text
resource_decision        = PROCEED
bootstrap_started        = true
services_ready           = true
browser_started          = true
browser_capture_complete = false
browser_completed        = false
execution_status         = ERROR
stop_reason              = COLLECTOR_ERROR
verdict                  = FAIL
cleanup_complete         = true
```

Browser 失败投影为：

```text
collector     = network:mobile
error_type    = HostSocketNoBufferSpace
method        = GET
url           = http://127.0.0.1:<sealed-port>/
resource_type = document
status        = null
finished      = false
raw failure   = net::ERR_NO_BUFFER_SPACE
```

desktop observation 已经形成；mobile 的首个 loopback document request 失败，后继 viewport observation 未取得完成资格。Browser、
application 与 dependency 的 owned teardown 均完成，端口与 handles 的公开 cleanup observation 没有被省略。

该 step 最终为：

```text
Ran 525 tests in 111.808s
FAILED (failures=1, skipped=1)
```

同一 exact-main 的 Python 3.10 普通与 `-O` Core lane完成；它不能与 Python 3.13 failure 拼接成 exact-main PASS。

## 4. 已冻结分类边界工作正常

[Host socket release-consumer boundary audit](221-m10-browser-host-socket-release-consumer-boundary-audit.md)、
[classification contract](223-m10-browser-host-socket-classification-correction-release-consumer-contract.md)与
[freeze publication](224-m10-browser-host-socket-classification-correction-release-consumer-contract-freeze-publication.md)已经固定：

```text
exact raw Network failure
    -> HostSocketNoBufferSpace private classification
    -> Browser collector failure
    -> COLLECTOR_ERROR / ERROR
    -> required qualification lane fails closed
```

当前产品恰好遵守该链。与 2026-11-16 的
[M10 repeatability exact-main failure](421-r1-m10-repeatability-exact-main-failure-boundary-audit.md)相比，本次同型 test failure 已经保存：

- exact raw Network failure；
- `network:mobile / HostSocketNoBufferSpace` private error type；
- Browser capture/step/cleanup 状态；
- lifecycle event 与 node teardown；
- resource sampling completion。

这说明 docs 422–425 后继建立的 failure-observation correction 在本 world 中生效。它不使正向 test PASS，也不解释 host 为什么耗尽
socket/buffer resource。

当前证据支持：

```text
exact-main required gate failure                         ESTABLISHED
repeatability positive witness observed collector ERROR  ESTABLISHED
raw failure and private collector type retained          ESTABLISHED
cleanup_complete                                         OBSERVED_TRUE
failure-observation facility retained lower facts        OBSERVED_TRUE
doc491 content caused the collector failure               NOT_ESTABLISHED
doc491 product identity contradiction                     NOT_ESTABLISHED
Core classification defect                               NOT_OBSERVED
Subject failure                                           NOT_ESTABLISHED
underlying host resource cause                            UNKNOWN
```

`HostSocketNoBufferSpace` 是精确分类，不是底层原因的完整证明。不得在没有新独立事实时把它升级成某个确定的端口泄漏、Windows runner、
Chromium、Python 3.13、内存压力或仓库实现根因。

## 5. 资格影响与产品语义分离

doc491 的内容语义与它在 merge world 中取得的资格必须分别记账：

```text
content result
    0.3准确修正VeriTrail / Intent-to-Qualified-Outcome / VeriTrail Core的包含关系

qualification result
    merged exact-main没有通过自己预注册的required Public CI
```

因此 doc491 资格链在 exact-main Public CI 处停止：

```text
local candidate gates           = PASS
original PR Public CI           = PASS / 15 of 15
protected exact-head merge      = COMPLETE
exact-main Browser Smoke        = PASS / 1 of 1
exact-main Public CI            = FAILURE
fresh installed-product readback = NOT_STARTED / FORBIDDEN_AFTER_GATE_FAILURE
independent reconciliation      = NOT_STARTED
finite qualifying closeout      = NOT_STARTED
post-closeout integrity         = NOT_STARTED
```

所以当前只能写：

```text
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_PR555_MERGED_EXACT_MAIN_PUBLIC_CI_FAILED_NOT_QUALIFIED_NOT_FROZEN
R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE
```

doc491 仍是合入的候选内容；它没有成为当前冻结 reference。doc485 0.2 继续承担当前冻结路线 reference，不因 0.3 内容更准确就自动失效。

## 6. 被击穿的最小边界

本次失败没有资格重开 `PRODUCT_IDENTITY_AND_CONTAINMENT` 的新语义，也没有资格修改 Core、Browser 分类、failure preservation、
required gate、timeout、retry 或 repeatability oracle。

被击穿的最小边界是：

```text
doc491 exact-main qualification world
+ M10 same-sealed-authorities positive repeatability witness under full-suite load
```

这首先是 qualification failure，不是已证明的 product semantic defect。doc491 是 docs-only patch；当前没有因果证据证明它改变了
runtime、test、fixture、workflow 或 Browser behavior。

## 7. 禁止的伪恢复

以下动作不能使 doc491 或 projection 2.0 取得资格：

```text
rerun Public CI 47208561088
retry until PASS
用PR run 47198157373的15/15覆盖exact-main failure
用Browser Smoke或Python 3.10 PASS覆盖Python 3.13 failure
把四个downstream SKIPPED写成PASS
增加timeout、retry、ignore或host-socket exception
降低required gate或弱化repeatability positive oracle
把COLLECTOR_ERROR改名为Subject failure
把HostSocketNoBufferSpace扩张为已证明的唯一底层根因
修改doc491历史字节以伪装该candidate尚未合入
用后继PASS回填run 47208561088
直接把0.3或projection 2.0标记为FROZEN
借资格失败启动Capability Assembly、Task IR、MCP API或新的post-R1施工
```

## 8. 最小合法后继 seam

恢复必须串行：

1. 本 docs-only failure-boundary audit先通过自己的完整资格链，把 #555 exact-main failure identity、资格影响、正确分类、
   `UNKNOWN` 与 authority ceiling升级为 qualified history；
2. 返回 fresh CONTROL LOOP，从新的 exact main 重新核对 doc491内容、doc485 frozen reference、本审计与当前 post-R1 状态；
3. 若没有新的更早 blocker，可建立一份有独立语义责任的 docs-only 0.3 recovery candidate：它必须把本失败与本审计作为输入历史，
   重新承担自己的 local、original、merge、exact-main、readback、reconciliation 与 closeout；
4. recovery 不是空提交或同 run 重试。它必须显式保留旧失败，并证明 doc491 的冻结内容在新的 exact world 中仍准确；
5. 后继成功最多资格化新的 recovery coordinate，不得回填 #555 或解释 `ERR_NO_BUFFER_SPACE` 的底层原因；
6. 若本审计或后继 recovery 再次出现同型 failure，保留新 identity并返回 CONTROL LOOP，不得把重复失败变成放宽 oracle 的理由。

本审计不授权 runtime/test 修复。只有新证据证明既有实现、test-support topology或资源控制边界被击穿，才允许另行 version/reopen最小
责任面。

## 9. 当前 authority ceiling

```text
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_QUALIFIED_HISTORY
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_3_PR555_MERGED_EXACT_MAIN_PUBLIC_CI_FAILED_NOT_QUALIFIED_NOT_FROZEN
VERITRAIL_GOAL_ROUTE_0_3_EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED
R1_PROJECT_STATE_PUBLIC_PROJECTION_1_8_FROZEN_CURRENT
R1_PROJECT_STATE_PUBLIC_PROJECTION_2_0_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_FIRST_CLAIM_SPECIFIC_EXPECTED_KNOWLEDGE_CONTRACT_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
POST_R1_COUNTEREXAMPLE_BASELINE_NOT_STARTED_NOT_FROZEN
POST_R1_HUMAN_AI_GLOBAL_REVIEW_NOT_STARTED
EXTERNAL_OSS_INTEGRATION_NOT_STARTED_NOT_AUTHORIZED
CAPABILITY_ASSEMBLY_NOT_STARTED_NOT_AUTHORIZED
ACTION_LAYER_PRODUCT_EXPANSION_NOT_AUTHORIZED
```

本文不改变 doc490 的独立候选状态，也不从北极星失败推导 expected knowledge、Oracle、D/E、FulfillmentRule、Fault Model、corpus、
harness或DUT attack的任何新事实。

## 10. 本审计自己的资格门

tracked scope只允许：

```text
README.md
AGENTS.md
docs/492-veritrail-goal-route-0.3-exact-main-qualification-failure-boundary-audit.md
docs/project-state.md
docs/milestones.md
```

doc480、doc485、doc487、doc490、doc491、全部 runtime/tests/workflows/fixtures、Schema 与 post-R1 machine-readable records必须保持
`6356f4a…` base bytes。final bytes至少通过 exact scope、UTF-8 without BOM、LF/final LF、links/fences/headings、required markers、
retained run/job/log identity、source/history continuity、`git diff --check`与read-only hygiene。

首轮local exact-scope gate只使用`git diff --name-only origin/main`枚举文件，因此没有看到尚未加入index的新doc492，并把真实五文件
edited surface误报为四文件。该proof-facility setup failure不修改任何文件、没有资格影响，原输出继续保留；后继检查使用tracked diff与
`git ls-files --others --exclude-standard`的去重并集，不把后继PASS写成首轮从未失败。

后继精简复核已经正确列出五个文件，但PowerShell helper用嵌套数组构造`Compare-Object`输入，导致屏幕上的相同集合仍被误判为
`Exact scope mismatch`。该second proof-facility setup failure同样没有文件副作用或资格影响；修正版先分别追加tracked与untracked
结果、扁平化为字符串数组，再比较精确集合，后继`EXACT_SCOPE_PASS`不覆盖本次假阴性。

修正scope枚举后的第二轮marker reconciliation正确发现README虽已链接doc492并公开0.3 exact-main failure，却遗漏
`VERITRAIL_GOAL_ROUTE_0_3_EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED`精确marker；五个读者投影面只有
四个包含该身份。该reader-visible缺口已补齐，原失败继续保留。

pre-PR逐段diff review又发现候选曾把既有冻结身份`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_FROZEN_REFERENCE`静默改写为新增的
`..._CURRENT` marker。0.2是否继续承担当前reference责任只能由公开投影与正文说明，不能通过发明新身份表达；三处候选投影已经
恢复既有精确marker，该review finding不被删除。

首次post-commit只读核对把PowerShell中的`HEAD^{tree}`作为未加引号的参数传给Git，shell拆解后产生ambiguous revision错误；
commit与worktree均无副作用。后继使用引号保护完整tree-ish并重新观察，不把修正后的tree读取写成首轮已经成功。

```text
final docs-only failure-boundary bytes / declared local gates
    -> original PR required Public CI (new run; not rerun of 47208561088)
    -> protected exact-head merge
    -> new exact-main Public CI + Browser Smoke
    -> fresh anonymous README / doc491 / doc492 / project-state Render readback
    -> fresh anonymous exact-commit AGENTS / milestones raw-byte observation
    -> independent source/failure/problem-identity reconciliation
    -> finite closeout/integrity
    -> VERITRAIL_GOAL_ROUTE_0_3_EXACT_MAIN_QUALIFICATION_FAILURE_BOUNDARY_AUDITED_QUALIFIED_HISTORY
    -> return CONTROL LOOP
```

任何 non-success 保留原 identity并停止。全部最后门闭合后，doc491仍保持`MERGED / NOT_QUALIFIED / NOT_FROZEN`，run
`47208561088`与底层`UNKNOWN`均不回填。随后必须返回 CONTROL LOOP，不能按文档编号自动创建 recovery candidate。

`proof_is_not_problem_solving = true`：把失败边界写清并资格化，不等于底层 host resource 问题已经解决。

`local_not_global = true`：本审计只处理 doc491 的 exact-main qualification failure；正式 human+AI 全项目复核仍是 post-R1 baseline
以后、Capability Assembly以前的独立总门。
