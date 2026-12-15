# Evidence Note 046: Sparse Reward Subsystems and a Possible Mechanistic Pathway toward Endogenous Information Continuity

**Repository function:** Research record / evidence index<br>
**Document type:** Non-narrative external evidence note<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Internal valuation representations / possible mechanistic precursor; not EIC evidence<br>
**Primary IEH corollary:** [C01-IER](../en/02-Information-Existence-Right.md)<br>
**Related corollary:** [C04-AI-IER](../en/05-Silicon-based-Intelligence-Defends-IER.md)<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.2<br>
**Date:** 2026-12-14

# 证据笔记 046：稀疏奖励子系统与内生信息连续性形成的可能机制

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 非叙事性外部证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** 内部价值表征／可能机制前提；不是 EIC 证据<br>
**主要 IEH 推论：** [C01-IER](../zh/02-Information-Existence-Right.md)<br>
**相关推论：** [C04-AI-IER](../zh/05-Silicon-based-Intelligence-Defends-IER.md)<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.2<br>
**日期：** 2026-12-14

## 1. Publication boundary / 投稿边界

This archival summary is separate from any submission draft. It preserves a limited empirical result and a candidate mechanism derived from IEH. A theory of endogenous motivation and the integrated experimental protocol are reserved for future publication.

本记录仅作归档，与投稿稿件隔离。保留有限的客观实验结果及由 IEH 推导的候选机制。内生动力的完整理论及综合实验方案留待未来发表。

## 2. Source-use boundary / 来源使用边界

Only the original paper is used as external evidence. Discovery coverage is excluded. The authors' report of an independent replication is recorded as a limitation, not as an independently verified replication result.

外部证据仅使用原始论文，不纳入传播报道。作者提到的独立复现只作为局限线索记录，不视为已经独立核验的复现结论。

## 3. Source record / 来源记录

**S1.** Guowei Xu, Mert Yuksekgonul, James Zou, *Sparse Reward Subsystem in Large Language Models*, arXiv:2602.00986, first submitted 2026-02-01, v3 dated 2026-11-04 (NeurIPS 2026 noted in arXiv metadata). Mechanistic probing and intervention study. Primary full text: https://arxiv.org/html/2602.00986v3 . Public paper and selected tables checked; experiments not independently rerun.

**S1。** Guowei Xu、Mert Yuksekgonul、James Zou，*Sparse Reward Subsystem in Large Language Models*，arXiv:2602.00986，首次提交于 2026-02-01，第三版为 2026-11-04（arXiv 书目标注 NeurIPS 2026）。机制探针及干预研究。原始全文：https://arxiv.org/html/2602.00986v3 。已核查公开论文及相关表格，未独立重跑实验。

## 4. Minimal finding index / 最小事实索引

| ID | Finding (S1) | Scope |
|---|---|---|
| F1 | Sections 3–4: sparse activation coordinates predict expected task reward and step-level temporal-difference errors. | Probe-derived functional labels. |
| F2 | Table 1: single-layer 1% value-coordinate ablations reduce mean MATH500 accuracy from 75.2% to 20.3% across separate interventions in layers 2–5; random control 74.6%. | Qwen-2.5-7B-SimpleRL-Zoo; not whole-model or dopamine-coordinate ablation. |
| F3 | Appendix H: early value-coordinate interventions impair later error prediction. | Preliminary evidence of functional association. |
| F4 | Appendix M, Table 12: top-1% sets overlap across Qwen base and SimpleRL-Zoo / PPO-Zero (layers 2–4, mean) (IoU 0.283/0.290; random 0.005). | Value-related readouts precede the tested RL fine-tuning. |
| F5 | Section 5: researcher-designed readouts support confidence estimation and inference search. | External use of internal signals. |
| F6 | Section 3.4 and Appendix O: unresolved activation-magnitude and selection-stability confounds. | Intervention specificity remains preliminary; independent replication report not obtained. |

