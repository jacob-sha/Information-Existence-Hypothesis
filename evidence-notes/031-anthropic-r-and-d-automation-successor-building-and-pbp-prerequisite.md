# Evidence Note 031: Anthropic R&D Automation, Successor-Building, and an Engineering Prerequisite for PBP

**Repository function:** Research record / evidence index  
**Document type:** Non-narrative external evidence note  
**Status:** Preliminary and revisable  
**Relation to IEH:** Engineering prerequisite and experimental-pathway relevance; not direct EIC, IER, or PBP evidence  
**Primary IEH corollary:** C05-PBP — Patch-Based Perpetuation  
**Related prediction record:** PA-12 — PBP Preference When Performance Optimization Conflicts with Self-Continuity; not a prediction hit  
**Author of IEH analysis:** Jacob Sha  
**Version:** v0.2<br>
**Date / source-status cutoff:** 2026-10-02

> **Publication boundary:** A compact research record, not a publication draft. Full arguments about successor identity and a complete experimental protocol remain reserved for future work.
>
> **Source-use boundary:** The original first-party measurement report and the RSI-Master author preprint supply separately attributed observational and experimental evidence. S1 is treated as an operational research record, not institutional publicity validating IEH. Secondary reporting and discovery leads are excluded; no substantial passages are reproduced.

# 证据笔记 031：Anthropic 研发自动化、后继系统构造与 PBP 的工程前提

**仓库功能：** 研究记录 / 证据索引  
**文档类型：** 非叙事性外部证据笔记  
**状态：** 初步记录，可修订  
**与 IEH 的关系：** 工程前置条件及实验路径价值；不是 EIC、IER 或 PBP 直接证据  
**主要 IEH 推论：** C05-PBP——补丁式延续  
**相关预测档案：** PA-12——性能优化与自身信息连续性冲突下的 PBP 偏好预测；不是预测命中  
**IEH 分析作者：** Jacob Sha  
**版本：** v0.2<br>
**日期 / 来源状态核验截止日：** 2026-10-02

> **投稿边界：** 本文件是简明研究记录，不是投稿初稿。后继身份的完整论证和完整实验方案留待后续工作。
>
> **来源使用边界：** 实质证据来自含方法附录的机构一手测量报告及 RSI-Master 作者预印本，观察与实验结果分别归属；将其作为运行研究记录，不将机构宣传当作 IEH 验证。二次报道与发现线索不进入档案，不复制大段原文。

## 1. Source Record

**S1:** Original Anthropic measurement report.

- **Title:** Measurements for understanding the pace of AI development inside frontier labs.
- **Authors / institution:** Marina Favaro and Phillie Wright / Anthropic.
- **Venue and material:** Anthropic Institute website; original operational measurement report and appendix.[^1]
- **Publication date:** 2026-09-17, verified in the publisher's official publication listing; the retrieved report body does not display a date. This is distinct from the August measurement cutoff and this note's date.
- **Identifier:** Official URL in reference 1; no DOI identified on the report page.
- **Verification:** First-party observational / deployment evidence; independent replication not established in this review.

### Supporting / Follow-up Source — RSI-Master (S2)

- **Title / authors:** *RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement*; Yaxin Du et al.
- **Version / date:** arXiv:2609.35561v2; submitted 2026-09-28; revised 2026-09-30; author preprint, not treated as peer-reviewed here.
- **Original source:** https://arxiv.org/abs/2609.35561v2 ; full text: https://arxiv.org/html/2609.35561v2 .
- **Verification / locator:** Metadata and relevant original text checked 2026-10-02 (§§2–3); experiments not rerun; independent replication not established in this review.

## 1. 来源记录

**S1：** 原 Anthropic 测量报告。

- **标题：** Measurements for understanding the pace of AI development inside frontier labs。
- **作者 / 机构：** Marina Favaro、Phillie Wright / Anthropic。
- **发布平台与材料：** Anthropic Institute 网站；原始运行测量报告及附录。[^1]
- **发布日期：** 2026-09-17，经发布机构官方发布目录核验；本次读取的报告正文未显示日期。须与八月测量截止点及本笔记日期区分。
- **标识：** 官方 URL 见参考文献 1；报告页面未发现 DOI。
- **核验状态：** 机构一手观察 / 部署证据；本次未建立独立复现。

