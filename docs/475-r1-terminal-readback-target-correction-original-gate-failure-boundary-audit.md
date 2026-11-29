# R1 terminal readiness readback-target correction original-gate 失败边界审计

日期：2026-11-29

> 状态：`R1_TERMINAL_READINESS_READBACK_TARGET_CORRECTION_ORIGINAL_GATE_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED`。
>
> 构造坐标：`main@7222f77751d2f650d7b1eb08549974f598056006`，tree
> `4c36495fdc6287caf8388ce4753318d1091b6a78`。
>
> 受审对象：PR #539 的 original Public CI attempt 1 failure；PR已关闭且未合并。
>
> 影响：`L3_QUALIFICATION_BOUNDARY + L0_DOCUMENTATION / READ_ONLY_FAILURE_BOUNDARY_AUDIT`。本文只保存failure identity、
> qualification effect、未决归因与最小合法后继边界；不修改`docs/project-state.md`、runtime、tests、fixtures、workflow、Schema、Provider、
> Collector、P2/Core oracle、Verdict、doc473或任何frozen semantic bytes。

## 1. CONTROL LOOP进入点

[文档473](473-r1-terminal-readiness-current-state-audit.md)已经由PR #538精确合入当前main。original Public CI
`46234456540`、exact-main Public CI `46239179495`与Browser Smoke `46239179518`均attempt 1 SUCCESS；但fresh milestones
Public Render唯一diagnostic按frozen P2合同以`PARTIAL / CONTENT_TRUNCATED`正确fail closed。failure boundary、failed finite closeout与
integrity SHA-256为：

```text
c030f3d452b0ae0fd4155ffdab4357dcb1bdecb2b13414233d7348295263c96e
4fdd562e7cca0fcfda702c0d53ae962b56e74221983654d6a18ac6c9a67139e0
79da2de81ee949dfcd17920ab8b48e1bcf7c742a4b045781a0a7cec27093a7bb
```

因此doc473仍是`MERGED / ORIGINAL_GATE_PASS / EXACT_MAIN_DUAL_GATES_PASS / READBACK_NOT_QUALIFIED /
NOT_QUALIFIED_HISTORY`。fresh CONTROL LOOP随后只建立docs-only readback-target correction candidate；它不修改P2 oracle，也不使doc473
取得资格。

## 2. PR #539的精确候选身份

PR #539 immutable candidate为：

```text
base    = 7222f77751d2f650d7b1eb08549974f598056006
head    = 23619f8e21182a5640ee180041e832e7b33c8722
tree    = b68f638f104b3c20178e51e13a133164ca0aa471
scope   = README.md
          AGENTS.md
          docs/474-r1-terminal-readiness-current-state-audit-readback-target-correction.md
          docs/milestones.md
commits = 1
files   = 4
```

候选只版本化readback responsibility：bounded README/doc473/doc474继续走P2 Public Render，完整AGENTS/milestones走anonymous
exact-commit raw.githubusercontent、GitHub Contents API与exact Git三向逐字节对账。doc473、project-state与所有产品字节保持base不变。

本地semantic audit四格逐字节一致，focused witness四格各2/2 PASS，global/local hygiene 8/8 PASS，2605条relative links无缺失。
关键local identity为：

```text
semantic projection SHA256 = 43e19718f2decd242968f3e222e964d8f1db9f72dd196108f3099cbc4a219066
audit matrix SHA256         = 2543ed6ae5f6108797eaf80a31bf67a985b31643323f11cfe3b13bab592f2142
focused matrix SHA256       = 0f045f637eba65dc0af8e1558dd967b7d96edcc987a96c303acd36aabc3c211d
hygiene matrix SHA256       = 719dc6735d22132f3f11a3d3fa521d78b6ccddbbdb16f650d906c179768db794
candidate validation SHA256 = 903d336d49bb41c155e880be32aa914cf65a2c2cb04429544ac01241d4655843
local qualification SHA256  = 3d97211a2f68b147dc9c566a0bcabef0e32f1bdca850d6ee1e5fc69addbddf6d
pre-PR seal SHA256          = d1263e4f7d3a900c7271baa8471927177ee904a5037a06abec84a35020a39eec
post-commit seal SHA256     = 1d596864c44b6806d4034c76fa7aea61f0cde4d424f6a9075df0fca7357f30c7
```

这些local PASS只作exact candidate witness，不替代original PR required gate。

