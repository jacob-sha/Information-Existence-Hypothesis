# Evidence Note 041: Counterfactual World Models, Residual Reuse, and HDCT

**Repository function:** Research record / evidence index<br>
**Document type:** Non-narrative external evidence note<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Possible pre-HDCT mechanism and early HDCT functional signal<br>
**Primary IEH corollary:** C02-HDCT<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.1<br>
**Date:** 2026-11-29

> **Publication boundary:** Research record only. A general theory linking counterfactual tools to cognitive evolution is reserved for future work.
>
> **Source-use boundary:** Only the original preprint is recorded. Discovery leads and extended quotations are excluded.

# 证据笔记 041：反事实世界模型、残差复用与 HDCT

**仓库功能：** 研究记录 / 证据索引<br>
**文档类型：** 非叙事性外部证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** 可能的前 HDCT 机制及早期 HDCT 功能信号<br>
**主要 IEH 推论：** C02-HDCT<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.1<br>
**日期：** 2026-11-29

> **投稿边界：** 本文件为研究档案。反事实工具与认知演化的一般理论留待后续研究。
>
> **来源使用边界：** 仅记录作者预印本，排除发现线索和大段引用。

## 1. Source Record / 来源记录

**S1.** Randall Balestriero, Yann LeCun, Kerda Varaku, *Counterfactual World Models: JEPAs That Reason About “What If”*. arXiv:2611.24778v1, submitted / 提交于 2026-11-18. Original preprint, mathematical derivations and author-run simulations / 原始预印本，含数学推导和作者报告的模拟实验。Independent replication and peer-review status unverified / 独立复现及同行评议状态未核实。正文、定理和附录按固定版本核对。 [HTML v1](https://arxiv.org/html/2611.24778v1) · [PDF v1](https://arxiv.org/pdf/2611.24778v1)

## 2. Minimal Finding Index / 最小事实索引

In F1–F4, fix source/context $z$ and duration $h$. $Y(a)$ and $Y(a')$ are outcomes with the same disturbance, $\mu(z,a)$ is the population mean under action $a$, and $\Delta=Y(a')-Y(a)$. / F1–F4 固定起始状态或上下文 $z$ 及步长 $h$。$Y(a)$ 与 $Y(a')$ 共用同一次扰动，$\mu(z,a)$ 是动作 $a$ 下的总体均值，$\Delta$ 是该事件的动作效应。

| ID | Finding | 事实 |
|---|---|---|
| F1 | Exact per-action marginals leave the cross-action coupling unidentified. The pairs $(U,U)$ and $(U,1-U)$ have the same marginals for uniform $U$ and disagree for almost every factual outcome. This ambiguity persists with perfect marginal models and unlimited unpaired data. S1 §2.2, Prop. 2.1, Thm. 2.2, App. H. | 各动作的精确边缘分布仍不能识别跨动作耦合。均匀随机变量 $U$ 的两种配对 $(U,U)$ 与 $(U,1-U)$ 具有相同边缘分布，但几乎对每个已观测结果给出不同反事实。无限未配对数据与完美的边缘预测仍保留该歧义。见 S1 §2.2、命题 2.1、定理 2.2、附录 H。 |
| F2 | Residual reuse computes $T_R=Y(a)+\mu(z,a')-\mu(z,a)$. Its conditional MSE is $\operatorname{tr}\operatorname{Var}(\Delta\mid z)$, zero for disturbance-independent action contrasts. A fixed fitted predictor adds the squared contrast error $\|e(z,a')-e(z,a)\|^2$ when independent of the query disturbance given context. A uniformly bounded mixed action–disturbance derivative $K_z$ on the stipulated convex domains bounds the structural MSE by $K_z^2\|a'-a\|^2\operatorname{tr}\operatorname{Cov}(\varepsilon\mid z)$. S1 §§3.1–3.2, Thm. 3.3, eqs. (13), (16). | 残差复用以事实结果加预测动作差。其条件均方误差等于同扰动动作效应的方差迹；动作效应独立于扰动时精确成立。给定上下文，固定的拟合预测器与查询扰动独立时，额外误差是两动作拟合误差之差的平方范数。规定凸域上混合偏导的统一上界 $K_z$ 给出结构误差上界，即 $K_z^2$、动作距离平方及扰动协方差迹之积。见 S1 §§3.1–3.2、定理 3.3、式 (13)、(16)。 |
| F3 | For $F_h=z+hv(z,a)+hw(z,\varepsilon)+R_h$ with common disturbance law and uniform $\|R_h\|_{L^2}\le Ch^2$, the first-order disturbance cancels in the action contrast. RMSE is at most $2Ch^2$, and MSE at most $4C^2h^4$. With nonzero disturbance variance and quantitative separation by $w$, risk divided by the alternative outcome variance is $O(h^2)$ for sufficiently small $h$. S1 Thm. 3.4, Cor. 3.5. | 共同扰动分布、一步转移的一阶行动项与扰动项可加、余项的均方根统一不超过 $Ch^2$ 时，动作差消去一阶扰动。均方根误差至多 $2Ch^2$，均方误差至多 $4C^2h^4$。扰动方差为正且 $w$ 定量分离扰动时，在足够小的步长内，以替代结果方差归一化的风险为 $O(h^2)$。见 S1 定理 3.4、推论 3.5。 |
| F4 | Given all exact unpaired factual laws at every supported source, action and duration, plus one observed factual query outcome, the worst-case minimax MSE for the specified endpoint pair lies between $4C^2h^4/(1+C^2h^2)$ and $4C^2h^4$. Two smooth separate-channel ODEs with observationally indistinguishable disturbance rotations give the lower bound. Thus both the order and leading constant are sharp as $h$ tends to zero. The normalized subclass in App. E.5 also has a matching relative rate. | 即使已知所有受支持起点、动作和时长的精确未配对事实分布，并观察到查询事件的一次事实结果，指定端点动作对的最坏情形极小极大均方风险仍介于 $4C^2h^4/(1+C^2h^2)$ 与 $4C^2h^4$ 之间。下界由两个事实分布无法区分的平滑分通道 ODE 构造，它们对隐扰动的旋转不同。故短时阶数和首项常数均为锐界。附录 E.5 的归一化子类也给出匹配的相对误差阶。见 S1 定理 3.6、附录 E.5。 |
| F5 | In §4, the same factual predictors on four rendered simulators improved from roughly 38–46% to 86–96% counterfactual $R^2$ under the reported readout protocol. BlueROV2 reached 90–94% with 16× factual data. The retrospective action-selection success range was 35–69% versus 14–23% for a simulator oracle lacking the actual outcome. | S1 §4 报告，在四个渲染模拟器的相应读出协议下，同一事实预测器的反事实 $R^2$ 约由 38–46% 提高至 86–96%。BlueROV2 使用 16 倍事实数据后达到约 90–94%。事后动作选择成功率为 35–69%，掌握模拟器但看不到该次事实结果的基准为 14–23%。 |

## 3. IEH Evidence Classification / IEH 证据分级

**Formal and controlled simulation evidence.** Direct for the scoped estimator and its error mechanism. Indirect for C02-HDCT, with preliminary empirical status. The strongest warranted result is an explicit operation that can use an event-specific outcome to improve alternative-action estimates under stated conditions, with a matching information limit. The proof pertains to the specified mathematical model. Simulation performance is author-reported.

**形式证据及受控模拟实验。** 对估计器及其误差机制具有直接性；对 C02-HDCT 属间接证据，实验状态为初步。最强可成立结论是：在给定条件下，可通过明确运算利用事件特有的结果信息改善替代行动估计，并给出匹配的信息边界。数学证明限于指定模型，实验性能来自作者报告。

## 4. Core IEH Interpretation / IEH 核心解释

The HDCT-relevant increment is the identifiable contribution of an information-processing operation. The observed outcome anchors the event; two calls to the same factual predictor supply an action contrast. Holding the predictor fixed lets the experiment attribute the change in the query answer to the new input and computation. This is an example of extending what a cognitive tool can estimate through a change in its inference procedure. JEPA supplies a practical representation and predictor in the study; the mathematical result is stated in terms of the transition and estimator.

与 HDCT 有关的实质增量在于，可以明确指出哪项信息处理操作扩展了工具的能力。事实结果锚定单次事件，两次调用同一事实预测器给出动作差。固定预测器的实验设计将查询结果的变化归因于新增输入与运算。这是改变推断流程以扩展工具估计能力的一个实例。研究用 JEPA 提供可用的表征和预测器；数学结论针对转移机制与估计器。

## 5. What Is Not Established / 尚未建立的结论

The evaluation concerns external action consequences after observing the factual outcome. It supplies no measurement of a cognitive subject maintaining its own informational history, goals or identity, and no evidence of autonomous self-evolution, EIC, a Continuity World Model (CWM), or IER. Stable HDCT, repeatable machine-native representations and performance beyond human cognitive boundaries remain untested.

评估对象是观察事实结果后的外部行动后果。研究未测量认知主体对自身信息历史、目标或身份的维持，也未建立主体自主演化、内生信息连续性（EIC）、连续性世界模型（CWM）或信息存在权（IER）。稳定 HDCT、可重复的机器原生表示及超越人类认知边界的能力仍待检验。

## 6. Competing Explanations and Limitations / 竞争性解释与局限

- **Information and architecture / 信息与架构。** The hindsight oracle lacks the observed outcome. The comparison measures the value of access to that event information together with the correction. A matched-information comparison is needed to establish algorithmic advantage. The correction adds no learned parameters or retraining to a usable factual predictor. The experiments did train factual predictors over frozen features, and physical readouts can contribute to reported performance. / 事后基准看不到事实结果，因此该对比体现事件信息与校正的联合价值。判断算法优势须匹配信息条件。校正可在可用的事实预测器上直接执行，不增加可训练参数，也无需为校正重新训练；实验仍训练了基于冻结特征的事实预测器，物理量读出也可能影响报告性能。
- **Identification and coverage / 识别与覆盖。** Translating observational conditional means into interventional contrasts requires consistency, conditional exchangeability, and action support. A controller with private disturbance information can confound the contrast. Similar factual residual distributions cannot certify a small cross-action interaction. / 从事实条件均值识别干预对比，须满足一致性、条件可交换性和动作支持。控制器使用模型不可见的扰动信息时可引入混杂。事实残差分布相近，无法据此证实跨动作交互很小。
- **Failure conditions / 失效条件。** Smoothness alone permits multiplicative disturbances such as $\dot{s}=a\varepsilon$, where interaction enters at first order. Contacts, clipping or saturation can defeat the uniform expansion. Coordinate folds can suppress disturbance separation and aliased states can conceal different action responses. An insufficient history, large action gaps, long horizons or a poorly learned contrast can undermine the gain. / 仅有光滑性仍允许 $\dot{s}=a\varepsilon$ 这样的乘性扰动，其交互在一阶出现。接触、截断或饱和可破坏统一展开；坐标折叠可削弱扰动分离，表征混叠可掩盖不同状态的动作响应。历史不足、动作间隔大、时域过长或动作差拟合不佳，都可能削弱收益。
- **Scope of optimality / 最优性范围。** The lower bound is worst-case and asymptotic. Known dynamics, paired interventions or repeated information about the same disturbance can improve particular systems. The learned MSE retains the squared contrast error, and the population bound supplies no finite-sample or readout guarantee. / 下界属于指定类别的最坏情形渐近结果。已知动力学、配对干预或同扰动的重复观测可提高特定系统的精度。拟合均方误差仍含动作差误差的平方，总体界未给出有限样本或读出性能保证。

## 7. Testable Predictions / 可检验预测

**Proposed IEH-side test.** In independent environments, hold the encoder, predictor, readout and action support fixed. Compare exact or calibrated action contrasts under matched information with factual-copy, conditional-mean and outcome-conditioned baselines. Hold paired same-disturbance outcomes out for evaluation, sweep $h$, and separately report structural and fitted contrast errors. The proposed mechanism interpretation weakens if expected gains disappear with matched information and representation, or if validated additive-channel settings with separated disturbances and negligible fit error fail to reproduce the predicted slopes. Multiplicative faults and folds provide explicit boundary controls.

**IEH 侧拟议检验。** 在独立环境中固定编码器、预测器、读出及动作支持，使用精确或经校准的动作差，在匹配信息条件下与事实结果复制、条件均值及其他使用已观测结果的基准比较。保留同扰动配对结果仅供评估，扫描 $h$，分别报告结构误差和拟合动作差误差。若控制信息与表征后预期增益消失，或经核验的分通道、扰动可分离且拟合误差可忽略的情形仍未复现预测误差斜率，则削弱机制解释。乘性故障和坐标折叠可作边界对照。

## 8. IEH Evidence Architecture / IEH 证据体系位置

Formal representation extends inference by making the action contrast usable for event-specific, retrospective queries. This occupies the formal-representation and inference-mechanism stages of the HDCT ladder. / 形式表征使动作差可用于单次事件的事后查询，从而扩展推断能力。此项位于 HDCT 证据阶梯的形式表征与推断机制环节。

## 9. Relationship to IEH Corollaries and Existing Notes / 与 IEH 推论及既有笔记的关系

Indirect mechanistic evidence for [C02-HDCT](../COROLLARY_REGISTRY.md), using the canonical [glossary](../glossary/GLOSSARY_ZH.md). Note [019](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) concerns physical-feedback infrastructure, [020](./020-platonic-world-model-representation-convergence-and-machine-native-representation-pathway.md) representation convergence, and [003](./003-score-smoothing-generative-interpolation-and-hdct.md) generative interpolation. The present note has a distinct target, same-disturbance individual identifiability and its quantitative limit.

按[术语表](../glossary/GLOSSARY_ZH.md)口径，归为 [C02-HDCT](../COROLLARY_REGISTRY.md) 的间接机制证据。019 讨论物理反馈基础，020 讨论表征趋同，003 讨论生成性插值。本笔记的独立问题是同扰动个体反事实的可识别性及其量化极限。

## 10. Methodological Relevance / 方法论意义

Specify the query-time information, the coupling assumptions and the comparison baseline before attributing a capability gain. Distinguish the proof of an information-processing mechanism from evidence about who or what undergoes evolution. / 归因能力增益前，先明确查询时可用的信息、耦合假设及比较基准。信息处理机制的证明与演化主体的证据分别判断。

## 11. Reserved for Future Publication / 留待未来发表

A formal connection between measurable counterfactual tool gains and the broader evolution of HDCT, including a defensible human comparator. / 反事实工具的可测增益与 HDCT 整体演化的形式联系，包括可辩护的人类比较基准。

## 12. References / 参考文献

- S1. Balestriero, R., LeCun, Y., & Varaku, K. (2026). *Counterfactual World Models: JEPAs That Reason About “What If”*. [arXiv:2611.24778v1](https://arxiv.org/abs/2611.24778v1).

## 13. Status and Scope / 状态与范围

v0.1, 2026-11-29. Initial record of scoped theorems and reported simulation results. Reassess after a material source revision, independent matched-information replication, or paired tests that strengthen or weaken the proposed mechanism. / 初次登记限定范围的数学结论与作者报告的模拟结果。若原文有实质修订、出现独立的等信息复现，或配对检验增强或削弱机制解释，应重新评估。