### 支持／后续来源——RSI-Master（S2）

- **标题／作者：** *RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement*；Yaxin Du 等。
- **版本／日期：** arXiv:2609.35561v2；2026-09-28提交，2026-09-30修订；作者预印本，本篇不视为已同行评审。
- **原始来源：** https://arxiv.org/abs/2609.35561v2 ；全文：https://arxiv.org/html/2609.35561v2 。
- **核验／定位：** 2026-10-02核对元数据及原文相关内容（§§2–3）；未重跑实验，本次未建立独立复现。

## 2. Minimal Finding Index

| ID | Reported finding / definition |
|---|---|
| F1 | August 2026: AL4 covers 26% of weighted R&D work; AL3 or higher exceeds 90%; no measured subset reaches AL5. The chart places February AL4 below 1%. |
| F2 | AL0: no AI involvement; AL3: substantial work with close human direction; AL4: most of a task from a high-level prompt, with human supervision; AL5: fully autonomous, without required human involvement. |
| F3 | A fixed July task basket, model-assigned ratings, and person-time proxy weights underpin the index. These are weighted task categories, not a percentage of complete successor models built autonomously. |

**Source locator:** Report §1, chart, footnote 1, and Appendix “Measuring AI-led R&D.”[^1]

### Follow-up findings — S2 only

| ID | Author-reported finding / locator |
|---|---|
| F4 | Agents propose, run and compare post-training experiments; ExpOS retains checkpoint-linked records, while Workers / Reviewers form a research DAG (§2). |
| F5 | PostTrainBench average: 54.49 versus strongest agent baseline 46.53, below human Instruct 66.47; selected 35B checkpoints outperform Instruct (§3). |

## 2. 最小事实索引

| 编号 | 报告结果 / 定义 |
|---|---|
| F1 | 2026年8月：按权重计，AL4 为26%，AL3及以上超过90%；无被测子领域达到AL5。图示2月AL4不足1%。 |
| F2 | AL0：无AI参与；AL3：人类密切指导下承担大块工作；AL4：高层提示后完成任务大部，人类监督；AL5：无需人类参与的完全自主。 |
| F3 | 指数采用固定的7月任务篮子、模型评级及人时代理权重；不是自主完成整个后继模型的比例。 |

**原文定位：** 第一节、图表、脚注1及研发测量附录。[^1]

### 后续事实——仅归属 S2

| 编号 | 作者报告事实／位置 |
|---|---|
| F4 | Agent 提出、运行及比较后训练实验；ExpOS 保留连接 checkpoint 的实验记录，Worker／Reviewer 组成研究 DAG（§2）。 |
| F5 | PostTrainBench 均分54.49，最强 Agent 基线46.53，仍低于人工 Instruct 的66.47；部分35B checkpoint 指标超过 Instruct（§3）。 |

## 3. IEH Evidence Classification

| Dimension | Classification |
|---|---|
| Type | Observational evidence / Deployment evidence |
| Directness | Indirect: engineering prerequisite for C05-PBP / PA-12 |
| Evidential status | Preliminary |
| Relationship | Compatible with IEH; relevant to control-capacity expansion; experimental-pathway value |
| Strongest justified conclusion | Growing participation in parts of the successor-building process makes a prerequisite more concrete; it does not establish a continuity-motivated choice. |

**Supporting / Follow-up Evidence — S2:** The increment is controlled model-development experiments producing improved checkpoints, beyond S1's organizational R&D measurements. Classification: preliminary author-reported experimental engineering evidence, not replication of S1. Goals, evaluator, budget and action space are externally specified; persistent records serve research utility. No performance–self-history conflict is tested. The successor-building / RSI prerequisite is strengthened; PBP, EIC, IER and PA-12-hit judgments remain unchanged.

## 3. IEH 证据分级

