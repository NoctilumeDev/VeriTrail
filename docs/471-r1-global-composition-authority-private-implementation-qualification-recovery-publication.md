# R1 global composition authority private implementation qualification recovery publication

日期：2026-11-29

> 状态：
> `R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_QUALIFICATION_RECOVERY_PUBLICATION_CANDIDATE_NOT_QUALIFIED`。
>
> exact base：`8bb738eb00ef7184ed08947f2437424423f11097`，tree
> `79a1317411537b855e5455537897e4e8d99c5c12`。
>
> 影响：`L0_DOCUMENTATION / IMPLEMENTATION_QUALIFICATION_RECOVERY_ONLY`。本文不修改runtime、tests、workflow、timeout、
> Schema、Provider、Collector、Core、persistence、public Review、R2–R6、外部开源系统集成或R1后的human+AI全项目检查。
> 自己的完整资格链闭合以前，[文档467](467-r1-global-composition-authority-private-implementation-candidate.md)继续
> `MERGED / NOT_QUALIFIED / NOT_FROZEN`。

## 1. CONTROL LOOP重建结果

PR #531已经使`R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_ALLOWED`生效。PR #532随后以base
`fc3345f032aa4df558cdb86b39284c22b5d99505`、head `3e06107453aff5e4ff32d6e03c003ef9fbaf37a9`、tree
`a9fe9b9672e830991d03c8ac00e3671ea5818a58`把doc467和bounded private owner精确合入
`main@2d56c97db41a208d999bad017cb00cf99c48f66e`。original Public CI `46154246322` attempt 1为15/15 SUCCESS，
Browser Smoke `46158724268` attempt 1为1/1 SUCCESS；但exact-main Public CI `46158724296` attempt 1在Python 3.10
optimized Review Attention job耗尽45分钟外层预算后被取消，两个Windows barrier FAIL，四个后续jobs SKIPPED。

该CANCELLED/FAILURE/SKIPPED链永久保留，没有rerun，也没有fresh readback；所以doc467没有取得exact-main qualification。
后继链严格分离：

- [文档468](468-r1-global-composition-authority-exact-main-ci-budget-correction.md)只把Review Attention job外层预算从45分钟对齐为60分钟；
- [文档469](469-r1-global-composition-ci-budget-correction-reader-visible-failure-boundary-audit.md)只资格化PR #533 README marker=0的
  reader-visible failure boundary；
- [文档470](470-r1-global-composition-ci-budget-correction-reader-visible-public-projection-correction.md)只修正该reader-visible公开投影，并使
  doc468 bounded CI correction取得资格；
- 上述任一后继都没有把PR #532 world改写成PASS，也没有自动资格化或冻结doc467。

PR #535已把doc470精确合入当前`main@8bb738eb00ef7184ed08947f2437424423f11097`。original Public CI
`46188841766`、exact-main Public CI `46193333642`与Browser Smoke `46193333662`均attempt 1 SUCCESS（15/15、15/15、1/1）。
fresh README/doc467/doc468/doc469/doc470 Render与AGENTS/milestones raw-byte observation各有唯一qualifying PASS；doc467 formal
#1–#3的HTTP 503 / PARTIAL / ERROR / UNKNOWN、旧root stale `r1-p534` proof-facility identity以及全部setup history保持原identity。
independent reconciliation、179-artifact finite closeout与post-closeout integrity SHA-256为：

```text
92fb683ae96a984e91d36f68be76fd92780f9910f59e826c4c4cc7d72be8c61b
1b087c5adbc2096c56f0e0a3d8976ad772d4f8e5efbb305c5f51c706e369e7e0
ded6f47e910fc760b023c90b6b1e4605c8ffb1321cf13817cd6838dcd2eef8be
```

这些事实只解除独立qualification recovery publication的阶段阻断；它们不继承给PR #532，也不等于doc467已经qualified。

## 2. exact implementation bytes与未重开的边界

CONTROL LOOP逐字节比较PR #532 candidate head与当前exact main。两个允许的产品/test文件完全相同：

| Path | PR #532 SHA-256 | current exact-main SHA-256 | 结论 |
| --- | --- | --- | --- |
| `plugins/review-attention/src/veritrail_review/_global_review_composition_authority.py` | `ed2cb31b5186aa71bb0da0fc6f02fc4d20e90888ae81376cc4e3a036ccccc9bf` | `ed2cb31b5186aa71bb0da0fc6f02fc4d20e90888ae81376cc4e3a036ccccc9bf` | unchanged runtime |
| `plugins/review-attention/tests/test_global_review_composition_authority.py` | `1a70d1fc6b1a4a0911390766871ddb19adc21ab09177d7e2c2c7f5a3d6686352` | `1a70d1fc6b1a4a0911390766871ddb19adc21ab09177d7e2c2c7f5a3d6686352` | unchanged focused witness |

