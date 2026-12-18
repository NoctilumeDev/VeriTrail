# 文档导航

[仓库首页](../README.md) · [开始使用](../START_HERE.md) · [历史材料与证据](repository-archives.md)

按要做的事选择入口。编号文档保留原路径，合同、失败记录和旧链接继续可查；不需要从 00 顺序读到最后。

## 使用与开发

| 要做的事 | 入口 |
| --- | --- |
| 安装与第一次运行 | [START_HERE](../START_HERE.md) |
| 完成一次 PASS / 故意 FAIL | [Starter 黄金路径](61-starter-single-webapp-golden-path.md) |
| 找示例数据与计划 | [examples 导航](../examples/README.md) |
| 起草项目计划 | [Starter](../starter/README.md)、[Authoring Skill](../skills/veritrail-authoring/SKILL.md) |
| 修改源码、运行对应检查 | [贡献指南](../CONTRIBUTING.md)、[脚本导航](../scripts/README.md) |
| 自动化协作 | [AGENTS](../AGENTS.md)、[工作法](working-method.md) |
| 整理文件和构建缓存 | [仓库清理规则](hygiene.md) |

## 理解架构

| 主题 | 文档 |
| --- | --- |
| 产品目标与边界 | [00 · 产品定义](00-product-brief.md) |
| 证据与原件 | [01 · 证据模型](01-evidence-model.md) |
| 组件与数据流 | [02 · 系统架构](02-architecture.md)、[架构图](assets/veritrail-architecture.svg) |
| 验收规则 | [03 · 验收](03-acceptance.md) |
| 已冻结阶段的职责 | [里程碑索引](milestones.md) |

## 发行与兼容

| 发布线 | 说明与依据 |
| --- | --- |
| Core 0.13.0 | [发布说明](103-v0.13.0-release-notes.md)、[公开读回](106-core-v0.13.0-release-readback-facts.md) |
| Starter / Authoring Skill 0.2.0 | [入口层发布说明](70-entry-layer-e3-0.2-release-notes.md)、[安装组合](../START_HERE.md) |
| GitHub Evidence 0.1.1 | [Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/github-evidence-v0.1.1)、[发行读回](445-r1-github-evidence-0-1-1-public-release-readback-facts.md)、[后继资格记录 §3](446-r1-picomatch-advisory-withdrawal-workbench-audit-readback-qualification-recovery.md#3-public-011-产品坐标已经形成并冻结) |
| Core 0.12.x 历史 | [0.12.0](57-v0.12.0-release-notes.md)、[0.12.2](76-core-v0.12.2-release-readback-facts.md)、[0.12.3](239-core-v0.12.3-release-readback-facts.md) |

发行文件从 [GitHub Releases](https://github.com/NoctilumeDev/VeriTrail/releases) 获取。不同包的版本与兼容关系分别记录，不将旧合同中的“当前”当作统一安装版本。

## 研究与工程历史

| 想查什么 | 入口 |
| --- | --- |
| 研究状态、候选和原失败 | [项目状态记录](project-state.md) |
| 每阶段的合同、事实和冻结坐标 | [里程碑索引](milestones.md) |
| 整理前首页中的资格流水 | [首页工程记录](readme-engineering-records.md#2026-12-18-整理前首页) |
| 整理前 AGENTS 中的施工记录 | [Agent 工程历史](agents-engineering-records.md) |
| 北极星 0.3 候选及其失败边界 | [doc491](491-veritrail-product-north-star-and-system-definition-0.3-successor.md)、[doc492](492-veritrail-goal-route-0.3-exact-main-qualification-failure-boundary-audit.md) |
| 独立实验、审阅包和未合入源码 | [GitHub 归档入口](repository-archives.md) |

历史文档中的 SHA、PR、attempt、失败与资格标记保持原记录。需要查具体编号时，可在本目录按文件名搜索；相同组件的后继文件可能属于不同轮次。

## 图片与参考资产

- [assets](assets/)：首页、架构与工作台文档使用的图片。
- [design-references/m12](design-references/m12/)：M12 合同绑定的视觉参考。
- [web/public/fixtures](../web/public/fixtures/)：工作台使用的示例原件与夹具。

这些文件仍有文档、界面或历史依据用途，按[清理规则](hygiene.md)保留。