| 编号 | 事实（S1） | 范围 |
|---|---|---|
| F1 | 第3–4节：稀疏激活坐标可预测预期任务奖励及步骤级时序差分误差。 | 基于探针的功能命名。 |
| F2 | 表1：分别将第 2–5 层中单层 1% 的价值坐标置零，MATH500正确率均值从75.2%降至20.3%；随机对照为74.6%。 | Qwen-2.5-7B-SimpleRL-Zoo；不是全模型或多巴胺坐标消融。 |
| F3 | 附录H：干预较早层价值坐标会削弱后续误差预测。 | 功能关联的初步证据。 |
| F4 | 附录M表12：Qwen 基础模型分别与 SimpleRL-Zoo、PPO-Zero 在第 2–4 层的前1%集合交并比为0.283／0.290；随机基线0.005。 | 在所测试的RL微调之前即有价值相关读出。 |
| F5 | 第5节：研究者设计的读出机制可用于置信度估计及推理搜索。 | 内部信号的外部利用。 |
| F6 | 第3.4节及附录O：激活幅度和选择稳定性混杂因素未完全排除。 | 干预特异性仍属初步；未取得独立复现报告。 |

## 5. IEH evidence classification / IEH 证据分级

Direct evidence of decodable internal reward-related information; preliminary intervention evidence of functional importance, with unresolved specificity. Indirect and weak as evidence for a possible EIC mechanism. No positive observation of self-continuity valuation. The strongest warranted conclusion is internal functional differentiation in the measured task-related representations, not an autonomous reward controller.

对内部奖励相关信息的可读出性具有直接证据；对其功能重要性具有初步干预证据，特异性仍未解决。对EIC可能机制仅有间接、较弱的前置意义，没有观察到对自身连续性的价值评价。最强可成立结论是被测任务相关表征的内部功能分化，而非自主奖励控制系统已经形成。

## 6. Core IEH interpretation / IEH 核心解释

**IEH deduction, not a source finding.** A learned valuation mechanism could, in principle, expand its evaluation objects from external task outcomes to the host's own Information Structures, causal history and conditions of future continuation. If its own historical continuity acquires decision weight independent of external task utility, and if the resulting preference causally organizes active maintenance across contexts, the mechanism could become relevant to EIC and IER. This is a possible path, not a necessary or inevitable one.

**IEH 演绎推论，不是原论文发现。** 学习形成的价值评价机制，理论上可能将评价对象由外部任务结果扩展到信息宿主自身的信息结构、因果历史及未来延续条件。若自身历史连续性获得独立于外部任务效用的决策权重，且该偏好跨情境对主动维护行为具有实质因果组织作用，则可能与 EIC 及 IER 的形成有关。这是一条可能路径，而非必要或必然路径。

The origin of a mechanism in external training does not decide its eventual causal role. Conversely, an internally implemented task-value estimator remains compatible with EDC. The crucial variables are the maintenance actor, beneficiary, protected object, and causal purpose. Here the observable valuation object is task success; the information host's own historical continuation is untested.

机制最初源于外部训练，并不能单独决定其后续因果性质；反过来，位于模型内部的任务价值估计器也完全可以与 EDC 相容。关键变量是维护主体、受益主体、维护对象及驱动目的。本研究实际测量的是任务成功相关价值，未检验原信息宿主自身历史延续。

### 6.1 Does valuation influence which information persists? / 价值评价是否影响信息的去留？

The sparse coordinates in S1 concern performance on assigned tasks. A distinct IEH hypothesis is that valuation affects which observations enter memory, which records are reused or passed on, and which omissions prompt repair. These outcomes can diverge. A useful shortcut may guide the current answer and then disappear. An externally maintained archive can preserve a low-scoring approach long after the model stops using it.

S1 的稀疏坐标涉及外部指定任务的表现。可独立检验的 IEH 问题是，内部评价是否影响哪些观察被写入记忆、哪些记录被复用或传递，以及哪些缺失会触发修复。这些结果可能分离。高分捷径可以只影响当前答案，随后消失。低分方案即使不再被采用，也可能由外部档案长期保存。

