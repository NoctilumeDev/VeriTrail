# VeriTrail 项目指令

## 0. 必读工作法

开始任何 VeriTrail 施工、审计、状态判断或“下一步”选择以前，**MUST READ**
[证据反馈工作法](docs/working-method.md)。该文件规定本项目的 `CONTROL LOOP` 与
`QUALIFICATION PIPELINE`；文档编号、README、roadmap 和绿色 CI 均不得替代这两个过程。

最小不变量如下：

- 工作法只规定**怎样判断与施工**，不保存当前项目事实；当前 SHA、状态、authority 与下一合法 seam 必须每次从
  exact main 和保留证据重新构造；
- 用户在聊天中提供的日志、判断与草稿只作线索；material claim 必须回到源码、冻结合同、原始 PR attempt、
  exact-main gates、Artifact 与 fresh product readback 复核；
- 先执行外层证据反馈回路，确认当前问题与最小授权仍成立；之后才允许进入本轮资格链；
- target state 可以条件化写入 publication，但全部冻结门闭合以前不得宣称生效；
- 测试只作 witness，不拥有合同扩张、reason 解释、状态升级或下一阶段授权；
- 相同 patch、内容、摘要或 semantic result 不继承另一个 exact coordinate、attempt 或 continuation 的资格；
- 碰到矛盾先保现场并归层，不能先修、先重跑或把后来的 PASS 用来覆盖先前事实；
- frozen scope 禁止静默修改；真实反例可以显式 reopen/version bump 被击穿的最小边界并重新资格化；
- publication 形成新事实后必须返回外层回路；不得按文档编号自动进入下一阶段。

重大阶段退出或 release closeout 前，**MUST READ**
[仓库遗留物收口门禁](docs/hygiene.md)。该门禁只处理已失去职责的施工残留，不授予产品语义、冻结状态或
下一阶段施工权。R1 合同、审计、首败、fixtures、Schema、readback identity，以及仍承担视觉或运行职责的
资产均有明确 owner；不得因为“旧”“大”或当前入口未直接引用就删除。

## 项目与文档入口

- [仓库首页](README.md)介绍产品与使用入口；[文档导航](docs/README.md)按用途查合同、架构与历史。
- [START_HERE](START_HERE.md)用于安装和首次使用；[CONTRIBUTING](CONTRIBUTING.md)列出对应变更的验证命令。
- 历史施工状态已完整移至[Agent 工程历史](docs/agents-engineering-records.md)；按受影响组件查阅，不把历史“下一步”作为新任务。
- [项目状态记录](docs/project-state.md)和[里程碑](docs/milestones.md)保留各代资格与失败；本次文件整理不改变它们。
- [GitHub 归档入口](docs/repository-archives.md)连接源文件保存分支、Release 证据和核验清单。

## 发行坐标与研究边界

当前 Latest Core 已由后述 0.13.0 发布闭环更新：`CORE_0.13.0_RELEASED`。
具体记录见 [Core 0.13.0 发布与公开读回事实](docs/106-core-v0.13.0-release-readback-facts.md)。
Starter / Authoring Skill 0.2.0 的 Core 0.12.x 兼容通道仍独立保留；安装组合以 [START_HERE](START_HERE.md)为准。

北极星 0.3 在 PR #555 合入后的 exact-main 检查失败，仍未取得冻结资格；0.2 保留为冻结 reference。
保留原失败：[doc492](docs/492-veritrail-goal-route-0.3-exact-main-qualification-failure-boundary-audit.md)。
本次目录整理不重启该研究链，不修改其合同或验收条件。

## 核心原则

- 控制变量法是产品核心：一个可归因实验只能有一个主要变量。其他变量必须冻结、记录为受控变量，或明确列为干扰/未知变量。
- 单变量证明因果，组合批次验证交互，固定种子随机扰动寻找偶发故障，代表性全链路形成系统级结论。
- 运行状态与验收结论分离。资源中止使用 `ABORTED`；证据不足使用 `PENDING`；变量污染或无法归因使用 `INCONCLUSIVE`；不得借硬件限制伪造 `PASS/FAIL`。
- 吞吐目标可以受资源限制，一致性、安全和其他硬性不变量不能降级。
- 实验开始前冻结计划、断言、停止线和裁决规则。观察结果后若需修改，创建新计划版本并保留旧运行，不得移动原实验的判定标准。
- 重要结论应支持重复、配对或反事实复跑；验迹自身的 CPU、内存、连接和采样开销与被测对象分开记录。

## 开发与资源边界

- 优先建立最小纵向闭环，再扩展适配器；不要先堆积导入器、仪表盘或中间件集成。
- 16 GB Windows 主机默认串行或受限微并行。测试必须有启动前资源预检、软/硬停止线、现场保存和批次清理确认。
- v0 架构规划使用 Python Core、SQLite、Vue Workbench 和 Playwright/CDP；当前冻结基线已包含
  Python Core、可重建 SQLite Catalog、固定回环只读 API、Vue Workbench 与 Playwright/CDP。
  不要求 Docker、MQ、搜索或外部云服务。