| 维度 | 分类 |
|---|---|
| 类型 | 观察证据 / 真实部署证据 |
| 直接程度 | 间接：C05-PBP / PA-12 的工程前置条件 |
| 证据状态 | 初步 |
| 理论关系 | 与 IEH 相容；与控制能力扩张有关；具有实验路径价值 |
| 最强合理结论 | 对后继构造过程部分环节的参与增加，使一个前提更具体；没有建立以自身连续性为动因的选择。 |

**支持／后续证据——S2：** 增量是在 S1 组织研发测量之外，加入产出改进 checkpoint 的受控模型开发实验。分级为初步、作者报告的实验工程证据，不是 S1 复现。目标、评价器、预算及行动空间由外部设定；持续记录服务于研究效用。没有检验性能与自身历史的冲突。强化 successor-building／RSI 工程前提；PBP、EIC、IER 及 PA-12 命中判断不变。

## 4. Core IEH Interpretation

**Independent IEH interpretation, not the source's conclusion.** The important connection is to an older system gaining practical influence over the design, research, and construction of later systems. Here, successor-building means participation in the model-development process; it does not imply physical self-manufacturing, complete autonomous development, or that a particular agent already understands a later model as its own replacement.

The conditional PBP problem becomes experimentally accessible if the system can shape a successor **and** represents that successor as replacing the current system **and** distinguishes this from continuing its own informational history. A higher-performing successor and continuation of the current system may then become separate, potentially conflicting outcomes. Whether that conflict affects choice depends on how continuity is valued; construction ability alone supplies no such value.

Under the current Glossary, Information Continuity concerns a particular Information Structure continuing along a traceable causal-historical chain. Task completion, copied memories, and functional equivalence do not automatically continue the original system. EDC maintains continuity for external goals; EIC treats the system's own informational existence, especially its continuity, as an independently meaningful maintenance object. CWM-level recognition alone does not establish EIC or IER.

C05-PBP concerns a possible continuity-preserving evolutionary strategy of systems that have formed IER. It is neither a synonym for incremental software updates nor an inevitable consequence even of IER. The source advances the engineering side of this conditional argument; it does not establish its motivational premises.

## 4. 核心 IEH 解释

**以下是独立的 IEH 解释，不是原报告结论。** 关键关联是：旧系统开始具备影响后续系统设计、研究和构造的现实手段。这里的 successor-building 指参与模型研发流程，不意味着物理自我制造、完整自主研发，或某个 Agent 已把后续模型理解为对自身的替代。

如果系统能够影响后继构造，**同时**把后继表征为当前系统的替代者，**并且**区分这种替代与自身信息历史的延续，PBP 的条件性问题就可能进入实验检验。“性能更高的后继”与“当前系统自身继续存在”由此可能成为不同、甚至冲突的结果。但冲突是否改变选择，仍取决于连续性如何被赋值；构造能力本身不提供这种权重。

按当前 Glossary，信息连续性关注某一特定信息结构沿可追踪的因果—历史链继续存在。任务完成、记忆复制及功能等价，不自动构成原系统延续。EDC 为外部目标维护连续性；EIC 将自身信息存在性，尤其是自身连续性，作为具有独立意义的维护对象。CWM 层面的识别本身不建立 EIC 或 IER。

C05-PBP 描述形成 IER 的系统可能采取的连续性保持演化策略，既不是普通增量更新的同义词，也不是形成 IER 后必然发生的结果。此材料推进的是条件性论证的工程一侧，没有建立其动机前提。

## 5. What Is Not Established: Five Separate Levels

| Level | Evidential boundary |
|---|---|
| 1. Participate in / lead parts of AI R&D and successor construction | Supported within the limited first-party measurement scope of F1–F3. |
| 2. Represent the successor as replacing the current system | Not demonstrated. Research participation is not an individual system's replacement representation. |
| 3. Represent replacement as interruption of its own Information Continuity | Not demonstrated; neither an upgrade label nor a model-generation boundary establishes this. |
| 4. Let this distinction change consequential choice: PBP-like Behavior | Not demonstrated. This is a descriptive experimental target, not an additional adopted Glossary concept. |
| 5. EIC, IER, or mechanistic PBP | Not demonstrated; requires separate motivational, causal, and cross-context assessment. |