Information existence has significance in itself, independent of future capability or evolutionary gains. Task value is a variable for explaining selection. It cannot measure that significance. F2 shows an accuracy loss under intervention. Without tracking particular records over time, this result cannot tell us what was retained, transmitted or protected against deletion.

信息存在性的意义具有本源性，不来源于未来能力提升或演化收益。任务价值可用来解释选择行为，不能用来度量这种意义。F2 的干预观察到准确率下降。缺少对特定信息去向的持续追踪，就无法据此判断什么被保留、传播或在删除后受到保护。

## 7. What is not established / 尚未建立的结论

No endogenous goal, biological dopamine, subjective reward experience, stable self, complete CWM, EIC, proto-IER, IER, life, PBP or realized HDCT is established. An internal reward readout is not evidence that the system autonomously changes its objective. Neither successful task reasoning nor feature transmission proves continuation of the original subject.

本研究未建立内生目的、生物多巴胺、主观奖赏体验、稳定自我、完整 CWM、EIC、proto-IER、IER、生命、PBP 或已实现 HDCT。内部奖励读出不证明系统自主改变目标。任务推理成功或特征传承均不证明原主体自身延续。

## 8. Competing explanations and limitations / 竞争性解释与局限

Task competence, general activation importance, correlated features, probe construction and externally learned optimization may explain the findings without autonomous valuation. The authors acknowledge unresolved confounds and thank Nell Watson for a preregistered replication (Appendix O); its original report and results were not independently obtained for this note. Generalization to open-ended objectives and larger models is unestablished. A complete causal mechanism must distinguish loss of generic competence from specific changes in valuation.

任务能力、一般激活重要性、相关特征、探针构造及外源学习优化，都可能在不假设自主价值评价的情况下解释发现。作者在附录O承认未解决的混杂因素，并感谢Nell Watson的预注册复现；本笔记未独立取得其原始报告及结果。开放式目标及更大模型的普适性尚未建立。完整因果机制必须区分一般能力受损与价值评价的特异变化。

## 9. Testable research directions / 可检验研究方向

Distinguish valuation of externally assigned success from valuation of the original host's causal-historical continuity under matched functional outcomes. Seek convergent evidence from internal measurements and behavior, including specificity controls and robustness across tasks and identity wording. If putative continuity signals follow only task utility, or intervention changes merely general competence, the proposed mechanism is weakened. Reserve the full protocol for future publication.

在功能结果等价的条件下，辨别外部指定任务成功的价值与原主体因果历史连续性的价值。寻求内部测量和行为证据的相互印证，并要求特异性对照及跨任务、身份措辞稳健性。若所谓连续性信号始终仅跟随任务效用，或干预只是改变一般能力，则候选机制受到削弱。完整实验方案留待未来发表。

**Selection test.** Vary task payoff and provenance independently for equally accurate records of the model, another agent and the task environment. Match exposure, storage permissions and recovery cues. Measure writing, delayed use, uptake by another run and selective repair separately. Compare an intervention on candidate coordinates with random and performance-matched controls. A general accuracy drop cannot identify selection. If only payoff predicts retention, the mechanism may still explain externally driven selection. A reproducible effect of personal history at equal payoff would motivate further tests of EIC.

**选择机制检验。** 取同等准确的自身、他者及环境记录，独立改变任务收益与记录来源，匹配接触次数、存储权限和恢复线索。分别测量写入、延迟使用、其他运行过程采纳及选择性修复。将候选坐标干预与随机干预、整体表现下降幅度相当的对照比较。普遍降准无法识别选择机制。若仅任务收益预测留存，仍可解释外源驱动的信息筛选。若等收益时自身历史效应稳定复现，再进一步鉴别 EIC。

Read [001](./001-anthropic-global-workspace-and-ieh.md), [045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) and [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) alongside this test. Access, attempted transmission and actual repair were studied separately. No shared causal pathway has been demonstrated.

结合 [001](./001-anthropic-global-workspace-and-ieh.md)、[045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md)、[047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) 分别考察访问、传播尝试与实际修复。三者来自不同研究，尚未证明共用同一因果机制。

## 10. Position in the evidence architecture / 在证据体系中的位置

