# 业务仓库维护终验

用户要求在本轮维护、业务验证和产品体验完成后使用验迹。终验以实际进入验收的提交和构件为单位。每个仓库记录受保护主线及候选的完整 SHA、构件摘要、CI 原始检查来源、业务验证证据与适用环境。

## 验迹运行环境

- 已在本目录的独立 Python 3.10 虚拟环境安装验迹 Core `0.13.0`。输入为公开 Release wheel，SHA-256 `95cb00c08fa4a29c21c798c7ca5a8200bb83f71cd11b31b1dea01c19ec5a8a04` 与 GitHub Release 资产摘要一致。
- 已读回版本和 `acceptance-seal` / `acceptance-evaluate` 命令。宿主全局已有的 `veritrail.exe` 缺少可导入的模块，保留其全局安装状态。
- [公开 Core 0.13.0 发行](https://github.com/NoctilumeDev/VeriTrail/releases/tag/v0.13.0)

## 终验输入

- 固定主线或明确标明候选身份，绑定实际 CI 检出的对象、JDK/Node、框架、数据库及中间件配置。依赖外部报告的事实保留原始来源和采集范围。
- 对附件做独立哈希核对，使用验迹的公开验收计划和结构化证据接口，保留计划、证据、验收包及实际裁决。当前本文件仅记录准备状态。
- 候选和合并后的证据分别绑定各自坐标。缺少观测或未完成的门禁仍如实进入结论，历史失败及未验场景保留。
- 素简记另保留支付异常测试四本账及最终候选的顾客端、管理端体验记录。宿主 MySQL 版本留待维护结束后单独读回。

## 当前纳入后续验迹验收的证据

| 对象 | 固定坐标 | 本次所测范围 |
| --- | --- | --- |
| 期序 | `f39398e6e8263586883c66f95f1e90cae5a3f078` | 4 组固定图、16,384 次分配和 256 次反序重放。首份计划因浮点比较无法裁决，保留 `INCONCLUSIVE`。等价整数尺度另行封存后重新执行，同一原始 JSON 哈希，验迹 `PASS`。报告在 `../qixu-fairness-20261118-scaled/acceptance-bundle/acceptance-report.md`。 |
| 暗室藏书 | `335c005b56936f7453d55d5ba68641a0fbaa01c5` | `../darkroom-notification-lease-20261118/run-20261118-191547/result.json`，复制同一提交的 Mapper 和 InnoDB 表定义，在 `mysql:8.4` 镜像实际 MySQL 8.4.11 上验证到期接管与旧 token 回写。未投递 SMTP。 |
| 归鸿 | `eda190973c8b2bcc6c16c23d74efee7633e1d30e` | `../guihong-classification-distributed-review-20261118`，Go 1.27.2 exact-source 原生测试及五组 150 条额外合成邮件。Go 特征提取、Python 分类和 Go 决策真实执行，持久化测试替身。未跑真实邮箱送达。 |
| 素简记 Boot 4 候选 | `087e8dc86d1dbc2653d58503d2fe530f430caca5` | `../plainjournal-boot412-20261118/qualification-summary.md`，真 Nacos/Gateway 路由、真支付消息到库存恢复、MySQL 库存消费租约、P0-01/P0-02 支付小批。退款、发货竞争、组合压力与双端产品验收仍待取证。 |

青野通知恢复 #31 仍是草稿，候选证据只约束候选。已被依赖审计拦截的候选保留阻断状态。终验须逐项读回实际 CI、摘要、原始业务账与浏览器记录，缺证不签通过。

## 验迹局部包

- `plainjournal-payment-p0-readback/acceptance-bundle/acceptance-report.md` 已用发布安装版 `0.13.0` 读回 P0-01、P0-02 独立小批，校验原始 HTTP、账本、构件及清理索引。裁决 `PASS`，封存摘要 `309d4586052d4559f6c05049674199c1da55a948c317c12b1e2fa80a64022884`。最初计划草稿的规则标识含大写被结构校验拒绝，保留草稿，归一化标识后另行封存，验收阈值保持原值。
- P0-03 两种顺序的运行事实另见 `../plainjournal-boot412-20261118/p0-cancel-03`。先前两次触发资源门槛的结果保留。P0-01/P0-02 的验迹结论限于该次支付证据。

- `plainjournal-refund-p0-readback/acceptance-bundle/acceptance-report.md` 裁决 P0-04 已留原始退款运行记录为 `PASS`，封存摘要 `ad29a883ceb2ca49e7e6a814bb84b3b026104295455b2b351cd4388dbed6623e`。真 MySQL 持久化、真 RocketMQ 回执、模拟渠道一收一退、Trade 关单、库存释放及原键、新键回读均绑定候选。常规签收退货、实物运输和整体压力资格尚无此项覆盖。

- 固定候选补证 `../plainjournal-boot412-20261118/p0-two-networks-01` 与 `p1-last-stock-02` 分别覆盖两条隔离网络的同账号支付去重，以及 Inventory 对末件商品的并发事务。P0-11/P0-12 暂未通过，留有两次集群模式资源中止、本地模式路由失败及后续一次资源中止的现场。四账组合、常规履约和双端真实浏览器仍在终验范围。
- 上游公告、npm 发行和两份 JDK PR 的审计门禁本轮重新读回，见 `maintenance-gate-readback-20261118-evening.json`。

- `plainjournal-late-callback-p0-readback/acceptance-bundle/acceptance-report.md` 对 P0-11 前缀裁决 `PASS`，封签 `b02c9acb8f0ccaa3c37f5c38fcf066dab7c8c6bbf5b764ee6ca93fe4c0441b6e`。同次后续出库阶段失败独立留存。
- `plainjournal-shipment-p0-readback/acceptance-bundle/acceptance-report.md` 对 P0-12 的异常退款无出库和正常订单出库、签收前拒绝售后四账裁决 `PASS`，封签 `204f1ab3cb2f575de4041b782d89a7cca0805a14d4d3eaf9fb81992107c8a512`。该结论覆盖两条真实应用分支及客户端请求重叠。常规签收退货、整份压力清单及双端浏览器仍分别验证。

- `plainjournal-ordinary-return-four-ledgers/acceptance-bundle/acceptance-report.md` 裁决正常出库、签收、售后、质检、入库、实退的四账为 `PASS`，封签 `91837d058b4f7eb7f447b9d808e00475d302c60ded159bdac24cbe795aa3f4dc`。原始观察取自 `../plainjournal-boot412-20261118/ordinary-return-01`。剩余压力项及顾客、管理双端真实浏览器尚需走原清单门禁。

- `plainjournal-coupon-lifecycle-readback/acceptance-bundle/acceptance-report.md` 裁决 P1-02 为 PASS，封签 `9fabb887c1ea5c9b9c2961f6f359fd859b35c9b660816fef4c9e368e0bbe1e71`。真实失败和修复版本分别绑定 087e8dc 与 af5400d。主线基线复现及本地修复提交分别绑定 89cdab1 与 7fbc6a4，未改变主线。

## 五仓验迹汇总及 11 月 19 日公告复核

用发布安装版 VeriTrail Core 0.13.0 封存计划并评估五仓当前留证。总裁决为 **FAIL**，37 条断言通过，2 条未通过，3 条缺少证据。计划摘要为 `80024d46160c8f957c4cd6123a44f7c8b4e87916d0b47763e6b33f71fa64e43d`。[机器验收报告](five-repo-acceptance-20261118/acceptance-bundle/acceptance-report.md)

- 失败对应暗室藏书 #52 固定 HEAD `007fda2` 的 `Frontend checks` 和 `npm audit`，以及素简记 #104 固定 HEAD `7978027` 的 `pnpm audit`。有效规则由 GitHub main rules 接口读回。青野 #31 的 3 项必需检查通过，仍是草稿。
- 素简记组合场景的四本账，以及顾客端、管理端各自的独立浏览器验收缺证。素简记六个局部包和期序分配的局部包完整性读回均通过，按各自提交保留。
- 11 月 19 日约 01:11（北京时间），GitHub API 读回 `GHSA-fc5q-39xc-vjpf` 为已撤回（18 日 15:38:56 UTC）。npm 官方 Bulk Advisory 接口仍返回同一公告，单包复核亦返回 high。接口响应、源提交及锁文件摘要保存在[依赖查询记录](advisory-readback-20261119/registry-readback.json)与[单包复核](advisory-readback-20261119/npm-picomatch-confirmation.json)。GitHub 的撤回时间与 npm 的可见状态分别记录。这一查询未执行仓库的完整审计或 CI。
- 暗室藏书及素简记两份 JDK PR 的锁文件与各自主线一致。暗室的 registry 命中还包括 `follow-redirects`、`glob` 和 `minimatch`。素简记还有 `minimatch`。各自已有未提交的前端候选锁文件均仅剩已撤回的 `picomatch` 命中，但两份工作区都混有 Node 变更，未直接用作依赖单变量候选。验迹 #498 与当前主线的 Workbench 锁文件相同，查询均仅命中同一条 `picomatch`，原 PR 保持历史关闭且未合并。
- 待决策顺序为暗室藏书前端依赖、素简记前端依赖、独立的 Node 维护。每次固定主线、运行时、原审计门槛和首个失败，在独立候选完成完整审计及必需 CI 后再同步 JDK 候选。框架升级沿用各自实验与复验。验迹自身 #498 的后继判断另立坐标。

- 11 月 19 日新增 P0-05 独立多会话证据和[验迹报告](plainjournal-multisession-p0-readback/acceptance-bundle/acceptance-report.md)。实际 MySQL、RocketMQ、Payment、Trade、Inventory 和合成会话共同验证同一订单，四账所涉资金与库存状态一致。旧汇总中的缺证结论绑定当时的验收时点，待当前候选整体证据齐备时另封总验收。

## 暗室藏书前端依赖收口

- 固定主线 `335c005b56936f7453d55d5ba68641a0fbaa01c5`，Node 22.23.4、npm 10.9.9，与原远端 CI 版本一致。约 01:44（北京时间），相同 `picomatch` 版本查询 npm 官方 Bulk Advisory 已返回空对象。前一观测及原 CI 均保留。
- 本地完整 npm 审计在主线为 1 high、6 moderate。仅改 `follow-redirects` 的提交 `5cd4bc78c843be460922052d1fbff5c9046ca4ce` 降为 6 moderate。再用 ESLint 10.x 与两个限定父依赖的 overrides 清除 `glob`、`minimatch` 告警，最终固定 HEAD `23e5f806bd0ad3c9b96feb6594c973b0f69b9b88` 为 0。三次均完成安装、ESLint、83 项测试、原覆盖率门槛及生产构建，三个覆盖率读回一致。提交只包含前端依赖声明和锁文件。
- [PR #53](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/53) 在八项来源绑定的必需检查全部成功后按固定 HEAD 合并。保护主线 `11a2fd4e41f0f55884a58afd7629e05fcdfa779e` 的树与候选一致。新主线的 [CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44363831786)、[Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44363831726)、[Pages](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44363831945) 已分别成功。GitHub Ruleset 读回仍带八项必需检查。
- 此批验收针对暗室前端依赖。JDK 草稿 #52、Boot 4 候选与五仓总验收仍各有自己的提交和门禁。

## 素简记前端依赖收口

- 固定主线 `89cdab1e1553ba155b6a093080d61a2048628977`，Node 24.14.0、pnpm 11.9.0。主线完整审计复现 1 moderate。上游测试工具的可直接升级候选仍解析到受影响的 `minimatch`。独立候选只把 `editorconfig@1.0.7` 的依赖从 9.0.9 限定到 11.0.5，工作区声明、锁文件两处。
- 固定 HEAD `84efa210d48ffe421545f69808cc44c44ed01486` 的冻结安装、原 Moderate 门槛和完整 `pnpm check` 通过，审计为 0。Vitest 351 项、自动化 Playwright 64 项通过。后者对应仓库的前端门禁。
- [PR #105](https://github.com/NoctilumeDev/PlainJournal/pull/105) 在六项来源绑定的必需检查通过后固定 HEAD 合并。保护主线 `a7de3017f60e14d9808d4a8309f8c82a78dff775` 的树与候选相同，主线的 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44366688951)、[Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44366690123)、[Online Preview](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44366688891) 均成功。原 #104 的失败仍绑定旧坐标。

## 暗室藏书 Node 补丁候选已启动

- 两个前端依赖批次合并并读回主线后，从暗室 `main@11a2fd4e41f0f55884a58afd7629e05fcdfa779e` 开出独立 Node 候选。Node 官方 22.23.5 安全版压缩包摘要 `4a191082e9706866830379d577d2cc8a50c776fcd9436a8d061b063ed0d9a0e3` 校验通过，npm 仍为 10.9.9。固定 HEAD `f6fe0ac720c497bbb7e143035f7f6d7b6da4c2c5` 只改四份工作流和前端 Docker 构建镜像版本。锁文件同主线。
- 本地冻结安装、Lint、83 项测试、覆盖率、生产构建和 npm 审计通过，告警为 0。Docker 直接查 manifest 超时，随后由官方 Docker Hub API 确认匹配标签及 linux/amd64 摘要。容器构建由远端部署检查验证。
- [PR #54](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/54) 仍处于 OPEN。当前 HEAD 的 [CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44368669360) 和 [Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44368669422) 已实际启动。保持串行，等必需检查完成和主线读回后再推进剩余仓库的 Node 补丁。

## 暗室藏书 Node 主线复验发现借阅导出覆盖率漂移

- [PR #54](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/54) 的八项带来源绑定的必需检查全通过后按 `f6fe0ac720c497bbb7e143035f7f6d7b6da4c2c5` 合并，保护主线为 `6b02464a1310a2f37c953e4873bbb9a93e5c7885`。PR 实际检出的合并测试提交 `a8c99dbadf428c51d3b7ffff4e09da48d03378a5`、候选及主线的树均为 `638af26024593f33adc02b8d45a81d9cb5118dc8`。主线 Security 成功。
- 主线 [CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44369308494) 和 [Pages](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44369308421) 的 Pages 对照覆盖率门禁分别失败，两份实测均为 3987/5453，而 PR 为 3996/5453。三次常规套件均执行 306 个测试，无失败、错误或跳过。通过源文件与行号比对报告，差集为 `ExportServiceImpl.java` 的 166 至 173 和 175 行。主线另一套非业务时区的后端检查实测 3996 行并通过。原始输出及 [覆盖率对照](node-serial-20261119/drl-node-coverage-comparison.json) 已保留。
- 在 `6b02464` 用 Temurin 17.0.21 单独重跑现有导出测试也通过，但借阅行的同 9 行全部没有执行。原测试仅要求 HTTP 成功与工作簿非空，空工作簿已有表头。恢复候选将这一个测试改为在回滚事务中插入、筛选并通过 Excel 读回一条借阅记录。保留原覆盖率门槛及失败证据。

- 恢复 [PR #55](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/55) 只改一个测试文件。单类十项通过，九行恢复。完整 306 项分别在 Surefire 的 Asia/Shanghai 和 UTC 实际时区通过，原公开基线检查仍为 3996/5453。固定候选 `12aebcc6c18ef924f669c80b52055f7668253b9c` 通过八项必需检查后合并。
- 保护主线 `da846f903b98572926affc6f65ba67b92d62c323` 使用同一树，[CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44372267649)、[Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44372267453) 及 [Pages](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44372267448) 均成功。两个原来失败的覆盖率门禁现均实报 3996/5453（73.28%）。主线读回与规则见 [固定坐标证据](node-serial-20261119/drl-export-recovery-exact-main.json)。

## 素简记 Node 24 补丁收口

- 官方 Windows Node 24.22.3 包 SHA-256 为 `e612af99f626ab415ea225af6bce5c971feb448cb5cae250bb1c3fa50c5f7d9f`，已有 pnpm 11.9.0 保持不变。官方 Docker 标签 `node:24.22.3-alpine` 读回摘要 `sha256:116b800c3754b440ee0aa3ed2f20f5bf3d99a554bfd9adeea09ea8017f6e85f5`。只改变运行时声明、对应检查和版本说明，锁文件 SHA-256 `52aeb3a3871ea398157634e9434a72088980b954710c562c234c9dafa49e1e7a`。
- [PR #106](https://github.com/NoctilumeDev/PlainJournal/pull/106) 的固定候选 `383b77feec75c3f000806b8c6c7a70dc653b5a0d` 在本地通过仓库 84 项、Vitest 351 项、Playwright 64 项与 Moderate 审计，告警为 0。远端六项来源绑定的必需检查全通过后合并。
- 保护主线 `632c294bb7133b7cd9fa9ec7154dcb76f9a3de32` 与候选树相同，[CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44374881914)、[Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44374882183)、[Online Preview](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44374881888) 均成功，见 [主线读回](node-serial-20261119/pj-node-exact-main.json)。继续逐仓核对期序及归鸿已有的后端审计差异。

## 期序原 Node 主线的依赖公告差异

- 在干净的保护主线检出 `f39398e6e8263586883c66f95f1e90cae5a3f078`，以既有 Node 24.14.0、npm 11.9.0 与 JDK 17.0.21 运行依赖门禁。扫描器使用仓库指定的 OSV 2.7.0 与相同二进制 SHA-256。第一次下载遇到本地证书链问题，保留失败并通过官方 GitHub HTTPS 发行渠道下载同一文件。随后实际扫描退出 1，首个拒绝来自 Maven 公告集合变化。
- 输入及三套依赖包清单与现有账册一致。Maven 88 包的记录由 10 增至 11，新增 Tomcat 11.0.24 的 GHSA-f525-44xv-f2qj。npm 工作区 704 包的记录由 44 增至 47，另有四项详情变化。随机验签 npm 13 包无公告。保留[原始扫描观察](node-serial-20261119/qixu-original-main-observation.json)、[运行记录](node-serial-20261119/qixu-original-main-run.json)和[按现有账册比对的差异](node-serial-20261119/qixu-baseline-observation-diff.json)。
- 将公告核对及可能的依赖维护单列批次。期序 Node 候选的前置条件为原 Node 下新基线的完整门禁，历史账册、首次运行失败和现有审计合同继续保留。

## 期序依赖账册独立候选

- 期序同一主线的成功运行 40399301710、首次失败 41438425450、最新失败 43862418678 的后端附件已按 GitHub 公布的 ZIP 摘要读回。两个失败的 Maven/npm 观察与同 Node 的本地扫描完整一致。新增和详情变化逐项放入原账册。Apache 与 GitHub 对 Tomcat 公告评级不同，分别保留，未经部署条件核实仍待核查。
- [PR #39](https://github.com/NoctilumeDev/Qixu/pull/39) 的固定候选 `5ed141dc8cb5635a54b43806e9903bcf559330e0` 仅修改账册和来源说明。以 Node 24.14.0、npm 11.9.0、Temurin 17.0.21 执行卫生、文档及原完整依赖检查。依赖门禁读回 58 项 UNRESOLVED，risk_accepted=false。独立两角色复核与六项负控见[复核记录](node-serial-20261119/qixu-reconciliation-independent-review.json)。
- [候选 CI](https://github.com/NoctilumeDev/Qixu/actions/runs/44380025344) 需独立检查三项结果。期序 main 使用管理员强制、线性历史、GitHub Actions 来源绑定的三项必需检查。Node 候选定在新主线复验后，保持 npm 11.9.0 以控制变量。

## 期序依赖账册主线复验与 Node 候选

- [PR #39](https://github.com/NoctilumeDev/Qixu/pull/39) 固定 HEAD 的三项 GitHub Actions 必需检查全部通过后，使用受保护的 squash 合并，满足线性历史要求。主线为 `2f34f91659feb3eb0909d8ce04c69a26490949d8`，候选树一致。[主线 CI](https://github.com/NoctilumeDev/Qixu/actions/runs/44381019188) 三项均成功，依赖门禁实际报告 58 项 UNRESOLVED。保护读回、三项作业和账册口径见 [主线记录](node-serial-20261119/qixu-reconciliation-exact-main.json)。
- Git HTTPS 拉取两次连接超时。通过 GitHub API 读回已验证的签名提交，在独立克隆按 Git 对象字节重建并核对完整对象 ID、父提交与候选树，保留[对象读回](node-serial-20261119/qixu-reconciliation-main-git-object.json)。
- 在该主线上开独立 Node 候选 `d119143feb631546f8256fb6c5570bf114e73866`。Node 24.22.3，npm 保持 11.9.0；两处 CI 显式执行并核对两个版本。根锁文件仅引擎元数据变化，因此同步完整哈希；两个锁的依赖包、公告记录和风险状态未改。候选处于验证阶段。

## 期序 Node 候选本地复验与远端提交

- 首个本地候选 `d119143` 通过所测检查。独立产品复核发现本地引擎范围允许采用补丁前版本。后继 `4244d02c246c507272d6182e3430c4e60e58e5cb` 将手册与清单精确到 Node 24.22.3，安装前核对 Node/npm。以独立工具目录的已验官方 Node 与 npm 11.9.0 重跑两份冻结安装、61 项客户端、4 项离线验签、类型检查、H5/微信/管理端构建、卫生、文档、历史证据和全量依赖。原 58 条 UNRESOLVED 保留，后继通过独立测试与产品复核。见 [本地验收](node-serial-20261119/qixu-node-revised-qualification.json)。
- Git HTTPS 推送两次连接失败。通过 GitHub 提交接口在期序独立分支按固定父提交写入同一文件树，读回远端 `22c8424fb59ae2ca67a87aa6f1bbf7f04bf6cbe7`、树 `adfb64e6ebeb05f4184b79ea0ec4696937289953` 与本地已测候选一致。原两份本地候选保留，实际远端检查绑定 [PR #40](https://github.com/NoctilumeDev/Qixu/pull/40) 的固定 HEAD。见 [提交读回](node-serial-20261119/qixu-node-api-commit-readback.json)。

## 归鸿旧主线的公告附件比对

- 只读核对归鸿保护主线 `eda190973c8b2bcc6c16c23d74efee7633e1d30e` 的 11 月 2 日成功与 11 月 9 日、16 日两次定时失败。三份后端 ZIP 与 GitHub 公布的哈希匹配，实际 checkout 及清单不变。11 月 9 日 Windows/Linux 的 `golang.org/x/crypto@v0.58.0/GO-2026-5932` 详情变化，11 月 16 日均新增 `stdlib@v1.27.2/GO-2026-6859`，npm 前端仍无告警。详见[原运行差异](node-serial-20261119/guihong-old-main-advisory-delta.json)。新扫描与候选待期序 Node 主线复验后启动。

## 期序 Node 主线复验完成

- [期序 PR #40](https://github.com/NoctilumeDev/Qixu/pull/40) 的远端固定 HEAD `22c8424fb59ae2ca67a87aa6f1bbf7f04bf6cbe7` 在 [PR CI](https://github.com/NoctilumeDev/Qixu/actions/runs/44384494926) 通过三项带来源的必需检查后，按固定 HEAD squash 合并。文件树与本地已测 `4244d02`、主线 `0a035dccdd8eecf71b7fbfcde81c9ab2115bce54` 完全一致。
- 新主线 [CI 44385583300](https://github.com/NoctilumeDev/Qixu/actions/runs/44385583300) 三项均通过。两个运行入口均完成 Node 24.22.3 与 npm 11.9.0 的精确检查，真 MySQL、静态与依赖门禁通过。保留 58 条 UNRESOLVED，风险接受为 false。[保护与实际检查读回](node-serial-20261119/qixu-node-exact-main.json)

## 归鸿原工具链门禁复跑

- 在独立克隆固定 `eda190973c8b2bcc6c16c23d74efee7633e1d30e`，Node 24.14.0、npm 11.9.0、Go 1.27.2。首个尝试在 `run-8y26e2fx` 记录 Go 官方代理连接超时。将已缓存的模块归档复制到独立缓存后，`run-u_d7ls3x` 完成项目模块校验，但编译固定扫描器时查询 Go 校验服务仍超时。两次均退出 1，未生成新扫描观察。
- 在不改变源文件或配置的情况下以原 CI 手动触发 [44387864286](https://github.com/NoctilumeDev/GuiHongMail/actions/runs/44387864286)，已核对目标 SHA。以新结果复核近期告警变化。
- 11 月 16 日原始附件中，`GO-2026-5932` 仍是模块级发现；`GO-2026-6859` 含 Windows 与 Linux 的符号级记录。Go 官方报告的该项修复为 1.27.4。保留工具链事项，与 Node 的补丁候选分别确认。历史发现不能单独裁定部署安全。

## 归鸿公告账册主线复验与 Node 候选

- 手动 [44387864286](https://github.com/NoctilumeDev/GuiHongMail/actions/runs/44387864286) 在同一主线复现依赖门禁拒绝，最新观察与 11 月 16 日完全一致。Windows/Linux 各保留一项详情更新和一项标准库新增，Web npm 0 条。见[新运行差异](node-serial-20261119/guihong-fresh-main-advisory-delta.json)。
- [PR #26](https://github.com/NoctilumeDev/GuiHongMail/pull/26) 的固定 HEAD `fb490263df98279dfc950d49ab267bfe27a21f39` 仅修改两份治理文件。本地静态及普通/优化模式各 21 项测试通过，对照原记录证明门禁拒绝原样；两角色独立复核通过。三项必需检查通过后按固定 HEAD 合并。主线 `c6088878d54157df06397288ea8b17a465a0dea4` 与候选树一致，[主线 CI](https://github.com/NoctilumeDev/GuiHongMail/actions/runs/44389344928) 三项成功，实报 8 条平台记录均 UNRESOLVED，risk_accepted=false。见[主线读回](node-serial-20261119/guihong-reconciliation-exact-main.json)。
- 在已验证的新主线开 Node 独立候选 `c8e486ac1ea06c42fc43e76e557406df60d5e925`，仅更新两个 CI 入口及当前 Go 构建操作说明。Go 构建读取当前进程 PATH 中的 Node 和 npm，在冻结安装前校验精确版本，并写入既有构建凭证。Go、npm 清单和锁文件、旧 Java 构建、既有业务与候选证据保持各自坐标。Node 候选验证独立进行。

## 归鸿 Node 构建入口独立修订

- 首个本地候选 `c8e486a` 的前端安装测试构建通过，Go 分类集成选到 WindowsApps 的 python3 后失败。该次负例及不符合工具链的记录保留。使用既有 GUIHONG_TEST_PYTHON 输入固定实际 Python 3.10.6，定义明确后复验。两角色发现分别读取 PATH Node 和 npm 可能漏掉 Windows npm.cmd 使用同目录旧 Node 的情形。
- 修订候选 `a45ffcec3776ef7ade506ee414038f5ccdd4ed25` 在同一 npm 进程读回实际 Node 及 npm，同时核对 PATH。在隔离环境用旧 Node、Node 新但 npm 11.19.1、PATH Node 新但 npm 实际运行旧 Node 三组都在安装前拒绝。正确 Node 24.22.3/npm 11.9.0 完成正常 Go 构建入口，前端、分类器、Go 测试、vet 与三服务构件已留[源码绑定回执](node-serial-20261119/guihong-node-revised-positive-receipt.json)，独立复核进一步校验产物与日志哈希。
- 本地以旧 Node 扫 `c608887` 与以新 Node 扫 `a45ffce` 得到完全相同观察，均拒绝 GO-2026-6859 的详情摘要。相对原 Linux CI 两个目标各一条扫描器调用链变化，清单、公告内容和数量保持。已保留[本地对照](node-serial-20261119/guihong-node-local-scanner-parity.json)和两个实际拒绝。原门禁及账册未改。本地构建与 Linux CI 资格分别验证。
- [归鸿 PR #27](https://github.com/NoctilumeDev/GuiHongMail/pull/27) 已按固定 HEAD 发出，三项必需检查运行在 [44392232762](https://github.com/NoctilumeDev/GuiHongMail/actions/runs/44392232762)。

## 五仓 Node 补丁主线复验收口

- [归鸿 PR #27](https://github.com/NoctilumeDev/GuiHongMail/pull/27) 三项带来源的必需检查完成后按固定 HEAD 合并，主线 `9c1fa38e0fa1cb275e685ee24b6c1607a2d35ef6` 和候选树一致。[主线 CI](https://github.com/NoctilumeDev/GuiHongMail/actions/runs/44392557816) 三项成功，前后端版本检查分别执行，原依赖门禁实报 8 条 UNRESOLVED，risk_accepted=false。[主线证据](node-serial-20261119/guihong-node-exact-main.json)
- 五仓 Node 坐标为暗室藏书 `da846f9`（22.23.5），素简记 `632c294`、青野 `830bf189`、期序 `0a035dc`、归鸿 `9c1fa38`（均为 24.22.3）。青野 [#30](https://github.com/NoctilumeDev/Qingye/pull/30) 及[主线运行](https://github.com/NoctilumeDev/Qingye/actions/runs/44216505413) 已读回。各仓独立留存实际主线与初始失败。
- 归鸿 Go 工具链公告与本地 Windows 扫描详情差异作为独立待办继续留档。Node 批次后进入暗室藏书 JDK 25 草稿的主线同步和新复验，固定 Boot 3.5.16 和 Java 17 字节码。素简记的 JDK、Boot、压力组合和双端浏览器仍按原顺序，最终由验迹聚合裁决。

## 暗室藏书 JDK 25 对齐新主线后的本地复验

- 暗室藏书旧固定草稿 `007fda2` 与 Node 后主线 `da846f903b98572926affc6f65ba67b92d62c323` 同步为 `227b6a2b9eb30ccccb5c5e8d4d04dd5a65246c1b`。旧候选保留为其祖先，相对新主线仍是原来九份 JDK、容器与说明文件，前端锁与原借阅测试修复随新主线继承。
- Temurin 25.0.5+8、Maven 3.9.11、Boot 3.5.16 下运行 `mvn -B -ntp -Duser.timezone=Asia/Tokyo clean verify`，306 项通过，公开覆盖率 3996/5453（73.28%）通过。286 个项目类的 major 都为 61。[Maven 结果](darkroom-jdk25-reentry-227b6a2/maven-result.json)
- 该源码 Dockerfile 重建 `sha256:271d3a20fdab5395e33d66f1deaccff05cd690383529b37a31881262c637bb1c`，实际 Temurin 25.0.5+8 和 UID 100。隔离 MySQL 8.4.11 用当前 SQL 初始化读到 24 张表，回环就绪接口返回 UP。容器 JAR 摘要 `5ea7ababb31dffbf2e119c152461e0c36b51c8f7bc4dcea4dd9277206523d9e3`，已清理所有本次容器及测试网络。Redis/RabbitMQ 在该启动检查关闭。见[运行结果](darkroom-jdk25-reentry-227b6a2/darkroom-jdk25-reentry-a65e0a3b/runtime.json)。
- [草稿 PR #52](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/52) 已按固定新候选更新。远端必需检查与正式主线验收依次进行。

## 暗室藏书 JDK 25 主线复验完成

- [PR #52](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/52) 新固定候选 `227b6a2` 在 [CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44394406657) 和 [Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44394406291) 完成八项有来源的必需检查。相同 HEAD 两份并发取消运行 44394405109/44394405287 的状态保留。随后按固定 HEAD 经原保护合并。
- 保护主线 `d6fe0f046a5ce23378b992f91693835ff661f1a6` 与候选树一致。[CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44395016866)、[Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44395016816)、[Pages](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44395016974) 均通过。主线 CI 的两个覆盖入口与 Pages 实际读回 3996/5453（73.28%）。原 Boot 3.5.16 与 Java 17 目标仍在。[主线规则与运行记录](darkroom-jdk25-reentry-227b6a2/jdk25-exact-main.json)
- 下一批暗室 Boot 4.1.2 从上述 JDK 主线独立续验。原候选 `1334c046254b28362ee63eb374e3f133771c4494` 有本地观察，须重新核对来源、旧发布坐标、实际覆盖变化、启动及合同证据。保持原包与范围裁决，更新总验收依赖实际完成阶段。

## 暗室藏书 Boot 4.1.2 续验入口

- 新基线为已复验的暗室 JDK 主线 `d6fe0f046a5ce23378b992f91693835ff661f1a6`。旧 Boot 4.1.2 试验在独立工作树，固定 `1334c046254b28362ee63eb374e3f133771c4494`，目前未提交 PR。
- 源码读回发现旧试验把 Boot 4 测到的覆盖分母 5454 写进仍标注 `v1.2.7/released` 的基线文件，同一记录绑定两个不同来源。续验先核清历史发布和当前候选各自坐标，再在固定候选上实际重测覆盖与正常业务。已验证的 JDK、Node 和依赖只在影响边界复验，原发布资格与失败记录保留。
- 待复验入口包括 Boot 4 后的 JSON 合同、MySQL 事务、Redis、Spring AMQP 正常发布、消费和失败重发布。逐项绑定源码与构件，后续仍按总计划推进素简记和最终验迹。

## 暗室藏书 Boot 4 固定候选验证

- 以 `d6fe0f046a5ce23378b992f91693835ff661f1a6` 为基线，Boot 4.1.2 保留 JDK 25.0.5+8 与 Java 17 字节码。现行覆盖率独立使用 `.github/backend-coverage-baseline.json`。v1.2.7 发布记录和原 70% JaCoCo 门槛保留。实际分子仍为 3996，新增一行后分母为 5454。见[覆盖差异](darkroom-boot412-main-qualification/coverage-comparison.json)。
- [PR #56](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/56) 首个 HEAD `e3914aee789583108c7d588a6a6f0f83a77fb2cd` 在本地通过 Maven 306 项及真实 RabbitMQ 7 项。原 [CI 44397771851](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44397771851) 的两个 Maven 作业在 H2 测试夹具失败。保留原日志及下载附件。独立 JDBC 检查复现了关闭初始化连接后，预约生成列的表达式调用已关闭会话。后继 `a6ffec08901d85873407b2e08c5a5bd6682f1a45` 仅修测试生成列表达式并记录依据，隔离验证 H2 2.4.240 与 2.3.232 的状态及唯一约束。生产 MySQL 初始化脚本逐文件相同。
- 后继 [CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44399184391) 和 [Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44399184597) 全部通过。核对 CI 原附件与 GitHub 摘要，发现常规 306 项、真实 Broker 7 项全部成功，两个覆盖入口为 3996/5454（73.26%）。已有旧客户端对照单独留存。
- 用同一 MySQL 8.4.11、Redis 7.4.11、Temurin 25.0.5+8 与 Node 22.23.5，先后运行 Boot 3.5.16 和 Boot 4.1.2 镜像，各通过现有接口与事务 20 场景、393 次请求。两次均读回 Redis 121 项，并清理测试容器和网络。Boot 4 镜像内 JAR SHA-256 `924a2fd1f81fd144c74fdc550c882a774036237752a578b9eefbfcc64a2b6c2d`。[业务对照](darkroom-boot412-main-qualification/business-runtime-comparison.json) 和资源门槛中止记录均保留。
- PR 正文补齐后进入新一轮同 HEAD 检查。保护规则 `21116030` 启用，main 的八个必需检查均绑定 GitHub Actions，严格模式有效，绕过列表为空。合并及正式主线另有读回。

## 素简记 JDK 25 草稿对齐

- 暗室实测曾等待宿主内存。其间，素简记 [草稿 #104](https://github.com/NoctilumeDev/PlainJournal/pull/104) 与已复验 Node 主线 `632c294bb7133b7cd9fa9ec7154dcb76f9a3de32` 同步为 `c8b66664fe0069753dc86b29bd1ce7438b71c921`。相对原 `79780273f8d3ae9df1c17657f0adecb50588d8fe`，完整 backend Git 树仍为 `207d7f731d5dbfdeb24aae13f730edb69976fcd1`。前端锁文件取新主线，JDK 批次未另改依赖。
- 本次 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44398284650) 与 [Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44398284761) 通过。原审计失败及一份相同 HEAD 并发取消的运行保留。读回官方报告为 Temurin 25.0.5、456 项通过、0 跳过。运行构件在 Boot 3.5.16 与 Java 17 目标下另行绑定并复验，之后按原规则走独立 PR。历史 V1 验收保留此前的源码与环境。


## 暗室藏书 Boot 4 主线验收

- [PR #56](https://github.com/NoctilumeDev/DarkRoomLibrary/pull/56) 的正文更新触发同一 HEAD 重跑。Pages 一度在测试开始前无法解析 Maven Clean Plugin 3.5.0，保留失败日志与摘要。随后只重跑失败作业，[同一提交第二次尝试](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44400806353/attempts/2)成功，配套 [Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44400806393) 全绿。
- 按固定 HEAD `a6ffec08901d85873407b2e08c5a5bd6682f1a45` 通过保护合并。正式主线 `9cb89b9845540821426a3b39265a6bddd2072fef` 的树与候选一致，候选是合并提交的父亲。[主线 CI](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44402269914)、[Security](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44402269902)、[Pages](https://github.com/NoctilumeDev/DarkRoomLibrary/actions/runs/44402270199) 均成功。三处覆盖实际读回为 3996/5454（73.26%）。[保护与主线读回](darkroom-boot412-main-qualification/boot412-exact-main.json)。
- 原历史发布验证文件和生产 SQL 与 JDK 25 基线相同。本批环境变更为 Boot 4.1.2，现有业务与容器回归的范围见固定候选比较。未与 MySQL 升级合并。

## 素简记 JDK 25 可重入构件

- `c8b66664fe0069753dc86b29bd1ce7438b71c921` 用 Temurin 25.0.5+8、Maven Wrapper 3.9.16，重新构建 Gateway 和 Trade，并核对两份镜像的源码标签。Gateway `sha256:29d3aafb1e5d0e45153356cf1cb783820faa0f6d054663596878a4b9af325db6`、Trade `sha256:e1243710909f49857dcc103132879d8333b99f9ef2a4e4fb40ba41ff715bc326`。JAR 摘要和构建日志见 `plainjournal-jdk25-main-c8b6666`。编译用与旧实验一致的 Boot 3.5.16，CI 已独立跑完 456 项测试。
- 初次运行在容器创建前因宿主仅剩 2.34 GiB 判为 INCONCLUSIVE，原 3.00 GiB 和 82% 上限保持。资源恢复后执行原 MySQL/Nacos/Gateway/Trade 运行剧本，其结果独立记录。

## 公开工程案例坐标复核

- 以原[逐仓案例账册](../distributed-review-20261027/review-ledger.json)的精确坐标为起点，对五仓最新保护主线依次比较重点引用文件。当前观察见[来源差异](public-case-current-source-delta.json)。青野、期序、暗室藏书及归鸿的所列引用文件未变。素简记变更的唯一引用是故障验证手册，补入已取得的 L1 库存和 B1 支付慢依赖局部证据。V1 后续运行证据绑定独立候选，旧手册中的未执行记录继续保留。
- 上述对照核实源文件沿革。暗室 Boot 4 已按影响范围重新实测。青野通知恢复 #31 草稿、素简记 Boot 4 和剩余压力场景继续分别跟踪，不将静态来源一致解释为全路径产品通过。


素简记同提交第二次运行从 3.94 GiB 启动，实际 MySQL 和 Nacos 就绪后降至 2.23 GiB，依原门槛停止。Gateway 与 Trade 未启动，本次 `INCONCLUSIVE`。独立夹具清理检查通过。两份构件复核为 Java 17 字节码（13 与 195 个应用类）。资源重新足以承载该拓扑后复用同一构件、继续现有脚本，保留两次中止。

## 素简记 JDK 25 第三次宿主门槛读回

- 同一 `c8b66664fe0069753dc86b29bd1ce7438b71c921`、两份镜像及各中间件未改。运行初始可用 5.72 GiB，MySQL 与 Nacos 就绪时 2.11 GiB，未启动应用。原 3.00 GiB 与 82% 门槛触发，结果仍是 INCONCLUSIVE。见[第三次运行](plainjournal-jdk25-main-c8b6666/runtime-03-current/result.json)及[资源观察](plainjournal-jdk25-main-c8b6666/runtime-03-current/host-after-middleware.json)。清理通过。
- 后续可在资源恢复后重跑，或者采用此前已通过 Boot 4 同类拓扑的较小资源预算，对照两边同用。保留原宿主门槛、MySQL/Nacos 版本、业务配置及两份镜像，不并入框架升级。远端草稿头与基线均未变化。本地 MySQL 维护、商城组合四账、双端浏览器和最终验迹仍保持原范围。

## 青野通知恢复的主线验收

- [PR #31](https://github.com/NoctilumeDev/Qingye/pull/31) 的固定候选 `39ac0269f0ebb28446798b9eb05429ec7ee8c6e1` 三项保护检查成功，检查来源绑定 GitHub Actions。候选相对原行为验证提交仅变更两份分诊文档，生产通知代码与测试相同。候选和主线的 H2、MySQL 附件分别下载并按 GitHub 原摘要校验。
- 按固定 HEAD 保护合并。主线 `c02e222848d8408e072a96113eb6836ebef68c6d` 树等同候选。[主线运行](https://github.com/NoctilumeDev/Qingye/actions/runs/44405350343)三项均成功。H2 加隔离 RabbitMQ 路径是 217 项全通过，含 5 项真 Broker 生命周期与 2 项受控通知恢复信号。MySQL 路径为 212 项通过、5 项真 Broker 用例跳过。从 `../qingye-notification-recovery-20261118/pr31-exact-main.json` 和 `pr31-exact-main-reports.json` 读取。
- 确认通知发布与取消后的恢复边界。真实 Broker 报告只覆盖既有五项生命周期。此前依赖来源校验失败、两项行为回归、未知部署条件及助手多实例适用限制保留。

## 素简记 JDK 25 宿主备用路径

- 使用此前真 Nacos/Gateway 试验已验证的小资源预算，第四次本地尝试从 5.67 GiB 启动，真实 MySQL 与 Nacos 就绪后剩 2.31 GiB。原门槛停止于应用启动前，清理通过。[第四次结果](plainjournal-jdk25-main-c8b6666/runtime-04-bounded/result.json)及输入存档。
- 独立仓库分支 `qualification/plainjournal-jdk25-linux-c8b6666` 的验证提交 `1d5b2939d440086ef4eca6e8f5a919432b9a40f6` 仅有 CI 验证入口与夹具。[Linux 执行](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44406504684)用独立检出构建 PR #104 的精确产品提交 `c8b66664fe0069753dc86b29bd1ce7438b71c921`。固定 MySQL/Nacos 镜像摘要、Temurin 25.0.5 与 Spring Boot 3.5.16。Linux 检查相同的 3 GiB、82% 与端口余量，回报本次产物摘要。工作流分支不进入 PR、主线或 Release。普通保护和 CI 独立核对。


[五仓对照归档](public-case-review-current.md) 汇集原案例、证据坐标和定点复验范围。


## 素简记 JDK 25 Linux 实测与固定 HEAD 合并

- [独立 Linux 验证](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44406504684)完成。附件 `14476035408` 与官方 SHA-256 `911fd7cee9fe11ada5d464e984215e378f60a2d2dbeb4122e71b2b64f6b85834` 一致。验证脚本的 Git blob 与实跑文件摘要匹配，应用确由 `c8b66664fe0069753dc86b29bd1ce7438b71c921` 独立检出。Linux 五个资源采样全部通过，最小可用内存 12.87 GiB。
- 以 Temurin 25.0.5+8 与 Maven 3.9.16 重新构建 Gateway 和 Trade，两应用容器读回 UID 10001、JRE 25.0.5 与实建 JAR 摘要。固定 MySQL 8.4.10 实际执行 V1–V20。测试订单支付上下文为 PENDING_PAYMENT、39.80，五次 Gateway 到 Trade 的业务请求均经真实 Nacos v3.2.2 发现。清理通过。证据见[固定候选运行读回](plainjournal-jdk25-main-c8b6666/linux-runtime-verified.json)。认证 Nacos 配置与支付后库存属于接下来的 Boot 4 批次。
- [PR #104](https://github.com/NoctilumeDev/PlainJournal/pull/104)的正文更新后，保护所需 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44407259566) 与 [Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44407259443) 的六项来源绑定检查全通过。严格规则、无绕过主体、PR 前主线与固定候选完整核对，按匹配 HEAD 合并。主线 `c2693129e30423e31c419a448ce25b75cb656c59` 的树与候选等同。原 Windows 条件受资源阻断记录保留。Spring Boot 为 3.5.16、Java 17 字节码维持，正式主线另行读回。

## 素简记跨午夜场景夹具先验

- Payment、Trade 和相关 Marketing 查询使用数据库 `CURRENT_TIMESTAMP(3)` 判断业务时效，需控制数据库会话时钟。用隔离 MySQL 8.4.10 实测两次普通测试会话，UTC 时刻从 15:59:59 到 16:00:01，对应东八区从 23:59:59 到次日 00:00:01。管理连接保持实际日期，容器已清理。该观察验证夹具，未授予支付、促销或客户端时区通过。[夹具原始读回](plainjournal-clock-fixture/current-timestamp-cross-midnight.json) · [MySQL 会话时钟](https://dev.mysql.com/doc/refman/8.4/en/server-system-variables.html#sysvar_timestamp)。


## 素简记 JDK 主线验收与 Boot 4 接续

- JDK 的 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44408262707)、[Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44408263079)与[在线预览](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44408262744)在主线 `c2693129e30423e31c419a448ce25b75cb656c59` 全成功。六个来源绑定的必需检查和原保护配置已读回。官方 Surefire/JaCoCo 附件校验摘要后读回 456 项通过、0 跳过，实际 Java 25.0.5，12 模块行覆盖 13611/18645。[验收记录](plainjournal-jdk25-main-c8b6666/jdk25-exact-main.json)。
- 从该主线单独迁移 Spring Boot 4.1.2、Cloud 2025.1.4、Cloud Alibaba 2025.1.0.0。新候选为 `0c4fd7c73588bb95a6f8ecbb2debe0993e780b58`，与此前 Boot 4 试验的 backend 树相同。74 个变更全部位于后端，保留 Java 17 字节码。优惠券独立修复 `af5400dd2787adcb8fa63aed7ae355a3f68c756e` 继续保留在原支。候选 [草稿 #107](https://github.com/NoctilumeDev/PlainJournal/pull/107)启动自身的 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44409759502)与 [Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44409759248)。
- 在独立证据分支 `qualification/plainjournal-boot412-linux-0c4fd7c` 启动 [运行复验](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44410274423)。验证脚本提交 `ce3f652813d4fbed3e5dc721be8db6908e3a656b` 仅限验证分支，实际产品检出固定为 `0c4fd7c73588bb95a6f8ecbb2debe0993e780b58`。同一受控 Runner 先验证认证 Nacos 配置、服务发现、Gateway 及 MySQL，清理后再验证真实 RocketMQ 的支付成功通知到库存恢复。实际构件、快照和结果由附件独立核对。


## 素简记 Boot 4 候选完成真实运行

- 固定候选 `0c4fd7c73588bb95a6f8ecbb2debe0993e780b58` 的 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44409759502) 及 [Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44409759248)通过。原 CI 附件读回 456 项全部通过、12 个模块聚合行覆盖 13610/18645。
- [Linux 运行](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44410274423)使用同一固定候选构建四个服务。两个验证脚本的 Git blob、运行文件摘要、两份 Nacos 配置内容、镜像及 JAR 确认均通过。Nacos 3.2.2 认证导入与五次 Gateway 路由正常，MySQL 8.4.10 的 Trade Flyway V1–V20 完整。支付到库存用真实 RocketMQ 5.3.2 两次提交同一合法模拟通知，一份有效支付和消费。停库存时保持 PAYMENT_CONFIRMING，库存恢复后到 PAID，一条 OrderPaid 和一条扣减，库存 10→9、预占 1→0。两套夹具已清理，Linux 最低 12.53 GiB。GitHub 附件 SHA-256 `7c8fa10a0ffeede9c61732632cd255cecb0a81e9a09bdd4312f7fc285deaea5d`。[运行与账本读回](plainjournal-jdk25-main-c8b6666/boot412-runtime-verified.json)。
- [PR #107](https://github.com/NoctilumeDev/PlainJournal/pull/107)已补上述证据并标记为可审，固定候选与基线未动。文字更新触发同一 HEAD 的新门禁。待绑定本轮检查和保护合并后，读回主线再开始同构件的商城压力和双端验收。已知优惠券问题走独立最小修复与回归。


## 素简记 Boot 4 主线与商城回归接续

- [PR #107](https://github.com/NoctilumeDev/PlainJournal/pull/107)固定 HEAD `0c4fd7c73588bb95a6f8ecbb2debe0993e780b58` 的六项来源绑定的必需检查全部通过，按现有保护合并。主线 `3e96b8d7c8dd0df3b94a64c068c6cc1e823a43f3` 的树等同候选，[CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44412200010)、[Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44412200486)和[在线预览](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44412200194)均通过。官方附件读回 456 项成功、零跳过，Java 25.0.5，12 个模块行覆盖为 13606/18645。真服务兼容性留在候选的成品记录，[主线读回](plainjournal-jdk25-main-c8b6666/boot412-exact-main.json)通过树关联保留。
- 优惠券 [PR #109](https://github.com/NoctilumeDev/PlainJournal/pull/109)独立候选为 `d412b8a73187caa4300a4f5482f98d47e1eafac3`，从 Boot 4 主线仅迁入关单、核销后的两个空锁字段写回、V8 历史行清理和回归测试三文件。与旧修复试验的后端树一致，本地用 Temurin 25.0.5 实跑 8 项 MarketingFlowIntegrationTest 全过；[CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44413503907)和[Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44413503981)也已通过。保持草稿等待本版真实迁移与并发读回。
- [首批商城真实压力](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44413669364)绑定候选 `d412b8a73187caa4300a4f5482f98d47e1eafac3`，历史 V7 对照从主线 `3e96b8d7c8dd0df3b94a64c068c6cc1e823a43f3` 构建 Marketing。专用验证分支与工件用 MySQL 8.4.10、RocketMQ 5.3.2 和 Temurin 25.0.5，依次验证 P0-01、02、03、04、11、12 与优惠券 P1-02。来自旧独立试验的库只迁入脚本及断言，这一轮在新构件上实际运行并独立读回。首个支付步骤已通过，当前保留运行句柄。时间、价格、其他异常、组合四账和双浏览器仍有分项证据要建立。
- 跨午夜场景的首版夹具完成语法检查，使用现有业务 JAR 和两组独立 MySQL 连接时钟分别验证支付截止、支付回执和营销有效期。此阶段只记录准备；实际覆盖等候场景运行。


当前首批压力证据运行已执行并通过 P0-01/02 和 P0-03 步骤，P0-04 运行中。各场景原始输出将由同一作业上传后统一核验。优惠券 #109 保留固定 HEAD 和草稿状态。剩余场景与对应证据见[压力证据对照](plainjournal-pressure-workbench/remaining-pressure-evidence.md)。

## 首批商城账本与优惠券合并

- 首批 [运行 44413669364](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44413669364)的实际候选为 `d412b8a73187caa4300a4f5482f98d47e1eafac3`。下载附件 `14478674005` 并校验 SHA-256 `d5444ee7c4f14b551933c14b6262db5f76ac2d4e39b86eb1bce326cfd1770b9e`。实跑并读回 P0-01、02、03、04、11、12 与 P1-02，五组隔离夹具清理成功，Linux 最小可用内存 12.62 GiB。
- 原始账本验证支付响应丢失与重复发起均只收一次。取消抢先的关闭订单先进入支付异常，实际退款 39.80、一次退款回执、无履约对象。另一笔按正常流程扣一次库存、发货事件和消费各一次。P0-12 的裁决范围保留异常退款与正常出库期间的具体交错。普通签收退货在补充批次另验。
- 同一优惠券竞争仅一单获得锁。真实关单消息消费一次，释放库存一次，券恢复可用并在新订单核销。历史 MySQL V7 原始残留在 V8 清理后只改变 AVAILABLE、REDEEMED 的旧锁字段；活跃锁和核销归属保留。见[读回账本](plainjournal-jdk25-main-c8b6666/pressure-first-pass-verified.json)。
- [PR #109](https://github.com/NoctilumeDev/PlainJournal/pull/109)固定 HEAD 的六项来源绑定检查通过，按现有严格保护合并。主线 `53ecf628741e2df3ab43e5f744d1dbabf4131883` 树等同候选。新主线运行分别为 [CI](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44417064503)、[Security](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44417064477)与[在线预览](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44417064468)。
- [补充真实场景](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44417335041)从实际新主线 `53ecf628741e2df3ab43e5f744d1dbabf4131883` 构建 JAR。验证分支固定 `b0b3a9e2a24cb9e51d51dafa5b249a28e0cc814a`，单 Runner 串行跑 P0-05、06、P1-01、正常退货四账、P0-10、P1-05 的 MySQL 短暂停顿与重试、P0-07 的数据库会话跨午夜。各夹具与证据独立。不支持多币种的范围由 CNY 前端格式、服务订单金额和“不产生额外资金流水”分别检查。P0-08/09、价格和采样、完整组合及两端浏览器另验。
- 该 [补充运行](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44417335041)的七组均通过，原始附件 `14482061923` 的 SHA-256 为 `05cd270823cb2becb3bfcb5d83e095315cba1c84c33bc94a9cce201e5338635e`，逐组检查源码、实际 JAR、Java 25.0.5、夹具清理与业务账。正常退货、收款与退款均为 39.80 元，库存回到 10，仅有一次回补和一次退款入账。MySQL 暂停时客户端约 4.5 秒超时，恢复后原幂等键留下单笔有效付款。跨午夜用隔离 MySQL 会话时钟读回 `+08:00` 的 23:59:59 与次日 00:00:01。单币种场景附加 USD 字段时仍以原订单的金额生成 CNY 流程的意图，无结算流水。[补充逐项验账](plainjournal-jdk25-main-c8b6666/pressure-supplemental-verified.json)
- 上述批次结束并核对附件后，串行启动[改价与采样验证](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44421474768)。验证分支固定 `a4c63661669864b02aa788cb474c9cd787332fe9`，产品仍为 `53ecf628741e2df3ab43e5f744d1dbabf4131883`。通过实际登录、商品、库存、优惠报价和下单入口建立数据，比较改价前后目录、库存和订单快照，再核对付款及退款。此时仅证明已派发。
- 改价首跑的夹具在注册 HTTP 状态断言为 200 时停止。源码合同是 201，修正验证分支的状态断言和诊断后串行[复跑](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44422203756)。产品提交相同。首跑失败附件 `14482830065` 原样保留；新附件 `14481734342` 的摘要为 `13ac05f40278f6930cb8e614ed588756a978e057da07bbfd1f7384cec6eaa6b8`。P1-03/04 均通过，四个稳定窗各四次按 SKU 版本采集真实 Redis 商品详情、MySQL 库存与结算订单。目录从 39.80 改到 59.80，新单取新价；旧单实体、有效付款和异常退款仍各为 39.80，没有扣减或产生 OrderPaid。[改价逐项验账](plainjournal-jdk25-main-c8b6666/price-verified.json)
- 本地在相同 SHA、Node 24.22.3、pnpm 11.9.0 下完成冻结安装和双端构建，前端散列按顾客端 24 件、管理端 17 件留存。以 Temurin 25.0.5 和 Maven 3.9.16 打包 Gateway 和七项服务，本地仅验证构建。计划用于时钟/时区的本地运行在真实 Identity 就绪后可用内存从 5 GiB 以上降至 2.57 GiB，违反原 3 GiB 与 82% 资源条件。首跑 `INCONCLUSIVE`，所有自有夹具已清理。[本地停点](plainjournal-jdk25-main-c8b6666/browser-clock-lab-01/result.json)
- 按同一产品提交在隔离 Linux 上[串行执行时钟与时区](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44423608815)，仅自动 Chromium 验证顾客端与真实业务服务。验证分支为 `d2b883882743e268614ba154dee148f6831f6729`。执行完成后从附件读回 P0-08/09。组合场景、子智能体内置浏览器体验及最终验迹总裁决为后续依赖项。
- P0-08/09 已完成，GitHub 附件 `14484256629` 的 SHA-256 为 `79158a86a6cdbf40670a57afca2500915b8a658b495f61402d5d8ea5b1452b59`。同一产品和订单用真实登录、订单页创建支付单和服务端读回。仅改浏览器时钟到 2043 年仍按 39.80 元创建唯一支付意图；仅改时区为纽约时，过期订单同对照一样返回 409，没有后续结算或退款记录。夹具清理通过。
- 单项运行与附件核对结束后启动[商城组合场景](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44425705813)，验证分支 `15c1318dfadc1a29197e988de5c4392deb4c9b4d`，固定产品仍是 `53ecf628741e2df3ab43e5f744d1dbabf4131883`。目标是将同一订单的两会话并发、响应丢失、客户端离线、跨午夜、取消、迟到支付、退款、重复回调和切换时区后的再次下单串接，核对四本账。此时只证明已派发。
- 为最终验迹预先再次读取五仓的 exact main、GitHub Actions 检查和实际保护。暗室 `9cb89b9` 的此前失败前端门禁与 npm 审计在新主线均成功。素简记 `53ecf62` 当前 pnpm 审计成功。[当前主线和保护读回](five-repo-main-readback-20261119.json)
- 组合首跑附件 `14484532535` 摘要为 `f36d5050e63dad91877fe7c082e1e8e4de25d30d17662e55dcb08970f558680a`。同一订单实际通过两个登录会话和一次丢失响应，仅形成一份支付意图；MySQL 会话时钟跨东八区午夜后取消、迟到的付款与唯一退款完成。旧单关闭，付款与退款均为 39.80 元，库存 10、锁定 0、无出库和履约记录。切换时区后的后续请求返回 500，供重入时分诊，组合仍为 `INCONCLUSIVE`，清理通过。诊断后继 `df75807308a9d0d8416be568f6cd49d090290c1a` 仅补响应名称、直连路由和幂等键账本观察，产品提交固定，已[派发](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44427192904)。
- 诊断运行确定返回 500 的是网关所经的旧单读请求，纽约时区登录为 200。网关记录试连可能已被重新分配的原交易容器 `172.18.0.9:18104` 并被拒，新交易容器实际为 `172.18.0.12`，直连订单和支付均为 200。重新下单请求尚未到达。由于本夹具在午夜时切换 MySQL 会话时钟而重建容器，采取保持夹具内四项服务 IP 的单变量复跑，保留前两次原始失败。诊断附件 `14484419928`，修订验证分支 `8ade64b4882303e51e51df02332a350c8c48fb0d`，[复跑](https://github.com/NoctilumeDev/PlainJournal/actions/runs/44429046335)待读回。
- 组合复跑通过。GitHub 附件 `14486341332` 的 SHA-256 为 `690d6ba57fde863dd7613e8d3b0e24b14d78c4bcc3f7e6bcb156d0e067f1df64`。同一网关保持在线，四个被重建的实际服务容器维持原测试地址。两个浏览器会话并发、一次丢响应及离线、东八区模拟跨午夜、先取消后迟到支付、唯一退款和重复回调均有事件及账本读回。旧订单 `ORD116696575517917184` 已关闭，单笔收付分别 39.80 元、无履约记录。切换纽约时区后旧单正常读回，新单 `ORD116697130566942720` 单独进入待支付、预占一件且无资金流水。用真实应用、MySQL 8.4.10、RocketMQ 与编译版 Chromium，支付为 Mock 渠道。由[原始附件读回](plainjournal-jdk25-main-c8b6666/combined-pressure-verified.json)完成本轮组合证据，五仓总验收仍须接入独立的本机双端体验。
- 同一产品本地再次启动双端体验所需后端。Identity 就绪时 Windows 可用内存为 2.53 GiB，使用率 83.97%，原 3 GiB 与 82% 条件拒绝继续。结果为 `INCONCLUSIVE`，本次拥有的容器与网络已清理，两个页面未进入实际体验。Windows 如可释放 2–3 GiB，则重新运行原资源预检及相同产品构件。最终验迹尚未运行。[本机验收停点](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-01/result.json)
- 重新向 GitHub 读取五仓当前主线与公开案例引用的 21 个 Git blob。青野 RabbitBridge 的差异对应 #31 的 mandatory return 和消费者取消恢复，主线 H2 路径实跑 5 项真 Broker 与 2 项受控恢复。期序、暗室藏书和归鸿的引用文件逐个与原案例一致。素简记三个生产引用一致，支付对账测试的导入适配 Boot 4，手册新增 L1/B1 局部结论。上述源码比较与既有运行证据分别绑定。[逐仓主线引用读回](public-case-exact-main-readback-20261119.json)
- 重新核对素简记 V1 两次完整实验的原始文件摘要。顺逆两个消息方向分别取得一份消费回执。真实 Gateway/Nacos 切流 359 次请求无失败，旧实例停用后的 23 次全部走新版。回滚的实际边界是旧版能读新版 `PAYMENT_CONFIRMING`，短恢复窗口内没有推进，也没有发出 `OrderPaid`。[V1 实验读回](plainjournal-v1-rollout-readback.json)
- 核对最终双端体验所需的 `53ecf62` Windows 本地构件与当前远端主线、锁文件和实建字节一致。顾客端 24 文件、管理端 17 文件、后端 JAR 8 份均逐项复核，JAR 内确为 Boot 4.1.2 和 Java 17 字节码。构件读回待与正式浏览器记录关联。[双端构件读回](plainjournal-jdk25-main-c8b6666/browser-product-build-readback.json)
- 宿主空闲读数曾回升到 5.88 GiB，按同一构件、夹具和门槛重试双端启动。实际开始时为 3.71 GiB；Identity 就绪后为 2.62 GiB、83.43% 已用，第二次亦停止在资源门槛。诊断未产生网页体验裁决，测试容器与网络清理通过。[第二次验收停点](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-02/result.json)
- 已用安装版 VeriTrail Core 0.13.0 封存五仓总验收第二版，计划摘要 `09735c4d3671dbd5704b1c17347b52ab302debebcebe16aaccd41c2520728d18`。当前仓库保护、历史 V1 双向及回滚边界、两仓 JDK/Boot、工程案例、商城 17 个分项及组合事实已分别绑定六份输入。源清单绑定历史与当前按各自坐标留存，DarkRoomLibrary 的 PR 级依赖检查匹配主线合并候选的成功记录。顾客端和管理端分别保留独立必需观察，暂无对应文件。总验收未执行，旧验收保持原裁决。[已封存计划](five-repo-acceptance-20261119/preflight-01/plan.sealed.json)
- 第三次本机双端尝试由同一运行器单独预检得到 5.90 GiB 后启动，实际启动前为 3.69 GiB，Identity 就绪时再次降到 2.53 GiB、83.96% 已用，触发同一资源门槛。进程已终止，清理读回为空。三次均未进入正式浏览器体验。待宿主释放内存并持续通过真实服务启动各检查点，继续两端独立观察，再执行已封存或按实际构件重新绑定的总验收。[第三次验收停点](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-03/result.json)


优惠券新主线 53ecf628741e2df3ab43e5f744d1dbabf4131883 的保护、来源绑定、候选树和三条主线运行均通过读回。原始 Surefire 证据为 456 项成功、0 跳过、Java 25.0.5；12 个模块行覆盖 13608/18645。见[主线验收](plainjournal-jdk25-main-c8b6666/coupon-exact-main.json)与[原始报告摘要](plainjournal-jdk25-main-c8b6666/coupon-exact-main-reports.json)。补充测试 44417335041 已从同一主线打包五个实服 JAR，仍按动作记录读回。


## 本机产品验收与验迹阶段裁决

- 浏览器构件固定素简记 `53ecf628741e2df3ab43e5f744d1dbabf4131883`。本地自有 Gateway 在 Windows 暴露回环端口，后端仍在隔离内网。顾客端先退出，再启动管理端。第 07 次两个前端入口 SHA-256 分别为 `21806d3306b7a8fae1b47d6c2af7acfb29a61c766ca6ae14e8a2fe80f02dbe05` 和 `9be92ace6b9f7b6348a78de8e7cae411dac73cd2890ba2e29b69c627f16b6853`，与构件清单一致。夹具完成并清理成功。
- 第 07 次父会话顾客端观察到两笔 39.80 元订单约 15 分钟后关闭，支付凭据不可读且无新建支付入口。MySQL 独立读回两单均为 CANCELED、RELEASED，支付、交易和退款均为零。该观察覆盖超时关单，不计为独立手动取消验收。[顾客端观察](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-07/storefront-parent-observation.json)
- 第 07 次管理端子会话在 Codex 内置浏览器用测试 ADMIN 登录。履约和对账界面同时出现读取未完成与空记录提示，可能误导操作员。夹具未注册 Fulfillment 与 Analytics，属于验收环境覆盖缺口。没有在管理端按单取得金额或支付状态。没有提交管理端写操作。保留故障态和缺证裁决。[管理端独立记录](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-07/admin-independent-pm-observation.json)
- 第 08 次独立顾客端成功打开登录表单，夹具到期清理后的登录请求被页面标为未完成。无人工订单变更。第 09 次在同一业务配置下改成先登录再建单，保持原有 15 分钟过期规则。[第 08 次记录](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-08/storefront-independent-pm-observation.json)
- 用安装版 VeriTrail 0.13.0 对封存计划与现有六份输入做阶段裁决。报告 `execution_status=ABORTED`，`verdict=PENDING`。36 条规则通过，6 条未评估，缺顾客端与管理端独立事实两项。阶段报告和首轮原始失败分别留存。[验迹报告](five-repo-acceptance-20261119/partial-02-browser-evidence-pending/acceptance-report.json)

## 两项只读维护核对

- 素简记 #109 的现有三处 benefitMapper.updateById 调用均使用事务内锁定并读出的完整实体。ALWAYS 策略正常把两个锁字段写为 NULL，V8 清理与数据库断言仍有效。未来若引入部分实体更新，未赋值的两个锁字段也会写 NULL。当前未确认存在这种路径。
- 归鸿 #27 的 exact main `9c1fa38e0fa1cb275e685ee24b6c1607a2d35ef6` 仍以 Go 1.27.2 执行 test、vet、build。官方已发布 1.27.4。工具链维护单独排队，未修改归鸿、素简记业务代码、版本或主线。

- 第 12 次在同一素简记产品构件上，按原门槛串行加载服务，管理端到位时可用内存 3.25 GiB。实际网关返回 Trade、Payment、Inventory、Fulfillment 的 OPEN 对账与正向履约列表，五项都是 HTTP 200、业务码 OK、空数组。两笔合成订单均为 39.80 元，无支付或履约记录，已关单并释放预占。独立产品经理在 Codex 内置浏览器得到相同正常空态。对账读取尚未完成期间也出现 0 条和「没有 OPEN 记录」，先前错误态也同样呈现空态。作为产品体验缺口保留，未改产品。[管理端复测](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-12/admin-independent-pm-observation.json)
- 第 09 次先登录后建单没有收到登录完成信号。两条子会话均无法连接内置浏览器，故未生成订单，超时后清理通过。第 13 次重试在真实网关就绪时 Windows 可用内存 2.94 GiB，低于原 3 GiB，未再次开放页面，清理通过。[第 09 次结果](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-09/result.json) · [第 13 次资源证据](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-13/host-routed-gateway.json)
- 安装版验迹 0.13.0 阶段复核已绑定管理端健康空态的独立证据，总裁决 PENDING。42 条规则中 39 条通过，顾客端的 3 条待评。重入条件为宿主在顾客端全链路启动各关继续满足门槛、且独立子会话实际连接到 Codex 内置浏览器。续验登录后创建的测试单，核对手动取消和对照单的订单、库存与支付状态，然后用相同封存计划重新评估。[当前验迹报告](five-repo-acceptance-20261119/partial-04-storefront-blocked/acceptance-report.json)

- 第 14 次只调整本地夹具的启动顺序，支付服务延后到登录和真实建单之后。网关就绪时还剩 3.09 GiB，顾客端预览就绪后为 2.99 GiB，触发原 3 GiB 门槛。同时独立子会话的 Codex 浏览器清单为空。未建单，清理 PASS。[资源读回](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-14/host-portal-storefront-web.json) · [独立连接记录](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-14/storefront-independent-pm-observation.json)
- 第 15 次在同一源码 SHA、JDK、镜像和构件上，仅对本地 Catalog、Marketing、Gateway 的 JVM 堆上限使用 224 MiB。实际开跑可用内存 4.17 GiB，网关就绪时 2.80 GiB、占用 82.27%，原 3 GiB 与 82% 门槛拒绝继续。未开放预览或建单，退出后确认无该次自有 Docker 容器与网络。主会话能列出 IAB，此观察不能充当独立子会话连接。维持顾客端待评。重读封存输入清单 57 项，全部摘要一致。[资源读回](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-15/host-routed-gateway.json) · [夹具结果](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-15/result.json)

- 第 16–18 次改为在独立子会话中先实际创建 IAB 标签再开夹具。同一独立会话成功保持标签贯穿三次尝试，浏览器先决条件可用。16 次 Catalog 就绪 2.965 GiB，17 次 Gateway 就绪 2.820 GiB，均触发 3 GiB 原门槛。18 次准备把商品浏览和登录、后台真实建单、订单页读写分阶段，仍先在 Catalog 就绪阶段以 2.847 GiB 停止，未进入分时切换。三次 INCONCLUSIVE、清理 PASS，回读每次自有容器和网络均为 0。顾客端未登录、未建单。[第 18 次独立记录](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-18/storefront-independent-pm-observation.json) · [第 18 次内存停点](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-18/host-catalog-ready.json)
- 通过 git ls-remote 重读五仓 main，仍与已封存的原计划一致。未发生需要重新绑定构件的主线变化。当前等待宿主资源变化，下一次保持子会话先绑定浏览器，并保留原 3 GiB 和 82% 门槛。

## 五仓终验完成

- 第 19 次独立顾客端验收在素简记固定主线 `53ecf628741e2df3ab43e5f744d1dbabf4131883` 下完成。子会话先预绑定 Codex 内置浏览器，再通过同一标签体验商品、顾客登录和订单页。测试夹具分时加载登录浏览、真实建单与订单查询所需服务，保持原 3 GiB、82% 及其他资源门槛，14 次均通过。清理 PASS，按所有权标签读回容器和网络均为 0。
- 两笔合成订单各 ¥39.80。订单 `ORD116877119560089600` 经页面手动确认取消后刷新仍为已取消。独立事务读回确认为 `USER_CANCELED`，唯一顾客取消转换，库存预占释放，支付单、交易、退款均为零。对照单 `ORD116877115973959680` 在同一观察窗口保持待支付和预占，随后按 `PAYMENT_TIMEOUT` 自然关闭。顾客端支付记录读取期间暂显示支付结果未知，读取完成后切换到未建支付单。管理端维持本次健康空态的只读范围与原对账中提前显示空态的体验记录。[顾客独立观察](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-19/storefront-independent-pm-observation.json) · [取消后账本](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-19/parent-ledger-after-review.jsonl) · [超时对照账本](plainjournal-jdk25-main-c8b6666/browser-product-stage7-lab-19/parent-ledger-after-refresh.jsonl)
- 终验重新读回五仓 main，全部与封存计划一致。57 项历史原始输入重新校验，摘要均一致。以安装版验迹 0.13.0 和原封存计划 `09735c4d3671dbd5704b1c17347b52ab302debebcebe16aaccd41c2520728d18` 评估八份证据，42 项全部通过，执行 COMPLETED，裁决 PASS。产出包 12 项文件字节数与 SHA-256 重读均通过。前序失败和 PENDING 包原样保留。验收覆盖七项计划约定范围。顾客端未用真实资金，管理端只读观察限于本次空队列。[终验报告](five-repo-acceptance-20261119/final-05/acceptance-report.md) · [终验包摘要](five-repo-acceptance-20261119/final-05/acceptance-bundle-manifest.json)

## 上轮临时产物清理

- 仅清理 `node-serial-20261119` 内七个解压副本及一个重复的 Node 24.22.3 可执行文件，共 8 项、1034 个文件、125.23 MiB，已送入 Windows 回收站。解压副本与保留 ZIP 逐文件核对路径、字节数和 SHA-256 后清理；Node 复制件与保留版本 SHA-256 相同。
- 清理后重新核对终验包的 12 份文件和封存的 57 份原始输入，全部摘要一致，裁决仍为 PASS。保留原压缩包、历史失败、已验收构件、仓库源码和工作树。上轮使用的前端及网关端口无监听。Docker Desktop 当前未运行，末次夹具已有清理通过的独立读回。
