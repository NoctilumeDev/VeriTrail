# VeriTrail / 验迹

> 做事留痕，立论有据，结论可验。

VeriTrail 是本地运行的工程证据核验工作台：封存验收条件，收集执行证据，按规则计算结论，保存原件供人复查。

[开始使用](START_HERE.md) · [文档导航](docs/README.md) · [源码地图](#仓库结构) · [历史材料与证据](docs/repository-archives.md)

[![Public CI](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/ci.yml/badge.svg)](https://github.com/NoctilumeDev/VeriTrail/actions/workflows/ci.yml) [![Core v0.13.0](https://img.shields.io/badge/Core-v0.13.0-0B4B50)](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0) [![License](https://img.shields.io/github/license/NoctilumeDev/VeriTrail)](LICENSE)

## 看一个例子

验收条件要求：在真实浏览器中打开首页，点击指定入口后显示预期页面，并保留证据。

这次只运行了单元测试。测试全部通过，但约定的浏览器检查没有执行。在这个只有缺证的示意案例中，结果是 `PENDING`，待补齐证据后再核验。

已有测试的成功不能代替缺失的检查。验迹保存这次结论及其依据，最终是否交付由人决定。

## 十秒认识 VeriTrail

[![先约定检查条件，收集实际证据，按原条件核验，保存结论与依据供人复查](docs/assets/veritrail-at-a-glance.svg)](docs/assets/veritrail-at-a-glance.svg)

## 选择入口

| 我现在要做什么 | 从这里进入 | 内容 |
| --- | --- | --- |
| 第一次使用 | [START_HERE](START_HERE.md) | 安装、最小示例、PASS / 故意 FAIL 路径 |
| 直接使用稳定内核 | [Core 0.13.0](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0) | Plan、Evidence、四 Verdict、Bundle 与只读 Workbench |
| 为本地 Web 项目起草计划 | [Starter](starter/README.md) / [Authoring Skill](skills/veritrail-authoring/SKILL.md) | `single-webapp`、`static-site` 草案与人工确认 |
| 采集公开 GitHub 事实 | [GitHub Evidence 0.1.1](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.1) | 只读平台证据及 Core handoff |
| 修改或研究源码 | [仓库结构](#仓库结构) / [贡献指南](CONTRIBUTING.md) | 各目录职责与对应检查 |
| 查历史实验、审阅包或未合入源码 | [归档入口](docs/repository-archives.md) | 保存分支、Release、清单、SHA-256 与恢复工具 |

## 开始使用

按 [START_HERE](START_HERE.md) 选择安装组合和首跑示例。Core、Starter、Skill、插件分别发行；Starter / Skill 0.2.0 的 Core 0.12.x 兼容通道单独保留。

示例按用途列在 [examples](examples/README.md)。需要复现某个里程碑时，再查 [scripts](scripts/README.md) 中的对应脚本和原合同。

## 已交付能力与边界

- **Core**：封存计划、资源预检、证据采集、确定性裁决、不可变 Bundle、复跑比较与批次分析。
- **Workbench**：本地只读目录、原件和结果展示。SQLite Catalog 是可重建索引，Bundle 保存原始事实。
- **Starter / Skill**：协助生成有限场景的草案，确认与封存由人控制。
- **GitHub Evidence**：采集公开 API / 页面事实，并保留来源。

版本能力以各自发布记录为准，入口层和研究候选的能力不计入稳定 Core。见[发行说明与兼容入口](#发布坐标)。

## 仓库结构

| 目录 | 用途 |
| --- | --- |
| [src/veritrail](src/veritrail/) | Core、CLI、证据与裁决、Bundle / Catalog |
| [web](web/) | Vue / TypeScript 只读工作台，含锁文件、测试与必要静态资源 |
| [starter](starter/) / [skills](skills/) | 独立入口层与 AI 起草 Skill |
| [plugins/github-evidence](plugins/github-evidence/) | GitHub 证据插件 |
| [plugins/review-attention](plugins/review-attention/) | Review Attention 研究实现；状态见原记录 |
| [schemas](schemas/) | 版本化 JSON Schema |
| [examples](examples/README.md) | 最小示例、浏览器、命令、自举与入口层示例 |
| [tests](tests/) | Core / 契约测试及需要保留的夹具；子项目测试位于各自目录 |
| [scripts](scripts/README.md) | 构建、发行及各阶段验收辅助脚本 |
| [docs](docs/README.md) | 使用、架构、合同、发行与历史的分类导航 |
| [.github](.github/) | CI、模板与仓库自动化 |

源码和文档由 Git 保存，完整运行证据和审阅 ZIP 由 [Release](docs/repository-archives.md) 保存。构建产物、虚拟环境和缓存按[仓库清理规则](docs/hygiene.md)管理。

## 系统分层

![VeriTrail 架构：Evidence Producer 采集事实，Core 按 sealed Plan 裁决，Workbench 展示原件与结论。](docs/assets/veritrail-architecture.svg)

Entry 起草计划，Evidence Producer 采集事实，Core 按封存规则裁决，Workbench 展示和追溯。人负责确认条件与最终处置。详见[架构](docs/02-architecture.md)和[证据模型](docs/01-evidence-model.md)。

## 它解决什么

把“运行结束”“测试通过”“证据完整”“验收通过”分开记录，让人能追查一次结论究竟用了哪些条件与证据。

## 结论语言

| 结果 | 含义 |
| --- | --- |
| `PASS` | 对应计划的适用证据与规则支持通过 |
| `FAIL` | 对应规则判定失败 |
| `INCONCLUSIVE` | 冲突、污染或归因问题使结果无法确定 |
| `PENDING` | 仍缺少计划要求的证据 |

执行状态单独记录。ExperimentPlan 与 AcceptancePlan 有各自的判定规则，详见[验收模型](docs/03-acceptance.md)。

## 当前状态

稳定产品发行与研究记录分别查阅。Core 0.13.0 已发布；北极星 0.3 在 PR #555 合入后遇到 exact-main 检查失败，仍未取得冻结资格，0.2 保留为冻结 reference。

[项目状态记录](docs/project-state.md) · [原失败边界](docs/492-veritrail-goal-route-0.3-exact-main-qualification-failure-boundary-audit.md) · [里程碑历史](docs/milestones.md)

## 系统家族与未来边界

Review Attention、Verification Scheduling 及其他候选方向按各自合同推进。[文档导航](docs/README.md#研究与工程历史)提供研究入口；完整资格流水保存在[首页工程记录](docs/readme-engineering-records.md#2026-12-18-整理前首页)。

## 深入阅读

[产品定义](docs/00-product-brief.md) · [系统架构](docs/02-architecture.md) · [证据模型](docs/01-evidence-model.md) · [完整文档导航](docs/README.md)

## 公开证据与安全边界

CI、测试与外部采集结果各自保留来源和适用范围。运行可信本地命令时使用结构化参数、预览和受控进程；Windows Job Object 不构成恶意代码沙箱。安全问题按[安全策略](SECURITY.md)报告。

## 信任与认识论上限

条件是否正确、最初事实是否真实，仍需结合具体项目复查。可追溯的证据链支持复核，不代替证据来源的可靠性判断。完整说明见[产品定义](docs/00-product-brief.md)。

## 阅读路径

- 使用产品：[START_HERE](START_HERE.md)。
- 查代码和文档：[仓库结构](#仓库结构)、[文档导航](docs/README.md)。
- 复核过程：[里程碑](docs/milestones.md)、[首页工程记录](docs/readme-engineering-records.md)、[Agent 工程历史](docs/agents-engineering-records.md)。
- 下载历史材料：[GitHub 归档入口](docs/repository-archives.md)。

## 发布坐标

| 发布线 | 入口 |
| --- | --- |
| Core 0.13.0 | [Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0) · [0.13.0 Release Notes](docs/103-v0.13.0-release-notes.md) |
| GitHub Evidence 0.1.1 | [Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.1) |
| Starter 0.2.0 | [Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/starter-v0.2.0) |
| Authoring Skill 0.2.0 | [Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/authoring-skill-v0.2.0) |
| Core 0.12.x 维护历史 | [Core 0.12.2 发布与公开读回事实](docs/76-core-v0.12.2-release-readback-facts.md) · [0.12.3 读回事实](docs/239-core-v0.12.3-release-readback-facts.md) |
| 2026-12-18 本地材料保存 | [归档说明](docs/repository-archives.md) · [Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/local-archive-2026-12-18) |

## 项目来源与协作

VeriTrail 的方法来自受限单机上的真实工程实践：冻结基线、控制变量、保留反例、回查原件。PlainJournal 的 M0–M8 冻结基线是参考案例之一。

参与开发请读[贡献指南](CONTRIBUTING.md)；自动化协作者读 [AGENTS](AGENTS.md)。公开交流遵守[社区行为准则](CODE_OF_CONDUCT.md)。

## License

[Apache License 2.0](LICENSE)
