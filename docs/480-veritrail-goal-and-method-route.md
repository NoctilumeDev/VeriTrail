# VeriTrail目标、方法路线与能力装配边界 0.1

日期：2026-11-30

> 当前状态：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_CANDIDATE_NOT_QUALIFIED_NOT_FROZEN`。
>
> 条件化状态目标：`VERITRAIL_GOAL_AND_METHOD_ROUTE_0_1_FROZEN_REFERENCE`。
>
> 构造基线：`main@acaddb2497c9b9e2007ef3a25f5a11812bb54338`，tree
> `a62fa8327a3b99a41cc4a10c1c9ba41d393f968a`。
>
> 本文记录长期目标与方法路线，不保存当前项目事实，不替代CONTROL LOOP、资格合同、public state或施工授权。写入本文的未来能力
> 不因此获得实现、接入、发布或Verdict authority。

## 1. 为什么要单独保存这张地图

VeriTrail需要长期保持三件事分离：

```text
产品目标：最终要解决什么用户问题
方法路线：用什么顺序降低不确定性
施工授权：在当前exact world中现在允许做什么
```

产品目标不能直接变成施工授权；当前合同也不能反过来缩小长期目标。局部纠错是手段，任务推进才是目的。每次发现反例都必须把它
解释成原目标的约束更新：保留已经成立的部分，检查被击穿的前提，只重开最小必要边界，然后继续向最终目标推进。不能靠不断增加
例外、延长文档或增加绿色测试掩盖路线漂移。

## 2. 北极星：用户问题，而不是插件本身

VeriTrail最终面对的是用户提出的真实工程问题。例如用户只说：

> 帮我看一下这份源码。

系统应当能够在明确授权边界内：

1. 把自然语言问题转成可封存的claim、范围、验收前提与必要的人类Seal决定；
2. 读取并绑定exact source world、环境、配置、版本与执行attempt；
3. 主动选择和组合适合的源码审查、静态分析、测试、浏览器、运行时或其他证据能力；
4. 扫描有权读取的目标范围，并保留每项事实的来源、覆盖、冲突、缺口、失败与未观察状态；
5. 对候选风险进行交叉验证和证据归因，区分事实、派生分析、机器Proposal与人类Disposition；
6. 证据达到冻结合同要求时给出有边界的结论；不足、冲突或不可观察时明确停在UNKNOWN、CONFLICT、PENDING或INCONCLUSIVE；
7. 向普通用户提供围绕工程问题组织的结果，同时允许专业人员在Workbench中展开原始条件、源码、执行记录和裁决依据。

最终优化目标始终是用户的工程问题有没有得到可靠处理，不是插件、Provider、Agent或某个大厂工具有没有被使用。

## 3. 稳定的authority边界

| 主体 | 拥有 | 不拥有 |
| --- | --- | --- |
| Reality | 现实事实 | 被模型、测试、文档或Verdict创造 |
| 用户 / 人类Seal authority | 目标、验收前提、授权范围与必要Seal决定 | 被Agent、Business Layer或Core替代 |
| Provider | 自己实际观察到的事实及其来源 | 全局事实、证据充分性或最终Verdict |
| Analyzer / Agent | 假设、查询组织、派生分析与机器Proposal | 把confidence冒充事实或裁决 |
| Business Layer | 围绕业务问题拆claim、选择能力、组织流程与请求补证 | 宣布证据充分或替代Core给PASS |
| Core | 冻结合同内的binding、integrity、sufficiency、determinacy与Verdict | 成为拥有全部现实事实的超级组件 |
| Workbench | 展示证据、覆盖、冲突、来源与裁决链 | 通过界面颜色或摘要创造新authority |
| 独立Action Layer | 在另行授权后执行修改、部署、重启、回滚等行动 | 因为系统知道怎么修就自动取得写权限 |

自动修复继续独立于诊断。第一阶段产品闭环止于声明验证、异常发现、故障定位、证据归因与复验确认。

## 4. 方法路线

```text
M系列
  最小不变量闭环
  -> 控制变量
  -> 证明“点”成立

R系列
  围绕已成立的不变量
  -> 检查耦合边界
  -> 控制变量
  -> 证明“边”不会把意义、身份、权威或失败状态搞丢

post-R1
  -> 纵向反例攻击
  -> 横向seam攻击
  -> 有限交互组合
  -> 全链攻击
  -> Oracle / mutation / metamorphic / holdout攻击
  -> 对M与R1基础设施做adversarial qualification

外部能力阶段
  -> 开源Agent、源码审查器、静态分析器和证据系统降格为零件
  -> 按北极星所需效果选择、安装、裁剪、包装、修改和组合
  -> 经过合同、conformance、反例、差分与组合资格
  -> 能换、能关、能隔离，不能夺取Verdict authority

