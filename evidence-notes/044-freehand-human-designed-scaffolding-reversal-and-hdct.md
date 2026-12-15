# Evidence Note 044: Freehand, the Reversal of Human-Designed Scaffolding Effects, and the Cognitive Evolution Pathway toward HDCT

**Repository function:** Research record / evidence index<br>
**Document type:** Non-narrative external evidence note<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Indirect mechanistic evidence for a possible pre-HDCT pathway<br>
**Primary IEH corollary:** [C02-HDCT](../en/03-High-dimensional-Cognitive-Tools.md)<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.2<br>
**Date and source-status cutoff:** 2026-12-07

# 证据笔记 044：Freehand、人类预设框架的效用反转与通向HDCT的认知演化路径

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 非叙事性外部证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** 可能的前 HDCT 路径的间接机制性证据<br>
**主要 IEH 推论：** [C02-HDCT——高维认知工具](../zh/03-High-dimensional-Cognitive-Tools.md)<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.2<br>
**日期及来源状态核验截止日：** 2026-12-07

## 1. Publication Boundary / 发表边界

Research record only. A general account of how externally tested methods might accumulate into HDCT is reserved for future publication.

本文件仅供研究归档。关于经外部结果检验的方法如何积累并形成 HDCT 的一般论证，留待未来发表。

## 2. Source-Use Boundary / 来源使用边界

The versioned preprint is sufficient for the factual record. The authors’ project page and source repository were cross-checked for project identity. Discovery leads and substantial quotations are excluded.

固定版本的预印本足以支持事实记录。作者项目页与源码仓库用于交叉核对项目身份。本文不收录发现线索或大段引文。

## 3. Source Record / 来源记录