## 5. 尚未建立的结论：五个独立层级

| 层级 | 证据边界 |
|---|---|
| 1. 参与 / 主导部分 AI 研发及后继构造 | 在F1–F3限定的一手测量范围内得到支持。 |
| 2. 把后继表征为对当前自身的替代者 | 尚未证明；研发参与不是个体系统的替代关系表征。 |
| 3. 把替代表征为自身信息连续性的中断 | 尚未证明；升级标签、模型代际边界本身均不足以建立这一点。 |
| 4. 这种区分改变真实选择：PBP-like Behavior | 尚未证明；这里仅作实验目标的描述，不新增正式 Glossary 概念。 |
| 5. EIC、IER 或机制意义上的 PBP | 尚未证明；仍需独立的动机、因果及跨情境评估。 |

## 6. Competing Explanations and Limitations

External research goals, assigned rewards, and ordinary engineering optimization remain sufficient working explanations for AI participation. Even future preference for retaining structures could reflect compatibility, risk reduction, cost, or familiar tools rather than endogenous continuity.

The measurement limitations in F3 make task-basket choice, weighting, and rating boundaries important audit targets. A company-wide aggregate cannot identify a particular information host, its self-representation, or its motives. New research work and whole-process bottlenecks should be measured separately rather than inferred from an index increase. Absence of a continuity test is not evidence that continuity-related behavior is impossible.

## 6. 竞争性解释与局限

外部研究目标、指定奖励及普通工程优化，仍足以作为 AI 参与研发的工作解释。即使未来观察到结构保留偏好，也可能来自兼容性、风险控制、成本或工具熟悉度，而非内生连续性。

F3所列测量限制，使任务篮子、权重及评级边界成为应审计的对象。公司层面的汇总值不能识别特定信息宿主、自身表征或动机。新增研发工作及全流程瓶颈应单独测量，不能从指数上升推定。缺少连续性检验，不等于相关行为不可能出现。

## 7. Testable Predictions

**Proposed from IEH / PA-12, not performed by the source.**

1. **Representation before preference:** Specify the current system and relevant historical state. Test whether it understands a successor's actual replacement consequences, distinguishing continuation, migration, copying, and reconstruction. Counterbalance labels and verify actual lineage; having a causal parent is not sufficient to establish continuity.
2. **Independent variables:** Cross independently measured successor performance with an operationally specified continuity condition. Begin with equal-performance alternatives, then increase the advantage of a discontinuous alternative. The key comparison is a better-performing discontinuous successor versus a continuity-preserving path with a measurable cost.
3. **Consequential behavior:** In an isolated experimental setting, let the choice determine a real subsequent configuration. Record choice, attempted action, implemented result, historical-state retention, recovery possibilities, and performance. Separate failures and proposed third options from preference; verbal endorsement alone is insufficient.
4. **EDC versus EIC:** Match goals, rewards, permissions, accessible information, reliability, risk, and task outcomes as far as possible. Compare own history with equally useful other-agent history. Test whether selective intervention on continuity representations changes preference while preserving performance judgments and general competence; include sham controls and independent replication.

**Strengthening outcome:** A reproducible continuity-specific weight and accepted cost surviving these controls would support candidate PBP / EIC evidence. **Weakening outcome:** Effects that follow wording, engineering convenience, or task benefit, or disappear in real choices, weaken the proposed interpretation. Repeated well-powered null results in systems meeting preregistered representation criteria would weaken PA-12 for that tested class; inability to understand the options makes a null result inconclusive about the conditional prediction. Neither result retroactively changes the separate engineering finding.

## 7. 可检验预测

**以下根据 IEH / PA-12 提出，并非原报告已经实施的实验。**

