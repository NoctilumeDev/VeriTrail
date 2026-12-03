# Workbench dependency audit 2026-12 recovery candidate

日期：2026-12-03

> 候选状态：`WORKBENCH_DEPENDENCY_AUDIT_DEC2026_RECOVERY_CANDIDATE_NOT_QUALIFIED`。
>
> 构造坐标：`main@3dffc6c0d67ecfaf3346793f0d5c82331b9b22b9`，tree
> `356127bc7a86c6a7846576969d1c51d4dad67611`。
>
> 影响：`L1_MAINTENANCE / WORKBENCH_DEV_DEPENDENCY_BOUNDARY_ONLY`。本候选不修改
> goal-route 0.2 successor、workflow、Workbench source/tests、runtime、Schema、M/R1/post-R1合同、
> Claim/Case/Oracle/Coverage语义或任何public product surface。

## 1. 触发事实与归层

PR #549的当前head为`90adab408fae518c073b4aa44c15a44491bb417f`。其original Public CI
`46931123375` / run #1325 / attempt 1真实结束为13 SUCCESS、1 FAILURE、1 SKIPPED。唯一根失败job
`143639865523`是`Workbench tests, lint, build, and audit`：179项测试、lint、type-check与production build均通过，
随后固定命令

```text
npx --yes npm@11.19.1 audit --audit-level=moderate --registry=https://registry.npmjs.org
```

报告13个vulnerabilities（1 moderate、11 high、1 critical）并以exit 1停止。Starter job只因上游required
job失败而SKIPPED，不是独立根因。旧head`ee1b45b40a892bd34768352df7caf6bcb5c8a875`的edited run
`46929377397`被后继synchronize run按workflow concurrency取消，继续只作旧坐标历史。

PR #549只修改5个文档文件；其base与head的`web/package-lock.json` blob均为
`2ebdeec76eee0b6368f202aebdccf58ecd184945`，raw SHA-256均为
`ff6b4bb86dbe3c369d29f6230633b7db57c73a650ddc3fe923e6d5c821aa9904`。同一exact main、同一lock、
同一Node `22.23.5`与同一`npm@11.19.1` audit命令在2026-11-30的exact-main run
`46491816458`报告0 vulnerabilities。因此当前证据只支持：

```text
PR #549 original required gate failure        = TRUE
goal-route successor content regression       = NOT_ESTABLISHED
worktree / local proxy as server-side cause    = NOT_ESTABLISHED
shared Workbench dependency audit failure      = TRUE
external advisory activation after prior gate = TRUE
```

后继修复不得回填或覆盖#549 attempt 1，也不得把旧的0-vulnerability timed observation续期到当前world。

## 2. 新公告与受影响图

GitHub Advisory Database在2026-12-01发布了本次决定性记录：

| Advisory | Package | 当前版本 | 公告范围 | 当前来源 |
| --- | --- | --- | --- | --- |
| `GHSA-ghv9-86vm-4v8m` | `cross-spawn` | `7.0.6` | `>=7.0.0, <7.1.0` | ESLint dev chain |
| `GHSA-qxr8-q827-836c` | `glob` | `14.0.3` | `>=13.0.5, <=14.0.5` | direct dev pin与`js-beautify` path |
| `GHSA-cf2h-pxjq-68xw` | `minimatch` | `11.0.4` | `>=11.0.0, <=11.0.6` | direct dev pin与多条tooling path |
| `GHSA-c859-jr93-m5j4` | `minimatch` | `11.0.4` | `>=7.4.0, <=11.0.7` | 同上 |
| `GHSA-hqmv-qgp3-jx75` | `minimatch` | `11.0.4` | `>=11.0.3, <=11.0.7` | 同上 |

这些copy都属于Workbench开发/CI图，不是浏览器production bundle的直接运行依赖；但required gate明确审计完整dev graph，
且同仓库PR执行会运行这些工具，因此不能以“不是production dependency”跳过或降低audit level。

现存Dependabot PR #482同时升级11组Workbench依赖、修改大量无关lock节点，而且其候选仍未处理`cross-spawn`新公告，
不具备本次最小修复资格。