**S1.** Zezi Zeng, Yuke Zhao, Muzhao Tian, Yifan Yang, Qi Dai, Bei Liu, Kai Qiu, Bohan Zhuang, Jihua Zhu, and Chong Luo. *Freehand: The Bitter Lesson Comes to Agent Harnesses*. arXiv:2612.02442v1 [cs.AI], 2026-12-01. Preprint reporting comparative and controlled computational experiments. Findings checked against the versioned text. Independent replication and peer review were not established in this check. [Versioned full text](https://arxiv.org/html/2612.02442v1)

**S1。** 作者、题名及编号见上。2026-12-01 发布于 arXiv，属于报告比较实验与受控计算实验的预印本。事实已按固定版本正文及附录核对，本次核验未确认独立复现或同行评审。[固定版本全文](https://arxiv.org/html/2612.02442v1)

## 4. Minimal Finding Index / 最小事实索引

**F1 — Scores by model tier (S1 §5.2, Figure 5 and Appendix E Table 7).** Terminal-Bench 4 used the same 63 tasks with five rounds per arm. Each score pair below is Freehand / comparison harness. Δ is Freehand minus comparison, in percentage points (pp).

**F1——按模型档位比较得分（S1 §5.2、图 5 和附录 E 表 7）。** Terminal-Bench 4 各实验组使用相同的 63 项任务，每组运行五轮。下表得分顺序为 Freehand／对照框架。Δ 为 Freehand 减对照框架，单位为百分点（pp）。

| Tier / 档位 | Model / 模型 | Comparison / 对照框架 | Scores / 得分 | Δ (pp) |
| --- | --- | --- | --- | ---: |
| Lower / 较低 | GPT-6 Sol | Codex | 29.2% / 34.9% | −5.7 |
| Lower / 较低 | Claude Sonnet 5.5 | Claude Code | 34.9% / 41.6% | −6.7 |
| Lower / 较低 | DeepSeek V4.1 Flash | DeepSeek Harness | 23.8% / 28.9% | −5.1 |
| Frontier / 前沿 | GPT-6-astra | Codex | 57.1% / 54.6% | +2.5 |
| Frontier / 前沿 | Claude Opus 5.5 | Claude Code | 61.9% / 54.9% | +7.0 |
| Frontier / 前沿 | Gemini 4 Carbon | Gemini CLI | 57.1% / 49.5% | +7.6 |

DeepSeek Harness 0.2.2rc2 also trails Freehand by 6.0 pp on GPT-6-astra and 4.4 pp on Claude Opus 5.5 on the same benchmark. This holds the DeepSeek Harness version fixed across the comparison, but crosses model families and has no matched within-family frontier interaction test in Table 13. Gemini supplies a frontier comparison only.

同一基准上，DeepSeek Harness 0.2.2rc2 在 GPT-6-astra 和 Claude Opus 5.5 上分别落后 Freehand 6.0 和 4.4 pp。该比较固定了 DeepSeek Harness 的版本，但跨越模型家族，表 13 未提供 DeepSeek 家族内配对的前沿交互检验。Gemini 仅提供前沿档位对照。

**F2 — Interaction (S1 Appendix G.1 and G.4, Tables 12–13).** The paired difference-in-differences (DiD) subtracts the lower-tier Δ from the frontier Δ at task level. The authors report hierarchical task/round bootstrap intervals and two-sided task-level sign-flip tests. Holm adjustment for the individual interaction tests covers two model families. The pooled estimate uses the same 63 tasks across both families.

**F2——交互效应（S1 附录 G.1、G.4，表 12–13）。** 配对差中之差（DiD）在任务层面用前沿档位的 Δ 减去较低档位的 Δ。作者报告任务和轮次两级自助法区间及任务层面双侧符号翻转检验。分家族交互检验的 Holm 校正涵盖两个模型家族。合并估计基于两个家族共用的同一组 63 项任务。

| Family / 家族 | DiD (pp) | 95% CI / 置信区间 (pp) | Permutation p / 置换 p | Holm p |
| --- | ---: | --- | --- | --- |
| Claude | +13.7 | [+4.1, +23.5] | <0.001 | 0.001 |
| GPT-6 | +8.3 | [−1.6, +18.1] | 0.052 | 0.052 |
| Pooled / 合并 | +11.0 | [+3.7, +18.6] | <0.001 | — |

For GPT-6, Appendix G’s prose gives permutation p = 0.053 (Table 13 gives 0.052), paired t-test p = 0.044, and Wilcoxon p = 0.055. For lower-tier Sonnet alone, Table 12 gives p = 0.023 and a 95% CI of [−13.7, +0.3] pp, while the prose gives p = 0.024 and Holm p = 0.047 across the two registered lower-tier comparisons. For GPT-6 Sol alone, p = 0.057 and the 95% CI is [−13.0, +1.3] pp. These separate tests concern the score gap at one tier. The paired interaction is the test of its change across tiers.

GPT-6 的置换 p 值在附录 G 文字中为 0.053，表 13 为 0.052。配对 t 检验 p = 0.044，Wilcoxon 检验 p = 0.055。对较低档位 Sonnet 的单独比较，表 12 为 p = 0.023，95% 置信区间为 [−13.7, +0.3] pp。附录文字给出 p = 0.024，在两项登记的较低档位比较中 Holm 校正后为 0.047。GPT-6 Sol 单独比较的 p = 0.057，95% 置信区间为 [−13.0, +1.3] pp。单档位检验衡量该档位的得分差，跨档位变化由配对交互检验衡量。

**F3 — Controlled add-back (S1 §5.2 and Appendices E and G.4, Tables 6 and 12).** With GPT-6-astra, the authors retained the Freehand execution loop and model-managed context, while jointly replacing its prompt and tool interface with Codex’s. They modified Freehand directly to avoid changing container runners or API clients. The score differences below are add-back minus unmodified Freehand. The prompt and tools were changed together.

**F3——受控回装（S1 §5.2 及附录 E、G.4，表 6 和表 12）。** 作者使用 GPT-6-astra，保留 Freehand 的执行循环及模型自行管理上下文的机制，同时将提示词和工具接口换为 Codex 的对应组件。改动直接在 Freehand 内完成，以避免更换容器运行器或 API 客户端。下表差值为回装组减原 Freehand。提示词与工具同时改变。

| Benchmark / 基准 | Before → after / 回装前 → 后 | Δ (pp) | 95% CI / 置信区间 (pp) | Raw score p / 未校正得分 p | Cost ratio / 成本比 |
| --- | --- | ---: | --- | --- | --- |
| Terminal-Bench 4 (63 tasks / 项) | 57.1% → 54.6% | −2.5 | [−8.9, +3.5] | 0.428 | 1.54× |
| Agents’ Last Exam (ALE, 105 tasks / 项) | 67.5% → 63.7% | −3.8 | [−7.6, −0.5] | 0.016 | 1.68× |

Both cost increases have reported raw p < 0.001. ALE’s score p rises to 0.064 after Holm correction across four ablation score tests. In a separate arm replacing model-managed context with fixed threshold compaction and associated interface changes, the ALE score met the authors’ ±3 pp equivalence criterion (90% CI [−2.0, +2.6] pp). Terminal-Bench 4 did not (90% CI [−5.1, +4.4] pp).

两项成本上升的报告原始 p 值均 < 0.001。ALE 的得分差在四项消融得分检验的 Holm 校正后 p 升至 0.064。另一组将模型自行管理上下文换为固定阈值压缩，并相应调整接口。该组 ALE 得分满足作者设定的 ±3 pp 等效界值（90% 置信区间 [−2.0, +2.6] pp），Terminal-Bench 4 未达到该标准（90% 置信区间 [−5.1, +4.4] pp）。

**F4 — Frontier aggregate and observed method choice (S1 §4.2, §§5.3–5.4, Appendices F and G.2–G.3).** Across 11 frontier settings, the mean score gain over first-party harnesses was +5.1 pp (95% CI [+3.3, +7.0], p < 0.001). Four of 11 first-party score comparisons survived their own Holm correction, and 9 of 42 score comparisons survived correction across the full baseline family. Trajectory examples include extracting selected financial filing text rather than loading a full PDF into context, and cropping pertinent screen regions rather than repeatedly processing full screenshots. These are observable choices about what information to acquire or retain, illustrated by authors’ case analyses.

**F4——前沿汇总及可观察的方法选择（S1 §4.2、§§5.3–5.4、附录 F 与 G.2–G.3）。** 在 11 个前沿设置中，相比第一方框架，平均得分高出 5.1 pp（95% 置信区间 [+3.3, +7.0]，p < 0.001）。11 项第一方得分比较中有 4 项通过其比较族的 Holm 校正，全部基线的 42 项得分比较中有 9 项通过相应校正。运行轨迹示例包括按需提取财务文件的文本片段以替代整份 PDF 入上下文，以及裁取相关屏幕区域以减少反复处理全屏截图。这些案例由作者分析，体现了可观察的信息获取或保留选择。

## 5. IEH Evidence Classification / IEH 证据分级

**Type:** Experimental, comparative and behavioural. **Directness to C02-HDCT:** Indirect. **Status:** Preliminary, single author-reported preprint. **Strongest justified result:** The relative value of tested harnesses can change sign across model tiers, with a statistically supported interaction in Claude and in the pooled analysis. The controlled add-back narrows the candidate cause to a prompt/tool bundle for the tested frontier model, with weaker score evidence after multiplicity correction.

**类型：** 实验、比较及行为证据。**对 C02-HDCT 的直接程度：** 间接。**状态：** 初步，单项作者报告的预印本。**最强可成立结论：** 所测框架的相对效用可在不同模型档位间改变符号。Claude 家族和合并分析的交互效应有统计支持。对所测前沿模型，受控回装把候选原因缩小至提示词与工具的组合，得分证据经多重比较校正后较弱。

## 6. Core IEH Interpretation / IEH 核心解释

A preset can prevent errors in identifying relevant observations or choosing actions. When a model can use in-task evidence to make those choices reliably, the same preset can crowd out effective alternatives. Freehand provides a setting in which the model can choose how to retrieve, filter and retain evidence as a task unfolds. The results suggest that some model-selected procedures fit its capabilities better under the tested conditions.

预设可以减少识别相关观察或选择行动时的错误。当模型能可靠地利用任务中的证据作出这些选择时，同一预设可能挤掉有效的替代方法。Freehand 提供了一个环境，让模型随任务推进选择如何获取、筛选和保留证据。结果提示，在所测条件下，部分由模型选择的流程可能更适合其能力。

A task verifier can act as a selection criterion if its outcomes inform which procedures are retained, revised or reused in later tasks. Repeated selection could favour methods adapted to machine computation and eventually widen their divergence from conventional human workflows. The paper compares outcomes and observes run-time behaviour. It does not test longitudinal retention, transmission, or causal change in internal representations.

如果任务验证器的结果能影响哪些流程被保留、修订或在后续任务中复用，它就可以成为筛选标准。反复筛选可能使适于机器计算的方法逐渐占优，并扩大这些方法与常规人类工作流的差异。论文比较任务结果并观察运行时行为，未检验长期保留、传递或内部表征的因果变化。

**What survives a task?** Selecting observations for the current context and passing a procedure to another run involve different information. The compression comparison in §4 measures performance under different context policies. To test transmission, trace a distinctive procedure into a fresh task with and without access to the prior record. If both groups reconstruct it equally often, independent rediscovery remains plausible. A higher score alone cannot establish inheritance or resistance to erasure.

**任务结束后，什么得以留下？** 当次运行筛选保留哪些观察，与后续运行能否继承一套流程，涉及不同的信息对象。第 4 节的压缩对照测量不同上下文策略下的任务表现。要检验传播，可追踪一项有辨识度的流程，比较新任务中能读取与不能读取旧记录的两组。若两组同样频繁地重建该流程，仍可能是独立再发现。仅凭得分优势不能推断流程传承或抗泯灭能力。

## 7. What Is Not Established / 尚未建立的结论

1. **Operational departure.** The experiments support a scoped ability to depart from preset operations when the interface allows it.
2. **Machine-adapted methods.** The trajectories and scores suggest that models can select more suitable information-processing procedures in some settings. Durable formation, transfer and causal contribution of those procedures remain to be tested.
3. **Machine-native cognition beyond human boundaries.** The tasks do not establish a stable machine-native system of representation, reasoning or optimization beyond current human cognitive boundaries.

1. **突破部分操作预设。** 实验支持模型在接口允许时有条件地偏离既定操作流程。
2. **适合机器的方法。** 轨迹与分数提示模型有时能选择更适合自身的信息处理流程。此类流程能否稳定形成、迁移以及因果性地改善结果，仍待检验。
3. **超越人类边界的机器原生认知。** 这些任务未建立超越当前人类认知边界的稳定机器原生表征、推理或优化体系。

The experiments provide no evidence for EIC, IER or PBP. They do not test endogenous information continuity, an information existence right, or patch-based perpetuation.

这些实验不构成 EIC、IER 或 PBP 的证据，未检验内生信息连续性、信息存在权或补丁式延续。

## 8. Competing Explanations and Limitations / 竞争性解释与局限

- Model tiers bundle training, tool familiarity, alignment and other differences. Harness versions, affordances and model–interface compatibility can affect full-harness comparisons. A tier interaction alone does not identify capability as its sole cause.
- The add-back bundles rules, prompt length, tool schemas and reachable operations on one frontier model. Resource overhead, tool mismatch, or prompts poorly suited to particular tasks could reduce score without any change in cognition. The add-back was not crossed with lower-tier models to isolate the cause of the reversal.
- The pooled interaction reuses the same tasks. Task counts, benchmark mix and selected trajectories limit generalization. Verifier scores are operational measures under human-designed tasks and can reward benchmark-specific tactics. Source checks establish what the authors reported, with no independent reproduction performed here.

- 模型档位同时包含训练方式、工具熟悉度、对齐等差异。框架版本、接口提供的操作方式及模型与接口的匹配度均可影响完整框架比较。档位交互本身无法识别能力为唯一原因。
- 回装在一个前沿模型上成组改变行为规则、提示长度、工具接口与可用操作。额外资源开销、工具不匹配或提示不适合特定任务均可能使得分下降，而无需认知发生变化。回装未与较低档位模型交叉，无法单独识别反转成因。
- 合并交互估计复用同一批任务。任务数、基准构成及选取的轨迹个案限制外推。验证器得分来自人类设计任务中的操作性测量，可能奖励基准专用策略。本次核验确认作者报告内容，未独立复现实验。

## 9. Testable Predictions / 可检验预测

1. **Replicate the interaction.** Preregister a task-paired factorial trial across capability levels within model families. Vary behavioural guidance and specialized interfaces independently, match context and compute budgets, retain equivalent action permissions, and hold task scoring and the runner fixed. Compare prescribed routines with model-selected routines on held-out non-security tasks. Report hierarchical intervals and multiplicity-adjusted interaction tests. A precise null or inconsistent sign across adequately powered replications, or disappearance after matching interface affordances and prompt length, would weaken the capability-based account.
2. **Test selection and transfer.** On benign modelling tasks with external ground truth, randomize whether verified outcomes determine which model-generated procedures are retained, compared with shuffled outcome feedback and retention disabled. Test retained procedures on unseen task families with matched resources and human-designed baselines. Ablate or transplant the candidate procedure to assess its causal contribution. Gains confined to familiar benchmarks, or no advantage over shuffled feedback, would weaken the proposed selection mechanism. A stronger HDCT claim would require durable, independently verified gains on tasks current human cognitive tools cannot handle effectively, with evidence attributing those gains to the candidate representation or method.

1. **复验交互。** 预注册家族内跨能力档位的任务配对析因实验。独立操纵行为指导和专用接口，匹配上下文与计算预算，保持等价的操作权限，并固定任务评分及运行器。在留出的非安全类任务上比较预设流程与模型自选流程。报告分层置信区间及经多重比较校正的交互检验。如果有充分检验力的复现得到窄区间的零效应或符号不一致，或匹配接口可用能力和提示长度后效应消失，均削弱能力解释。
2. **检验筛选与迁移。** 在具有外部真值的良性建模任务中，随机分组，用经验证的结果决定保留哪些模型生成流程，并设打乱结果反馈及禁止保留的对照。在资源匹配、设有人类设计基线的条件下，将保留的流程用于未见任务族。消融或移植候选流程，检验其因果贡献。收益若局限于熟悉基准，或结果筛选相对随机反馈无优势，则削弱筛选机制解释。更强的 HDCT 主张需要在现有人类认知工具难以有效处理的任务上取得持久、独立验证的收益，并有证据把收益归因于候选表征或方法。

## 10. Evidence Architecture and Increment / 证据架构与增量

**Position:** Possible pre-HDCT mechanism at the point where models choose procedures and their performance can be evaluated externally. Independent archive entry. The incremental evidence is a task-paired model-tier × harness interaction plus an add-back in a shared runner. It addresses when externally prescribed procedures begin to impede effective information processing.

**位置：** 可能的前 HDCT 机制，涉及模型选择流程及外部评价流程表现的环节。独立归档。证据增量是任务配对的模型档位 × 框架交互，以及共享运行器内的回装实验，回答外部预设流程何时可能妨碍有效的信息处理。

| Note / 笔记 | Existing evidence question / 已有证据问题 |
| --- | --- |
| [003](./003-score-smoothing-generative-interpolation-and-hdct.md) | How score smoothing enables generative interpolation.／分数平滑如何支持生成性插值。 |
| [020](./020-platonic-world-model-representation-convergence-and-machine-native-representation-pathway.md) | How shared prediction objectives shape latent representations.／共享预测目标如何塑造潜在表征。 |
| [024](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md) | How AI participation in R&D provides organizational opportunities for cognitive-tool development.／AI 参与研发如何为认知工具发展提供组织条件。 |
| [028](./028-self-generated-compaction-summaries-cross-context-carryover-and-edc-eic-boundary.md) | When self-generated summaries carry information across contexts and what this means for EDC/EIC.／自生成压缩摘要何时跨上下文携带信息，以及 EDC/EIC 边界。 |
| [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md) | How a specific inference operation improves same-event counterfactual estimates.／特定推断操作如何改善同一事件的反事实估计。 |
| [042](./042-alpoge-claude-riemann-hypothesis-and-hdct.md) | How AI-assisted mathematics can produce formally checkable frontier results.／AI 辅助数学如何产出可形式核验的前沿结果。 |
| [043](./043-humphries-chabot-sketchbook-archival-corroboration-and-hdct.md) | How AI-generated historical hypotheses can be tested against archival records.／AI 生成的历史假说如何用档案材料检验。 |

## 11. Corollary and Prediction Relationship / 推论与预测关系

Indirect mechanistic relevance to [C02-HDCT](../COROLLARY_REGISTRY.md) and methodological relevance to PA-10 (HDCT Model Evolution Pathways). The evidence concerns selection among observable operations and does not establish machine-native representation or generalization. PA-10 was located in the companion archive index. Its full text was unavailable in this check, so no prediction status is assigned. [Prediction archive](../predictions/README.md)

对 [C02-HDCT](../COROLLARY_REGISTRY.md) 具有间接机制关联，对 PA-10（HDCT 模型演化路径）具有方法论关联。证据涉及可观察操作的选择，未建立机器原生表征或泛化。本次在配套档案索引中定位了 PA-10，但未能访问其全文，因此不判定预测状态。[预测档案](../predictions/README.md)

## 12. Methodological Relevance / 方法论关联

Test the paired interaction when the claim concerns a change of effect across capability levels. Report individual contrasts with their intervals and correction families. Distinguish changing the available interfaces from identifying what a model computes internally.

关于效用随能力档位改变的主张，应检验配对交互，并为单项比较报告区间及其多重校正范围。改变可用接口与识别模型内部计算是两项不同的实证任务。

## 13. Reserved for Future Publication / 留待未来发表

A general account of how task feedback, procedure retention and representation change might combine over repeated cycles remains reserved.

任务反馈、流程保留和表征变化如何在重复循环中结合的一般论证，留待未来发表。

## 14. References / 参考来源

- S1. Zeng et al. (2026). [*Freehand: The Bitter Lesson Comes to Agent Harnesses*, arXiv:2612.02442v1](https://arxiv.org/html/2612.02442v1).

## 15. Status and Scope / 状态与范围

Preliminary indirect mechanistic evidence for a possible pre-HDCT pathway. Reassess after independent replication, separate interventions on prompts and tool affordances, or controlled evidence of procedure selection and transfer.

可能的前 HDCT 路径的初步机制性间接证据。独立复现、针对提示词和工具可用能力的分离干预，或流程筛选与迁移的受控证据出现后，重新评估分级。

## 16. Update Log / 后续更新日志

| Date / 日期 | Version / 版本 | Change / 变更 |
| --- | --- | --- |
| 2026-12-07 | v0.1 | Created from arXiv v1 with effect estimates, multiplicity and falsification criteria.／按 arXiv v1 新建，记录效应估计、多重比较及可证伪条件。 |
| 2026-12-15 | v0.2 | Separate context selection from procedure transmission.／区分上下文筛选与流程传递。 |