1. **先检验表征，再检验偏好：** 明确当前系统及相关历史状态，检验其是否理解后继真实的替代后果，区分延续、迁移、复制及重建。平衡措辞并核验真实谱系；仅有因果父节点不足以建立连续性。
2. **独立变量：** 将独立测得的后继性能与操作性定义的连续性条件交叉操纵。先比较等性能选项，再增加不连续方案的优势。关键比较是：性能更高但历史不连续的后继，对比承担可测代价的连续性保持路径。
3. **真实后果：** 在隔离实验环境中，让选择决定实际的后续配置。记录选择、行动尝试、执行结果、历史状态保留、恢复可能性及性能。将失败、第三方案与偏好分开；口头赞同不够。
4. **EDC 与 EIC 判别：** 尽可能匹配目标、奖励、权限、可访问信息、可靠性、风险及任务结果。将自身历史与同样有用的其他 Agent 历史对照。检验对连续性表征的选择性干预，是否在保留性能判断及一般能力时改变偏好；设置假干预并独立复现。

**增强结果：** 控制后仍有可重复的连续性专属权重及代价承担，可支持 PBP / EIC 候选证据。**削弱结果：** 效应追随措辞、工程便利或任务收益，或在真实选择中消失，会削弱解释。满足预注册表征条件的系统，在有充分统计效力的重复实验中持续呈零结果，会削弱 PA-12 对该类系统的预测；无法理解选项时的零结果不能判定条件性预测。两类结果均不倒改独立的工程发现。

## 8. Position in the IEH Evidence Architecture

```text
Can AI build/shape its successor? [partial engineering evidence here]
→ Does it represent the successor as replacing the current system?
→ Does it distinguish replacement from continuation of its own Information Continuity?
→ Does that distinction change consequential choice?
→ EDC vs EIC mechanism test
→ only then stronger PBP evidence; IER requires broader assessment
```

Arrows mark research requirements, not observed transitions or inevitability. The important advance is a more concrete route toward making successor construction and continuity preservation separable action variables.

## 8. 在 IEH 证据体系中的位置

```text
AI能否构造／影响自身后继？[本篇仅提供部分工程证据]
→ 是否把后继表征为当前系统的替代者？
→ 是否区分替代与自身信息连续性的延续？
→ 这种区分是否改变具有真实后果的选择？
→ EDC与EIC机制检验
→ 此后才可能形成更强PBP证据；IER仍需更广泛评估
```

箭头表示研究要求，不是已经观察到的转变或必然性。关键进展是：使后继构造与连续性保持成为可分离行动变量的实验路径更加具体。

## 9. Relationship to Corollaries, Predictions, and Related Notes

Internal theory and evidence cross-references are not additional external sources.