`3e061074..8bb738eb`之间没有提交触及这两个路径。当前main只增加了CI外层预算proof-facility maintenance及其失败边界、公开投影和
qualification history；没有反例要求重开doc463冻结合同、doc466授权、八个live worlds、private owner语义、Core authority或public停止线。

doc467原local qualification继续只作原candidate witness：final focused四格各10/10 PASS，full Review Attention四格各725 reported，
corrected semantic attempt 2共同摘要为`953f762c737f7ea5edc661953a08ddc1134fb241e21c664c8cef5e208e530b8c`，矩阵SHA-256为
`da1576c53185427f3824b9c3e5f2a1610d5f12742484d25317d820aed22c99b7`。semantic attempt 1的边界过强
`NON_SUCCESS`与全部prequalification/setup failure继续保留。

## 3. 当前证明义务

```text
original engineering problem
    对八个live worlds提供唯一private global composition owner、same-attempt capture、最早failure传播、resource closure与独立admission

current proof obligation
    对已合入但因PR #532 exact-main外层预算取消而未资格化的相同runtime/test bytes，
    从当前exact source + 已资格化60分钟CI地基 + #535新exact-main双门与产品读回建立独立qualification world

proof_is_not_problem_solving  = true
local_not_global              = true
old_failure_rewritten         = false
post_r1_global_check_started  = false
```

本文不解释PR #532取消、PR #533 README marker=0或PR #535 doc467连续三个HTTP 503的唯一底层原因；lower cause保持
`UNKNOWN`。后继PASS只说明新的exact world成立，不改变旧world发生过什么。

## 4. tracked scope与local witness

本publication只允许：

```text
README.md
AGENTS.md
docs/471-r1-global-composition-authority-private-implementation-qualification-recovery-publication.md
docs/milestones.md
```

doc463–470、private runtime/tests、workflow、Schema、Provider、Collector、Core、persistence、public Review、primary `audit.json`与
R2–R6必须保持base bytes。local qualification必须机械验证：exact base/head/tree、四文件scope、UTF-8 without BOM、LF/final-LF、
links/fences/headings、doc467 source/test SHA、PR #532/#533/#534/#535 retained identities、#535 reconciliation/closeout/integrity、
`git diff --check`、双Python普通/`-O` global/local hygiene与primary audit continuity。测试只作witness，不产生state authority。

## 5. qualification pipeline

```text
final docs-only recovery bytes / declared local gates
    -> original PR Public CI 15/15 attempt 1 without rerun
    -> protected exact-head merge
    -> new exact-main Public CI 15/15 + Browser Smoke 1/1
    -> fresh anonymous installed-product README / doc467 / doc468 / doc469 / doc470 / 本文 Render
    -> fresh anonymous AGENTS / milestones / implementation source / focused test raw/API/exact-Git byte observation
    -> independent source-byte / authority / retained-failure / readback reconciliation
    -> finite closeout + post-closeout integrity
    -> doc467 IMPLEMENTATION_CANDIDATE / EXACT_MAIN_VERIFIED / READBACK_QUALIFIED / NOT_FROZEN at most
    -> return CONTROL LOOP
```

任何non-success保留原identity；已PASS目标不得重复。fresh installed-product readback必须清除全部GitHub token、`NO_PROXY`、
`PYTHONPATH`与`PYTHONHOME`，代理只按命令使用`http://127.0.0.1:7897`。相同bytes、测试结果或semantic digest不得继承另一个
attempt、merge或readback identity的资格。

## 6. state ceiling与下一停止线

本文自己的完整资格链闭合以前只能记录：

```text
R1_GLOBAL_COMPOSITION_AUTHORITY_CONTRACT_FROZEN
R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_ALLOWED
R1_GLOBAL_COMPOSITION_AUTHORITY_CI_BUDGET_CORRECTION_READER_VISIBLE_PUBLIC_PROJECTION_CORRECTED_QUALIFIED
R1_GLOBAL_COMPOSITION_AUTHORITY_EXACT_MAIN_CI_BUDGET_CORRECTION_QUALIFIED
R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_CANDIDATE_MERGED_NOT_QUALIFIED_NOT_FROZEN
R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_QUALIFICATION_RECOVERY_PUBLICATION_CANDIDATE_NOT_QUALIFIED
R1_PUBLIC_REVIEW_PRODUCT_NOT_STARTED
R2_R6_NOT_STARTED
```

全部门闭合后，doc467最多成为
`R1_GLOBAL_COMPOSITION_AUTHORITY_PRIVATE_IMPLEMENTATION_CANDIDATE_EXACT_MAIN_VERIFIED_READBACK_QUALIFIED_NOT_FROZEN`。
随后必须返回CONTROL LOOP；只有前提继续成立才可建立独立docs-only implementation freeze publication。不得从本文直接启动public Review、
外部开源系统集成、R2–R6或R1后的human+AI全项目检查。