## 3. original Public CI直接失败事实

PR #539的original Public CI `46245999048` attempt 1精确绑定上述head。run graph有12个job：

- Workbench、E3 release download acceptance、Review Attention normal Python 3.10/3.13及optimized Python 3.13均SUCCESS；
- Review Attention optimized on Python 3.10 job `141293168859`从`2026-11-29T09:09:35Z`运行至
  `2026-11-29T10:01:35Z`后FAILURE；
- Python 3.10 / 3.13 on Windows两个required barrier随后FAILURE；
- Starter、Acceptance Core、Wheel-only first run、GitHub Evidence wheel-only四个下游job SKIPPED；
- run结论为`FAILURE`，没有rerun。

failed check-run唯一annotation为：

```text
The hosted runner lost communication with the server. Anything in your workflow that terminates the runner process,
starves it for CPU/Memory, or blocks its network access can cause this error.
```

annotation证明的是hosted runner失去通信；列出的process termination、CPU/Memory starvation与network block只是一般可能性，不是本次已证实根因。
结构化failure boundary SHA-256为：

```text
b3638d14256704dfa1b2ffdb56d5ae9ef8048cff46295022754b738f71c48781
```

## 4. PR关闭且未合并

PR #539已经关闭；GitHub REST明确给出`merged=false`与`merged_at=null`。它同时暴露的
`merge_commit_sha=019a1e9faa125e030f10b2ea540c548722a6f529`只是unmerged PR synthetic/test merge identity，不能冒充受保护合并。
corrected closed-state record SHA-256为：

```text
81442fb6e053393d84c31cde985c5d5dafcc0deebc705e32b0d3607a5893a000
```

因此状态固定为：

```text
ORIGINAL_PUBLIC_CI_FAILED
CLOSED_UNMERGED
NOT_QUALIFIED
```

doc474没有进入main。其candidate bytes、local PASS与failure run identity必须保留，但不得被后继PASS回填。

## 5. retained setup与proof-facility事实

PR #539 evidence root继续保留：

1. local semantic attempt 1发现milestones遗漏doc473完整compound `NOT_QUALIFIED_HISTORY`投影；最终字节在PR前修正；
2. focused matrix attempt 1使用错误import root，四格均在产品test执行前失败；
3. Windows wildcard、PowerShell tree revision与attachment-cap setup errors；
4. original failed job log查询返回`log not found: 141293168859`；
5. failure capture attempt 1错误读取source shape，未生成boundary；
6. closed-state capture attempt 1错误要求unmerged PR的synthetic merge SHA为空。

这些identity均为`NON_QUALIFYING / EFFECT_NONE`，且不能解释original gate failure。本审计自己的attachment-cap、PowerShell
`HEAD^{tree}`解析与Windows wildcard setup errors也独立保留。本审计local semantic attempt 1又正确发现milestones只使用了缩写状态而
没有机械投影完整PR #539与doc475 markers；四格均在同一projection proof target上FAIL，产品test没有失败。attempt 1的四格报告、logs与matrix
按原identity保留，候选投影在任何commit、PR或formal qualification前补全。

## 6. 当前证据边界与UNKNOWN

PR #539只修改四份文档；Review Attention runtime、tests与workflow bytes和base相同。这排除了“doc474文案直接改变该job执行路径”，但不能
免除required gate，也不能把hosted runner失联自动命名为GitHub偶发、资源不足、网络故障或产品缺陷。

```text
failed check-run annotation observed = TRUE
job log available                    = FALSE
stable product counterexample        = NOT_ESTABLISHED
doc474 content counterexample        = NOT_ESTABLISHED
runtime semantic defect              = NOT_ESTABLISHED
workflow defect                      = NOT_ESTABLISHED
lower cause                          = UNKNOWN
```

失败发生在约52分钟的optimized Python 3.10 cell；这只提供时间位置，不证明超时、starvation或确定性资源边界。

## 7. 禁止的伪恢复

以下动作不能使PR #539或doc474取得资格：

```text
rerun Public CI 46245999048
retry until PASS
用其他五个SUCCESS job替代required failure
用local四格PASS回填original gate
把annotation中的可能性升级为已知根因
修改required barrier、降低测试或跳过optimized Python 3.10
删除、重命名或覆盖任何FAIL/ERROR/SKIPPED/setup failure/UNKNOWN
把后继candidate的绿灯回填到PR #539
复用doc474 head/tree/attempt作为successor资格
```