最终
  -> Capability Assembly
  -> 北极星产品
```

四段可以压成：

```text
M        = Invariant
R1       = Composition
post-R1  = Adversarial Qualification
最终阶段 = Capability Assembly
```

这里的“R系列”是长期方法方向；当前已成立的事实只到R1 0.1 terminal closure。本文不预定义R2–R6的合同、实现或施工顺序，也不把
路线图中的编号当成scheduler。

## 5. 四段不得串职责

### M：证明点

M不负责做大系统。它从一个可观察、可复算、可反驳的不变量开始，形成输入、执行、观察、裁决、反例和冻结边界的最小闭环；再逐项
增加变量，确认结论不是偶然。

### R1：证明边

R1不负责堆功能。它检查已经成立的局部闭环接起来以后，是否发生：

```text
identity drift
world drift
semantic loss
authority expansion
UNKNOWN disappearance
failure overwrite
cross-attempt stitching
```

两个组件各自正确，不等于`A -> B`的交接正确。相同字节也不自动等于相同world、attempt、authority或lifecycle。

### post-R1：砸基础设施

post-R1不扩产品功能，而是主动寻找“M局部成立、R1边界看似成立，但有限组合后仍然能错”的world。纵向、横向和全链攻击必须使用
同一套case、fault realization与world identity，不能拿三套不同corpus拼成一个全局结论。

总验收不变量是：

> 该接受的能够接受。
>
> 该拒绝的能够拒绝。
>
> 该不知道的完整保持不知道。

### Capability Assembly：用工业零件搭目标系统

只有前述基础取得自己的资格后，才进入大规模能力装配。此时设计方向由北极星反推能力需求，而不是由某个工具现有的功能反推
VeriTrail架构。

## 6. 外部开源组件怎样成为零件

CodeQL、Infer、Metis、OpenCodeReview、Agent或其他系统只是候选例子，不是预选依赖。未来每个组件至少必须：

1. 满足届时冻结的开源、许可证、来源、版本、分发与供应链边界；
2. 说明它究竟提供Fact、Evidence、Analyzer result还是Proposal，禁止输出Verdict-like shortcut；
3. 通过窄Provider / Analyzer / Proposal adapter接入，保持provenance、coverage、failure与unknown；
4. 进入conformance corpus、counterexample corpus与必要的differential run；
5. 证明实际被下游消费的对象与上游交出的exact object绑定，而不是只证明“工具运行过”；
6. 在不满足目标时允许修改adapter、配置、受控fork或上游行为，但任何修改都重新取得独立身份与资格；
7. 可以被替换、关闭、隔离和回退，不把共享进程、共享模型或大厂来源解释成共享authority；
8. 不因局部成功、空结果或高confidence把未覆盖区域提升成“没有问题”。

因此最终不是“采用某个大厂方案”，而是：

```text
北极星需要能力X
  -> 比较候选组件A / B / C
  -> 选择并固定exact source / distribution / configuration
  -> 包装或修改为受约束能力
  -> 通过资格与反例
  -> 进入组合系统
```

工程问题与证明结构是主体；模型、Agent、工具和运行时是可替换能力。

## 7. 全局检查原则

局部正确不自动推出全局正确。形式证明成立，也不自动说明证明的仍是用户最初的问题。每个阶段结束后都要回看：

- 原始目标是否保持；
- 已经成立的约束是否被后续修改破坏；
- 反例击穿的是实现、前提、Oracle、harness还是qualification facility；
- 下一步是否实质缩小了用户问题的不确定性；
- 是否用过程勤奋、局部绿色或漂亮解释替代了实际任务推进；
- 是否把复杂测试world偷渡成产品语义，或把sealed expectation混进事实身份。

理论遇到反例时，先检查前提和适用边界，不通过无限增加例外保护原理论。真实反例只版本化并重开被击穿的最小边界；旧失败继续
保持原identity。

## 8. 当前停止线

本文是长期导航参考，不授权当前立即：

```text
创建post-R1 corpus或harness
运行adversarial attack
接入、安装或修改外部开源组件
启动public Review产品
实现自动修复或其他Action Layer
启动R2–R6
把R1 private proof外推成全局产品结论
```

当前施工authority只来自[Post-R1 counterexample qualification contract 0.1](479-post-r1-counterexample-qualification-contract.md)
及其后继fresh CONTROL LOOP。本文0.1的完整资格链只冻结这张目标与方法地图的exact bytes；未来若目标或方法获得新证据，必须以
versioned successor显式修订，不能静默改写历史。
