# 五仓公开工程案例对照

项目风险沿用原案例账册。重新核对的是保护主线中的相关实现以及已取得的定点复验，每项运行保留其原始提交和适用条件。

| 顺序 | 仓库 | 实际核查与复验 | 结论范围 |
| --- | --- | --- | --- |
| 1 | 青野 | 以消息确认、路由与消费责任为重点。#31 修正发布被退回后的数据库降级和消费者被取消后重建订阅。主线 `c02e222` 的报告中两项恢复信号和五项真实 Broker 生命周期通过。 | Broker 生命周期与受控信号分别留证。助手单实例与模型语义仍按已有合同。 |
| 2 | 期序 | `0a035dc` 上的冻结输入、权限重检和恢复围栏引用与原审查版本一致。原 `f39398e` 上的四组抽签、16,384 次分配及 256 次反序重放由验迹裁决通过。 | 结论覆盖样本、资格和重放规则。它不把不同资格图的个人中签率解释为应当一样。 |
| 3 | 暗室藏书 | `335c005` 的真实 MySQL 通知任务验证到期接管与旧 token 回写。Boot 4 主线 `9cb89b9` 的同条件回归包含借还、预约、入库和幂等，另有七项真实 RabbitMQ 生命周期。 | 通知处理按已有至少一次语义，外部 SMTP 不在所测业务链。 |
| 4 | 归鸿 | `9c1fa38` 的 SMTP 不确定回执、任务 owner/epoch、单写者见证与恢复边界对照原审查引用未变化。`eda1909` 的五组合成分类样本及 Go/Python 集成结果原样保留。 | 分类采样证据限于观察的数据、场景和触发条件，未进行公网邮箱送达。 |
| 5 | 素简记 | 原 L1 验证库存确认租约交错和持久副作用，B1 验证一条 Payment→Trade 慢依赖。V1 已在固定旧新构件上验证数据库 V5–V20、双向事件、Gateway 切流和待库存确认回滚限制。 | 各项按自己的构件、测试条件和时间保留。最终 Boot 4 的同版本压力组合及双端浏览器另行判定。 |

- [原案例账册](../distributed-review-20261027/review-ledger.json) · [主线引用差异](public-case-current-source-delta.json) · [青野主线复验](../qingye-notification-recovery-20261118/pr31-exact-main.json) · [期序验迹包](../qixu-fairness-20261118-scaled/acceptance-bundle/acceptance-report.md) · [暗室主线复验](darkroom-boot412-main-qualification/boot412-exact-main.json) · [归鸿分类输出](../guihong-classification-distributed-review-20261118/classification-samples.ndjson) · [素简记 L1/B1](../plainjournal-l1-b1-merge-20261029/merge-summary.json) · [素简记 V1](../plainjournal-v1-20261118/runtime-summary.md)
- 公开案例用来选择待验证的失效条件，包括确认与责任交接、租约失效后继续执行，以及请求超时后重复操作的业务效果。[RabbitMQ 可靠性](https://www.rabbitmq.com/docs/reliability) · [Redis 分布式锁](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) · [AWS 幂等重试](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) · [美团核心交易可用性实践](https://tech.meituan.com/2018/04/19/trade-high-availability-in-action.html)