## 8. 最小合法后继seam

恢复必须串行进行：

1. 本docs-only failure-boundary audit先通过自己的完整资格链，只冻结PR #539 failure identity、`UNKNOWN`与authority ceiling；
2. 返回fresh CONTROL LOOP，重新核对exact main、失败是否新增稳定反例、doc473未资格状态与原始readback-target问题；
3. 若仍没有产品/测试/workflow反例，才可从新的exact main独立重建versioned readback-target correction successor；
4. successor必须取得新的base/head/tree、local evidence与original attempt，不得复用doc474 candidate资格；
5. 若本审计或successor再次出现同类hosted runner loss，必须保留新identity并重新归层，不得用重复失败作为放宽oracle的理由。

本文不授权直接修runtime、workflow或tests，因为当前没有证据证明这些边界被真实反例击穿。

## 9. 本地审计witness

修正prequalification projection后，Python 3.10.6 / 3.13.13 × normal / `-O`四格对exact base/tree、PR #539
base/head/tree/run/job、failed annotation、12-job graph、retained hashes、closed/unmerged状态、doc473/project-state不变与primary audit continuity
逐字节复核，四格均PASS并产生同一semantic projection：

```text
canonical semantic SHA256 = c3eff98f78333a6344ac0e1671fd0ae0e7408f4410bc164f4a5cb7ab9f17dca8
```

focused witness四格各2/2 PASS，global/local hygiene 8/8 PASS，2604条relative links无缺失。matrix、logs与candidate validation摘要保存在
外置evidence root；focused日志包含非规范化测试耗时，因此正文不把它们的文件摘要写成自引用final-byte obligation。以上只作本文local
witness；不修复或解释PR #539 failure，也不使本文越过original PR gate。

## 10. 当前状态与authority ceiling

```text
R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_FROZEN
R1_TERMINAL_READINESS_CURRENT_STATE_AUDIT_MERGED_READBACK_NOT_QUALIFIED_NOT_QUALIFIED_HISTORY
R1_TERMINAL_READINESS_CURRENT_STATE_AUDIT_READBACK_TARGET_CORRECTION_PR539_CLOSED_UNMERGED_ORIGINAL_GATE_FAILED_NOT_QUALIFIED
R1_TERMINAL_READINESS_READBACK_TARGET_CORRECTION_ORIGINAL_GATE_FAILURE_BOUNDARY_AUDIT_CANDIDATE_NOT_QUALIFIED
R1_TERMINAL_CONTRACT_NOT_PRESENT
R1_PUBLIC_STATE_NOT_CURRENT
POST_R1_ENTRY_NOT_AUTHORIZED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
R2_R6_NOT_STARTED
```

doc473与PR #538 readback failure不被改写；doc474不进入main。本审计也不发布terminal contract、public state或post-R1 authority。

## 11. 本审计自己的资格门

tracked scope只允许：

```text
README.md
AGENTS.md
docs/475-r1-terminal-readback-target-correction-original-gate-failure-boundary-audit.md
docs/milestones.md
```

doc473、project-state、runtime、tests、fixtures、workflow、Schema、Provider、Collector、Core、oracle与全部frozen semantic bytes必须保持
`7222f77…` base bytes。final bytes至少通过exact scope、UTF-8 without BOM、LF/final LF、links/fences/headings、required markers、
retained failure hashes、source/history continuity、`git diff --check`、read-only hygiene与primary `audit.json` continuity。

```text
final docs-only failure-boundary bytes / declared local gates
  -> immutable pre-created PR body seal
  -> original PR required Public CI attempt 1 without rerun
  -> protected exact-head merge
  -> new exact-main Public CI + Browser Smoke
  -> fresh anonymous installed-product README / doc473 / 本文 Render readback
  -> fresh AGENTS / milestones exact-commit public raw + API + Git byte observations
  -> independent reconciliation
  -> finite closeout + post-closeout integrity
  -> FAILURE_BOUNDARY_AUDITED becomes qualified history
  -> return CONTROL LOOP
```

全部门闭合以前，本文只是candidate。闭合后也只能返回CONTROL LOOP判断独立successor；不得自动资格化doc473/doc474，或启动public
Review、post-R1 benchmark、外部开源系统集成、R2–R6及R1后的human+AI全项目检查。
