# 脚本目录

第一次使用产品请走[使用指南](../START_HERE.md)；选择示例请看[示例目录](../examples/README.md)。
这里按用途索引维护工具与阶段验收脚本，不提供“运行全部脚本”的入口。阶段名称表示来源与合同范围，不表示脚本已经废弃；部分历史阶段脚本仍由[Public CI](../.github/workflows/ci.yml)或[Browser Smoke](../.github/workflows/browser-smoke.yml)消费。

## 日常维护与发行工具

| 脚本 | 用途与阅读入口 |
| --- | --- |
| [check_hygiene.py](check_hygiene.py) | 只读报告已知遗留物与入口链接问题；阶段收口前阅读[仓库遗留物收口门禁](../docs/hygiene.md)。报告不授权删除，也不证明整个主机已经清空。 |
| [download_release_asset.py](download_release_asset.py) | 在有界重试期限内下载指定发行资产；按[发行下载恢复合同](../docs/98-release-download-recovery-correction.md)使用。 |
| [build_authoring_skill.py](build_authoring_skill.py) | 构建或验证 Authoring Skill ZIP；见[E1 发行合同](../docs/63-entry-layer-e1-release-contract.md)、[E3 发行合同](../docs/69-entry-layer-e3-0.2-release-contract.md)。 |
| [github_evidence_release_assets.py](github_evidence_release_assets.py) | GitHub Evidence 发行资产的构建、finalize 与验证工具；见[P4 发行合同](../docs/96-p4-github-evidence-release-contract.md)与[0.1.1 发行记录](../docs/445-r1-github-evidence-0-1-1-public-release-readback-facts.md)。 |

## 按合同选择的验收与资格脚本

这些脚本服务于特定版本、输入、环境与证据身份。复现前先读对应合同及[贡献指南](../CONTRIBUTING.md)，再选择本次变更需要的检查。部分脚本会启动浏览器或受控进程、下载发行物并写出运行材料；目录索引本身不要求执行它们。

| 范围 | 脚本 | 合同与历史入口 |
| --- | --- | --- |
| Core Acceptance 与发行兼容 | [pc2_acceptance_core_freeze.py](pc2_acceptance_core_freeze.py)、[core_013_release_probe.py](core_013_release_probe.py)、[p3_wheel_probe.py](p3_wheel_probe.py) | [PC0 兼容合同](../docs/80-p0-core-compatibility-contract.md)、[PC2 记录](../docs/82-pc2-acceptance-core-freeze-candidate.md)、[Core 0.13.0 发行合同](../docs/100-core-v0.13.0-acceptance-api-release-contract.md)、[P3 handoff 合同](../docs/92-p3-core-handoff-contract.md) |
| Starter / Authoring Skill | [starter_single_webapp_acceptance.py](starter_single_webapp_acceptance.py)、[authoring_skill_acceptance.py](authoring_skill_acceptance.py)、[entry_layer_e1_acceptance.py](entry_layer_e1_acceptance.py)、[entry_layer_e3_acceptance.py](entry_layer_e3_acceptance.py) | [Starter 说明](../starter/README.md)、[Authoring Skill 合同](../docs/60-authoring-skill-contract.md)、[E1](../docs/63-entry-layer-e1-release-contract.md)、[E3](../docs/69-entry-layer-e3-0.2-release-contract.md) |
| M3–M5 Workbench / Catalog / 编排 | [m3_workbench_acceptance.py](m3_workbench_acceptance.py)、[m4_catalog_acceptance.py](m4_catalog_acceptance.py)、[m5_orchestrator_acceptance.py](m5_orchestrator_acceptance.py) | [M3](../docs/07-m3-vue-workbench.md)、[M4](../docs/08-m4-local-run-catalog.md)、[M5](../docs/09-m5-bounded-run-orchestrator.md) |
| M6–M8 比较 / 配对 / 批次 | [m6_comparison_acceptance.py](m6_comparison_acceptance.py)、[m7_pairing_acceptance.py](m7_pairing_acceptance.py)、[m8_batch_acceptance.py](m8_batch_acceptance.py)、[m8_batch_browser_acceptance.py](m8_batch_browser_acceptance.py) | [M6](../docs/10-m6-deterministic-rerun-comparison.md)、[M7](../docs/11-m7-preregistered-paired-analysis.md)、[M8](../docs/12-m8-preregistered-batch-matrix.md) |
| M9–M10 命令与自举 | [m9_command_acceptance.py](m9_command_acceptance.py)、[m10_stress_acceptance.py](m10_stress_acceptance.py) | [M9](../docs/14-m9-controlled-command-execution.md)、[M10](../docs/15-m10-bounded-project-bootstrap.md)、[M10 压力审计](../docs/19-m10-bounded-stress-audit.md) |
| M11 真实项目 | [m11_gatea_acceptance.py](m11_gatea_acceptance.py)、[m11_gateb_acceptance.py](m11_gateb_acceptance.py)、[m11_gateb_workbench_acceptance.py](m11_gateb_workbench_acceptance.py) | [M11 合同](../docs/23-m11-single-node-real-project-contract.md)、[Gate A](../docs/25-m11-gate-a-validation.md)、[Gate B](../docs/27-m11-gate-b-validation.md) |
| M12 Workbench 展示与终验 | [m12_r1_shell_acceptance.py](m12_r1_shell_acceptance.py)、[m12_r2_runs_acceptance.py](m12_r2_runs_acceptance.py)、[m12_d1_comparison_acceptance.py](m12_d1_comparison_acceptance.py)、[m12_d2_pairing_acceptance.py](m12_d2_pairing_acceptance.py)、[m12_d3_batch_acceptance.py](m12_d3_batch_acceptance.py)、[m12_e_browser_evidence_acceptance.py](m12_e_browser_evidence_acceptance.py)、[m12_f_final_acceptance.py](m12_f_final_acceptance.py) | [M12 设计计划](../docs/28-m12-palace-workbench-design-plan.md)、[视觉参考合同](../docs/47-m12-visual-reference-contract.md)、[终验记录](../docs/51-m12-f-final-validation-facts.md) |
| M14 发布收束 | [m14_inknarratives_acceptance.py](m14_inknarratives_acceptance.py) | [M14 最终验证与发行合同](../docs/54-m14-final-validation-and-release-contract.md) |
| P3 / P4 真实 GitHub 链路 | [p3_real_github_acceptance.py](p3_real_github_acceptance.py)、[p4_real_github_acceptance.py](p4_real_github_acceptance.py) | [P3 handoff 合同](../docs/92-p3-core-handoff-contract.md)、[P4 发行合同](../docs/96-p4-github-evidence-release-contract.md) |
| Post-R1 有界资格设施 | [post_r1_oracle_falsifier_qualification.py](post_r1_oracle_falsifier_qualification.py)、[post_r1_expected_knowledge_qualification.py](post_r1_expected_knowledge_qualification.py) | [doc489 Oracle falsifier 资格记录](../docs/489-post-r1-first-claim-specific-oracle-falsifier-qualification-candidate.md)、[doc490 ExpectedKnowledgeContract 候选](../docs/490-post-r1-first-claim-specific-expected-knowledge-contract-candidate.md) |

## 历史与状态

脚本路径与历史合同继续原位保留。一次重新执行不会改写旧失败，也不会自动继承或升级另一提交、Plan、attempt 的资格。
完整来源见[里程碑历史](../docs/milestones.md)；状态阅读见[项目状态投影](../docs/project-state.md)，判断方法见[证据反馈工作法](../docs/working-method.md)。