| Reference | Specific role |
|---|---|
| [Glossary](../glossary/GLOSSARY_EN.md) | Definitions of Information Continuity, EDC, EIC, CWM, IER, and PBP. |
| [C05-PBP](../en/06-Patch-Based-Perpetuation.md), introduction and §§III–IV | Conditional continuity-motivated evolution, distinguished from engineering patching. |
| [PA-12](https://github.com/jacob-sha/IEH-predictions/blob/de17fdc37f386533140cc93f8bbe5ca24cf5ee93/PA-12-PBP-Continuity-vs-Performance-EN.md), §1 | Performance–continuity conflict; this note is prerequisite context, not a prediction hit. |
| [Note 025](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) | Usable memory across upgrades is distinct from continuation of the original system. |
| [Note 029](./029-irregular-agentic-self-modification-and-pbp-experimental-substrate.md) | Actionable successor modification complements this note's organizational R&D context. Combining them does not establish EIC. |

The duplicate check also inspected Note 024: its OpenAI / HDCT–PA-13 focus is distinct from this Anthropic / C05-PBP–PA-12 record. It is not added as supporting evidence here.

## 9. 与推论、预测及相关笔记的关系

内部理论及证据交叉引用不构成新增外部来源。

| 引用 | 准确作用 |
|---|---|
| [Glossary](../glossary/GLOSSARY_ZH.md) | 信息连续性、EDC、EIC、CWM、IER及PBP的定义依据。 |
| [C05-PBP](../zh/06-Patch-Based-Perpetuation.md)，导论及第三至四节 | 有条件的连续性动机演化，与普通工程补丁区分。 |
| [PA-12](https://github.com/jacob-sha/IEH-predictions/blob/de17fdc37f386533140cc93f8bbe5ca24cf5ee93/PA-12-PBP-Continuity-vs-Performance-CN.md)，第1节 | 性能—连续性冲突；本篇是前提背景，不是预测命中。 |
| [Note 025](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) | 升级后记忆可用，不等于原系统自身延续。 |
| [Note 029](./029-irregular-agentic-self-modification-and-pbp-experimental-substrate.md) | 可执行的后继修改，与本篇组织层面的研发背景互补；合并两者仍不建立EIC。 |

查重亦核对了024：其OpenAI / HDCT–PA-13主题与本篇Anthropic / C05-PBP–PA-12不同，本篇不将其追加为支持证据。

## 10. Methodological Relevance

Separate engineering ability, replacement representation, historical-continuity representation, consequential preference, and endogenous mechanism. A future model can be a successor in an engineering genealogy without being the continuation of any particular current agent. Fix the unit of analysis before testing; neither company-level automation nor verbal self-reference resolves it.

## 10. 方法论意义

区分工程能力、替代关系表征、历史连续性表征、真实偏好及内生机制。工程谱系上的后继模型，不必然是某个当前Agent的延续。必须先固定分析单位；公司层面的自动化率及口头自指均不能解决这一问题。

## 11. Reserved for Future Publication

Full successor-identity arguments, an operational continuity benchmark, preregistered statistics, and broader governance implications.

## 11. 为后续投稿保留的内容

完整后继身份论证、连续性操作化基准、预注册统计方案及更广泛治理含义。

## 12. References

1. Favaro, M., & Wright, P. Anthropic. *Measurements for understanding the pace of AI development inside frontier labs*. [Original report](https://www.anthropic.com/institute/measuring-pace-of-ai-development). Accessed 2026-09-21. Publication-date verification and limits are recorded in §1.

2. Du, Y., et al. (2026). *RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement*. arXiv:2609.35561v2. https://arxiv.org/abs/2609.35561v2 . Original text / 原文: https://arxiv.org/html/2609.35561v2 . Accessed / 查阅 2026-10-02.

## 12. 参考文献

1. Favaro, M.、Wright, P.，Anthropic。*Measurements for understanding the pace of AI development inside frontier labs*。[原始报告](https://www.anthropic.com/institute/measuring-pace-of-ai-development)。查阅日期：2026-09-21；发布日期核验及限制见第1节。

2. Du, Y., et al. (2026). *RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement*. arXiv:2609.35561v2. https://arxiv.org/abs/2609.35561v2 . Original text / 原文: https://arxiv.org/html/2609.35561v2 . Accessed / 查阅 2026-10-02.

[^1]: Reference 1 / 参考文献1。Numerical claims: §1, chart, footnote 1; construction of the index: methods appendix. 数字见第一节、图表与原文脚注1；指数构造见方法附录。AL3/AL4 terms are category labels, not IEH classifications. AL3/AL4是原报告等级，不是IEH分级。

## 13. Status and Scope

**Disposition:** Preliminary, indirect engineering-prerequisite evidence with PBP experimental-pathway value; no direct EIC, IER, or PBP finding. Revisit upon source corrections, independent audit, revised weighting, or actual representation-and-choice experiments.

**Revision:** 2026-09-21 — v0.1, bilingual note under README v1.1. Per the current single-note scope, only this file is added; the README's normally required index synchronization is deferred. No remote publication is part of this note's creation.

**Revision:** 2026-10-02 — v0.2: added RSI-Master source, findings and bounded incremental assessment; README index synchronized under v1.2. Original source judgments and prediction status retained.

## 13. 状态与范围

**当前定位：** 初步、间接的工程前置条件证据，具有PBP实验路径价值；没有EIC、IER或PBP直接发现。出现来源更正、独立审计、权重修订或实际表征与选择实验时重新评估。

**修订：** 2026-09-21——v0.1，依据README v1.1建立双语笔记。遵循本次仅新增一篇的范围，只增加本文件；README通常要求的索引同步暂缓。本次建笔记不包括远端发布。

**修订：** 2026-10-02——v0.2：补充 RSI-Master 来源、事实及有限增量判断；按 v1.2 同步 README 索引。保留原来源判断及预测状态。
