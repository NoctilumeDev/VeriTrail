# 示例目录

第一次使用请从[使用指南](../START_HERE.md)或[十分钟 PASS / 故意 FAIL 黄金路径](../docs/61-starter-single-webapp-golden-path.md)开始，按该入口选择一个示例。
这里保存源码工作区的示例输入、受控目标与验收夹具；它们不随 Core wheel 一并安装，也不是一组需要全部执行的任务。

## 按用途选择

| 目录 | 用途 | 对应合同或说明 |
| --- | --- | --- |
| [minimal](minimal/) | 最小 Plan 与 PASS、FAIL、drift Evidence，认识确定性裁决与 Bundle | [M0 纵向闭环](../docs/04-m0-vertical-slice.md) |
| [starter/single-webapp](starter/single-webapp/README.md) | Starter 黄金路径使用的本地 Web 目标 | [single-webapp 合同](../docs/59-starter-single-webapp-contract.md) |
| [starter/static-site](starter/static-site/README.md) | 无需构建、无远程资源的静态站点目标 | [static-site 合同](../docs/66-starter-static-site-contract.md) |
| [preflight](preflight/) | PROCEED、ABORT 与 STOP_ESCALATION 资源预检输入 | [M1 资源预检](../docs/05-m1-resource-preflight.md) |
| [browser](browser/) | 正负浏览器计划与回环站点夹具 | [M2 浏览器证据](../docs/06-m2-browser-evidence.md) |
| [catalog](catalog/) | 本地 Run Catalog 与轻量自举计划 | [M4 本地 Run Catalog](../docs/08-m4-local-run-catalog.md) |
| [orchestration](orchestration/) | 有界静态目标运行编排计划 | [M5 运行编排](../docs/09-m5-bounded-run-orchestrator.md) |
| [command](command/) | Python / Node 受控命令使用的示例项目 | [M9 受控命令执行](../docs/14-m9-controlled-command-execution.md) |
| [pairing](pairing/) | 四角色配对分析的计划与证据输入 | [M7 配对分析](../docs/11-m7-preregistered-paired-analysis.md) |
| [batch](batch/) | 全因子批次矩阵计划 | [M8 批次矩阵](../docs/12-m8-preregistered-batch-matrix.md) |
| [bootstrap](bootstrap/README.md) | M11 Gate A 的单应用正向与生命周期失败夹具 | [M11 单应用合同](../docs/23-m11-single-node-real-project-contract.md)、[Gate A 记录](../docs/25-m11-gate-a-validation.md) |

## 使用与保留边界

示例文件保持各自合同的原路径。负例、失败输入与历史夹具仍承担复现和证明责任，不能因为名称较旧就删除或改成通过。
示例本身不证明用户项目已经通过验收；生成草案、封存、执行与读取结果按对应指南分别进行。本机工具绑定和运行输出保存在指南指定的本地目录。

需要复现某个阶段时，另见[脚本目录](../scripts/README.md)、[里程碑历史](../docs/milestones.md)与[证据反馈工作法](../docs/working-method.md)。
