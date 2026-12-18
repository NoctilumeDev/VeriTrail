# GitHub 归档入口

[仓库首页](../README.md) · [文档导航](README.md)

本页把旧 VeriTrail 的源码、历史文档、发行包和审阅证据连接起来。按材料用途选择下载内容，无需先找到作者电脑上的目录。

## 材料放在哪里

| 材料 | GitHub 位置 | 使用方式 |
| --- | --- | --- |
| 产品源码、文档、锁文件与最小夹具 | [main](https://github.com/NoctilumeDev/VeriTrail/tree/main) 及版本标签 | 克隆仓库；安装入口见 [START_HERE](../START_HERE.md) |
| 已发布的 wheel、sdist、工作台包 | [Releases](https://github.com/NoctilumeDev/VeriTrail/releases) | 选择对应版本，按随包摘要核验 |
| 2026-12-18 保存的未合入源码与文档 | [保存分支目录](https://github.com/NoctilumeDev/VeriTrail/tree/6f84393ce009231c9d20625331decd2bd9ecad55/archives/local-2026-12-18) | 按原工作区分开保存；不是 main 产品实现 |
| 原有未上传提交 | [2f61c00 原提交](https://github.com/NoctilumeDev/VeriTrail/commit/2f61c0051c3a87320bd6804ebf62e17502fc9b3d) | 由 `archive/local-github-evidence-20261218` 分支保留 |
| 审阅包、运行记录、独立实验原件 | [2026-12-18 归档 Release](https://github.com/NoctilumeDev/VeriTrail/releases/tag/local-archive-2026-12-18) | ZIP + 逐文件清单 + SHA-256 |
| 归档核验与清理回执 | 同一 Release 的 `READBACK.json`、`GITHUB-RESTORE.json`、`FINAL-LOCAL-CLEANUP.json` | 查看各次恢复核验与清理范围；早期局部清理另存于 `LOCAL-CLEANUP.json` |
| 旧本地分支、标签与工作区坐标 | 同一 Release 的 `OLD-LOCAL-REFS.json` | 将原分支名和工作区对应到 GitHub 已保存的 Git 对象 |
| 历史实验引用的嵌套仓库 | 同一 Release 的 `inknarratives-076be2f9.bundle`、`NESTED-REPOSITORY.json` | 恢复当时实验使用的独立 Git 历史 |

该归档 Release 是材料保存版本，不是新产品发行。它的标签指向首次归档提交 `64220017c3cbf7791899ab3a7c8561fdf5e0ac2e`；后续补充源码在保存分支提交 `6f84393ce009231c9d20625331decd2bd9ecad55`，上表直接链接完整提交。

## 2026-12-18 证据包怎么找

| 组别 | ZIP | 逐文件清单 | 包摘要 |
| --- | --- | --- | --- |
| 主归档 | `veritrail-evidence-001.zip` | `evidence-manifest.json` | `SHA256SUMS.txt` |
| 补充独立实验 | `veritrail-extra-evidence-001.zip` | `supplement-evidence-manifest.json` | `SUPPLEMENT-SHA256SUMS.txt` |

清单记录原位置、归档成员和每份原件的 SHA-256。相同字节可能共用一个 ZIP 成员，`original_member` 保留各副本原来的相对位置；历史本机绝对路径用于追溯，不要求重建相同盘符。

## 查验或恢复一份归档

1. 从归档 Release 下载相应组的 ZIP、清单与摘要，放进同一个下载目录。
2. 从[保存分支](https://github.com/NoctilumeDev/VeriTrail/blob/6f84393ce009231c9d20625331decd2bd9ecad55/archives/local-2026-12-18/restore_evidence.py)获取 `restore_evidence.py`；需要源码对应关系时，同时查看该分支的 `source-manifest.json` 和 `supplement-source-manifest.json`。
3. 先核验；需要恢复目录树时，再指定一个新的输出目录。

```powershell
# 只核验主归档，不写出文件
python restore_evidence.py ./downloads

# 核验补充归档
python restore_evidence.py ./downloads --manifest supplement-evidence-manifest.json

# 恢复到两个新的目录
python restore_evidence.py ./downloads --output ./restored-main
python restore_evidence.py ./downloads --manifest supplement-evidence-manifest.json --output ./restored-supplement
```

历史实验脚本按原环境保存，复跑时按当前环境调整路径。恢复原件、复现历史实验、验证当前产品是不同操作；本页提供材料入口，不将材料保存等同于所有环境都已复现。

## 恢复旧工作区坐标与嵌套仓库

`OLD-LOCAL-REFS.json` 保留原本地分支和标签名称，以及各工作区的 HEAD。先完整克隆 VeriTrail，再按清单中的提交建立需要的工作区；不必重新建立所有历史工作区。清单中的对象已在独立 GitHub 克隆中核对为远端可达。

历史实验里的 InkNarratives 是独立仓库，不属于 VeriTrail 的 Git 对象库。下载对应 bundle 与 `NESTED-REPOSITORY.json` 后，按清单核验 SHA-256，再恢复：

```powershell
git clone ./inknarratives-076be2f9.bundle ./restored-inknarratives
git -C ./restored-inknarratives bundle verify ../inknarratives-076be2f9.bundle
git -C ./restored-inknarratives fsck --full
```

恢复核验使用独立目录中的 GitHub 克隆和 Release 下载件，涵盖发行包安装、示例 PASS/FAIL 卷宗生成、工作台读回以及归档逐文件摘要。`GITHUB-RESTORE.json` 记录实际版本和结果，不需要作者原来的源码目录。构建缓存和虚拟环境可重新生成；本机 IDE 设置及 Git 配置另行私下保存，不是产品运行依赖。

## 整理前的文档仍然在哪

- [首页工程记录](readme-engineering-records.md)保留旧首页各代状态与入口。
- [Agent 工程历史](agents-engineering-records.md)保留整理前 AGENTS 全文。
- [里程碑](milestones.md)、编号合同、JSON 记录与原文件路径保持不变。
- 精确原文件也可直接查看 [README@227cc93](https://github.com/NoctilumeDev/VeriTrail/blob/227cc93f06d0f02eb00f4651c9168592a1141ff6/README.md) 与 [AGENTS@227cc93](https://github.com/NoctilumeDev/VeriTrail/blob/227cc93f06d0f02eb00f4651c9168592a1141ff6/AGENTS.md)。

## 本地清理的衔接

源码在 Git，证据在 Release，可重建构建物按[清理规则](hygiene.md)管理。早期 `LOCAL-CLEANUP.json` 记录局部清理，`FINAL-LOCAL-CLEANUP.json` 记录完整恢复核验后的实际清理范围。清理只针对清单内的旧 VeriTrail 路径；新验迹、其他仓库和未列出的工作区相邻目录独立保留。