仓库`.github/dependabot.yml`只排除semver major并按周调度，没有minimum release age或cooldown门；本次三个候选均保持原major，
没有绕过已声明的依赖等待策略。

## 3. 最小修复

本候选只修改`web/package.json`与由`npm@11.19.1`生成的`web/package-lock.json`：

| 对象 | 旧值 | 候选值 | 责任 |
| --- | --- | --- | --- |
| transitive override | 无 | `cross-spawn@7.1.2` | 把ESLint path固定到公告范围外 |
| direct dev + override | `glob@14.0.3` | `glob@14.0.7` | 保持14.x并离开`<=14.0.5` |
| direct dev + override | `minimatch@11.0.4` | `minimatch@11.0.10` | 保持11.x并离开`<=11.0.7` |

没有运行`npm audit fix --force`，没有升级Vue、Vite、Vitest、ESLint、TypeScript、jsdom或其他工具链。
lock semantic diff只改变root声明与5个必要package nodes：`cross-spawn`、`glob`、`minimatch`、
`@isaacs/nonrecursive-glob-match`及`brace-expansion`。

候选文件SHA-256为：

```text
web/package.json       7bf53713368d974cd9559db9fd8183f3110a66b18673511ba6a7cc0dc8a42d76
web/package-lock.json  301eb15fec1aeaf8521fb63a4e27da8caa6c1b9204415e55c17c6a0d51921ee5
```

## 4. 本地验证与保留失败

在Windows、Node `24.14.0`、固定`npm@11.19.1`生成/安装/审计环境中：

```text
npm install --package-lock-only --ignore-scripts  PASS / 0 vulnerabilities
npm ci                                            PASS / 218 packages
14 files / 179 Workbench tests                    PASS
eslint --max-warnings=0                           PASS
type-check + production build                     PASS
npm audit --audit-level=moderate                  PASS / 0 vulnerabilities
npm ls cross-spawn glob minimatch --all           PASS / exact deduped graph
git diff --check                                  PASS
```

本地Node 24属于manifest声明的`>=22.12.0`支持域，但不能替代required remote Node 22 lane；原始PR门必须真实运行。

首次本地exact-base audit命令超过wrapper 30秒yield窗口，后续进程检查未发现仍运行的匹配进程，但没有取得完整terminal
output，因此只作`LOCAL_REPRO_CAPTURE_INCOMPLETE / NON_QUALIFYING`。另一次坐标读取把未加引号的
`HEAD^{tree}`交给PowerShell后被错误解析并失败；后继只能用显式引用重取，不能把该setup failure写成未发生。

## 5. 候选资格链与停止线

tracked scope只允许：

```text
AGENTS.md
docs/486-workbench-dependency-audit-dec2026-recovery.md
docs/milestones.md
web/package.json
web/package-lock.json
```

候选必须依次通过：

```text
final local scope / bytes / dependency graph / Workbench gates
    -> original PR Public CI 15/15（禁止rerun洗白）
    -> exact-head protected merge
    -> new exact-main Public CI 15/15 + Browser Smoke 1/1
    -> fresh anonymous exact-main doc/raw readback
    -> independent reconciliation + finite closeout
    -> WORKBENCH_DEPENDENCY_AUDIT_DEC2026_RECOVERY_QUALIFIED_HISTORY
    -> fresh CONTROL LOOP
```

任何门失败都保留原身份并停止。该维护闭合也不使#549通过；goal-route successor必须从新的exact main重新绑定候选坐标，
取得自己的original/exact-main gates、readback、reconciliation与closeout。

当前只能记录：

```text
PR_549_CURRENT_HEAD_ORIGINAL_PUBLIC_CI_FAILED_RETAINED
VERITRAIL_GOAL_AND_METHOD_ROUTE_0_2_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN
WORKBENCH_DEPENDENCY_AUDIT_DEC2026_RECOVERY_CANDIDATE_NOT_QUALIFIED
POST_R1_ORACLE_INDEPENDENCE_AUDIT_NOT_STARTED
CAPABILITY_ASSEMBLY_NOT_STARTED_NOT_AUTHORIZED
```

本候选不得修改workflow、弱化audit、混入Dependabot批量升级、合并#549、启动Oracle施工、外部组件接入、Action Layer或
Capability Assembly。