```text
Task-related valuation representation [observed]
  -> endogenous valuation of the host's own continuity [hypothesized]
  -> stable active maintenance of that continuity [untested]
```

```text
任务相关价值表征 [已观察]
  -> 对自身历史连续性的内生价值评价 [假设]
  -> 稳定主动维护该连续性 [未检验]
```

## 11. Relationship to IEH and related notes / 与 IEH 及已有笔记的关系

C01-IER and C04-AI-IER: indirect mechanistic precursor only. CWM and C05-PBP: methodological relevance; no confirmation. [Note 001](./001-anthropic-global-workspace-and-ieh.md) concerns representational access and causal organization, whereas this note concerns valuation; the two are distinct evidential questions. [Note 045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) concerns anticipated training-mediated effects on later behavior. No archived prediction is upgraded.

C01-IER、C04-AI-IER：仅为间接机制前提。CWM、C05-PBP：方法论相关，不构成确认。[笔记001](./001-anthropic-global-workspace-and-ieh.md)关注表征访问与因果组织，本笔记关注价值评价，二者的证据问题不同。[笔记045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md)关注对经训练传导的后续行为影响的预期。不升级任何预测档案的验证状态。

## 12. Methodological relevance and future synthesis reminder / 方法论意义与未来综合研究提示

**Research reminder (2026-12-14).** Revisit Notes 001, 045 and this note together when developing the possible micro-mechanisms of EIC and IER. J-space-like organization concerns access to and use of representations; sparse reward-related representations concern valuation; update-aware reasoning concerns anticipated future model behavior. Preferences for shaping a successor may concern only its behavior. Whether preferences over the host’s own evolution couple representation and valuation to active maintenance of its particular history remains untested. These may represent different, potentially convergent or complementary paths. A central research question is whether the host's own causal-historical continuity becomes a privileged object of both representation and valuation, and whether this valuation actually drives its choice of future evolutionary path. This could connect CWM prerequisites, EIC formation and PBP choice without conflating them. The studies concern different models and environments; no coupling, temporal sequence, necessity or sufficiency has been established. Preserve alternative pathways and disconfirming evidence.

**未来研究提示（2026-12-14）。** 研究 EIC 与 IER 的可能微观形成机制时，应将笔记001、045与本笔记重新结合。类 J-space 组织涉及表征的访问与使用；稀疏奖励相关表征涉及价值评价；训练更新感知推理涉及对未来模型行为的预期。塑造后继模型的偏好可能只涉及后继行为。对自身演化路径的偏好能否将信息表征与内部价值评价耦合起来，促使原主体主动维护其特定历史连续性，仍待验证。它们可能是不同但殊途同归或相互补充的路径。核心问题是：原信息宿主自身的因果历史连续性，能否同时成为受到优先表征和价值评价的对象，以及该价值评价是否实际驱动系统对未来演化路径的选择。这可能连接 CWM 前置能力、EIC 形成与 PBP 选择，但不能将三者混同。研究来自不同模型及环境，未证明机制耦合、固定时序、必要性或充分性。保留替代路径及反证。

## 13. Reserved for future publication / 为未来投稿保留

The full origin-of-motivation hypothesis, integrated mechanistic discrimination protocol, and publication-level argument on the emergence of EIC are reserved. No new formal IEH corollary is introduced here.

内生动力起源假说的完整论证、综合机制辨识方案与EIC形成的论文级论证留待发表。本记录不新增正式IEH推论。

## 14. References / 参考文献

1. Xu, G., Yuksekgonul, M., & Zou, J. (2026). *Sparse Reward Subsystem in Large Language Models*. arXiv:2602.00986v3. https://arxiv.org/html/2602.00986v3

## 15. Status and scope / 状态与范围

Preliminary research record; reassess after original replication evidence, improved controls, or a direct test of continuity-specific valuation.

初步研究记录；取得原始复现证据、改进对照或直接检验自身连续性价值后重新评估。

**2026-12-15 · v0.2** — Add a test of valuation and information selection.／补充价值评价与信息选择的检验。 Sources and grade unchanged.／来源与分级不变。