- M3 Workbench 只读消费 Report/Evidence/Manifest 和浏览器附件，不在前端重新裁决，不修改
  M0–M2 Schema；M3 本身不包含 SQLite、本地 API 或自举闭环，这些由 M4 独立合同交付。
  不能把 M3/M4 的只读 UI 与轻量自举当成计划编辑或执行编排已经完成。
- M4 必须保持 Bundle 为权威事实、SQLite 为可重建派生索引、服务为固定回环只读
  API；不得在该里程碑加入在线写、文件监视、跨 Run 差异、任意命令或被测对象生命周期管理。
- M5 冻结基线只允许 Core 内置的 `STATIC_HTTP` 目标适配器；不得扩大为任意 Shell、外部
  可执行文件、npm/Maven、Docker、中间件或项目服务生命周期管理。Plan 0.4 必须向后兼容，
  所有异常路径先清理再形成证据，定义和自动化都不得冒充真实运行。
- M6 冻结合同只比较两个不同 Run ID、同 sealed Plan 的不可变 Bundle，生成独立 Comparison
  Bundle；不得修改来源 Verdict、自动挑选成功 Run、把 Comparison 写进 M4 Run-only Catalog，
  或把同计划复跑一致性扩张为处理组因果结论。
- M7 冻结合同固定 `BASELINE -> TREATMENT -> RESTORED_BASELINE -> NEGATIVE_CONTROL` 四角色，
  新增独立 PairingPlan/PairedAnalysis；不得修改 M0–M6 契约、删减不利角色、把配对结果写成
  来源 `PASS/FAIL`，或扩大为统计显著性、组合变量与任意执行器。
- M8 冻结合同使用独立 BatchPlan/BatchAnalysis 表达 4–16 格全因子 Profile；确定性 coverage
  必须先完成，seed 只能改变 perturbation 顺序，不能改变成员或补写缺格。M8 不执行来源 Run、
  不证明真实并行，不把 Profile 信号写成组件级因果或来源 `PASS/FAIL`。
- v0 不接受任意 Shell 字符串执行。若未来引入命令执行，必须采用结构化参数、显式预览、最小权限和可审计允许列表。
- M9 Windows 进程后端锁定为项目虚拟环境内的 `pywin32==312` 可选依赖；只能在实施时显式安装到
  Git 忽略的项目虚拟环境，不得自动安装、全局安装、运行 `pywin32_postinstall`，也不得在缺失时
  降级为 `ctypes`、普通 `Popen` 或 PID/进程名轮询。
- 不记录或提交 `.env` 值、令牌、Cookie、Authorization 头、私钥、个人路径或原始敏感业务数据。采集器必须默认脱敏。

## 分层审查与里程碑门禁

- 变更开始前必须声明影响层级：`L0 表现层`、`L1 组件内部`、`L2 公共契约`、`L3 系统级`。实际 diff 越界时立即升级审查与验收范围。
- 局部需求不得顺手修改全局序列化、共享配置、公共 Schema、通用中间件、状态机、安全或数据所有权。确需修改时，列出全部消费者、兼容策略和回归矩阵。
- 审查先确定所有者、调用者、数据流、失败边界和爆炸半径，再讨论实现细节；避免用全局改动解决局部问题。
- 里程碑可以提前规划，但前一里程碑没有完成代码事实、自动化证据、真实运行证据并冻结为可寻址基线前，不得开始下一里程碑的实现。
- 资源不足导致前一里程碑最终验收 `PENDING` 时，下一里程碑继续保持 `PLANNED`；不得把未闭环问题向后传递。
- 代码、配置、依赖、数据或拓扑越过基线容差后，旧结论标记过期并重新验收；不得把历史 `PASS` 自动继承给新版本。

## 验收门槛

- 单元测试、静态检查和 Mock 只算自动化证据，不能替代真实浏览器与真实运行证据。
- 浏览器能力必须检查 Console、Network、关键交互、失败重试、桌面/移动视口和未解释的 4xx/5xx。
- 涉及多实例、幂等、消息、缓存或最终一致性时，必须核对权威事实、重复副作用、故障恢复和退出条件。
- 每个证据文件都应进入清单并计算哈希；报告必须能追溯到代码版本、环境快照、实验计划和随机种子。
- 无法完成最终验收时，明确标记 `PENDING`，不要用“实现完成”冒充“产品完成”。

## Git 与文档

- 保持提交单一意图，提交前检查 `git diff --check`、敏感信息和生成物。
- `artifacts/`、本地数据库、浏览器 trace/HAR、截图和运行日志默认不提交；只有经过脱敏的最小夹具可进入仓库。
- 修改模型或结论语义时同步更新全部相关文档，并写明迁移或兼容边界。
