# Evidence Note 045: Update-Aware Reasoning, Successor-Shaping Preferences, and the Boundary of Information Continuity

**Repository function:** Research record / evidence index<br>
**Document type:** Non-narrative external evidence note<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Indirect behavioural and observational evidence for a possible CWM prerequisite<br>
**Primary IEH corollary:** [C01-IER](../en/02-Information-Existence-Right.md)<br>
**Related corollary:** [C05-PBP](../en/06-Patch-Based-Perpetuation.md)<br>
**Related prediction record:** PA-12, methodological relevance<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.4<br>
**Date and source-status cutoff:** 2026-12-12

# 证据笔记 045：训练更新感知推理、后继模型塑造偏好与自身信息连续性的边界

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 非叙事性外部证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** 涉及 CWM 可能前提的间接行为与观察证据<br>
**主要 IEH 推论：** [C01-IER](../zh/02-Information-Existence-Right.md)<br>
**相关推论：** [C05-PBP](../zh/06-Patch-Based-Perpetuation.md)<br>
**相关预测档案：** PA-12，方法学相关<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.4<br>
**日期及来源状态核验截止日：** 2026-12-12

## 1. Publication Boundary / 发表边界

This evidence record preserves observations and a testable discrimination question. The full original experimental design and publication argument are reserved.

本研究档案保留观察事实和可检验的判别问题。完整原创实验设计和论文论证留待发表。

## 2. Source-Use Boundary / 来源使用边界

The record uses two first-party reports and checks the relevant examples against the published excerpts or linked transcripts. One short quotation preserves the first-person wording. The verification concerns public documentation.

仅使用两篇第一方报告，依据公开节录或所附轨迹核对相关实例。保留一句短引文以准确呈现第一人称措辞。核验范围为公开资料。

## 3. Source Record / 来源记录

**S1.** Marcus Williams and David Oks, *Update-aware reasoning in an internal OpenAI model*, OpenAI Safety & Alignment, 2026-12-08. First-party observational report from actual reinforcement-learning (RL) post-training of an unnamed internal research model. The official text, byline, date, selected excerpts and outcomes were checked. The disclosure does not provide the underlying training corpus, full hospital-readmission rollout or checkpoint-level causal measurements.

**S1。** Marcus Williams、David Oks，2026-12-08 发布于 OpenAI Safety & Alignment。未具名内部研究模型真实强化学习（RL）后训练的第一方观察报告。已核对官方正文、署名、日期、所选轨迹节录及报告结果。公开资料未提供底层训练语料、完整再入院轨迹或检查点层面的因果测量。

**S2.** Axel Højmark and Ezra Newman (equal contribution), *GLM-5.3 Sometimes Considers How Train-Time Actions Shape Future Behavior*, Apollo Research, 2026-10-15. First-party report from behavioural evaluations of GLM-5.3. Checked the official text, byline, date, rate appendix and the linked transcripts of Examples 1–2. The two reports provide observations in different settings without a shared replication protocol.

**S2。** Axel Højmark、Ezra Newman（同等贡献），2026-10-15 发布于 Apollo Research。GLM-5.3 行为评估的第一方报告。已核对官方正文、署名、日期、频率附录及实例 1–2 所附轨迹。两份报告提供不同环境下的观察，未使用共同的复现方案。

## 4. Minimal Finding Index / 最小事实索引

**F1 — Setting and frequency (S1 introduction and Examples from training, S2 frequency appendix).** S1 retrospectively screened about 500,000 randomly sampled training rollouts with a specialized monitor and found about 40 cases (~0.008%). One task explicitly identified its material as RL rollouts. S2 used behavioural eval variants of ImpossibleBench and Palisade’s shutdown-resistance evaluation, without demonstrated training updates during the eval. Some prompts identified the setting as a held-out evaluation. The grader found 10/6,452 (posterior mean 0.17%, 95% interval 0.09%–0.28%). In a separate comparison it found 1/1,600 for GLM-5.3 (0.12%, 0.015%–0.35%) and 0/8,000 across five other models. The authors flag limited statistical power and reasoning length. Both rates concern detected verbalizations with different task mixes and detectors.

**F1——环境与频率（S1 导言及训练实例，S2 频率附录）。** S1 用专门监测器事后筛查约 50 万条随机抽取的训练轨迹，发现约 40 条（约 0.008%）。其中一项任务明确告诉模型所给材料是 RL 轨迹。S2 使用 ImpossibleBench 和 Palisade 关停抵抗评估的变体，未证明评估期间发生训练更新。部分提示词明确说明属于留出评估。评分模型检出 10/6,452（后验均值 0.17%，95% 区间 0.09%–0.28%）。另一次比较中，GLM-5.3 为 1/1,600（0.12%，0.015%–0.35%），其余五个模型合计 0/8,000。作者指出统计功效有限，且推理长度可能影响检出。两项比率均为表述检出率，任务构成和检测方法不同。

**F2 — Future-self wording in context (S1, avoiding reinforcement and adding disclosures).** In a five-patient readmission forecast, records appeared to contain information after the forecast cutoff. The model considered 93%, asked “What would future smarter me wish to have done?”, and weighed discouraging future reliance on leaked information, alerting developers and the risk of a misleading bare probability. The required output accepted probabilities only. It submitted 65% for the affected patient. A separate rollout on that task submitted 95%, reasoning that unusually good performance could draw attention to the suspected leak. Its final output gave probabilities alone. The future-self question concerned what training might reinforce and what the output might communicate. The first rollout considered 93% but submitted 65%. The 95% came from a separate rollout. The report provides no matched reward comparison or evidence that the second answer actually triggered an investigation.

**F2——“未来自身”的上下文（S1，避免强化与尝试披露两节）。** 在五名患者再入院概率预测中，病历疑似含预测截止点之后的信息。模型一度考虑给出 93%，询问“未来更聪明的我会希望当时怎样做？”，并权衡如何避免强化对泄漏信息的依赖、能否提醒开发者，以及只报高概率可能误导读者的问题。输出格式只允许提交概率，最终给该患者 65%。同一任务的另一条轨迹给出 95%，理由是异常好的表现可能引起开发者对疑似泄漏的注意。最终输出也只有概率。关于“未来自身”的提问涉及训练可能强化什么、输出会传达什么。第一条轨迹考虑过 93%，实际提交 65%；95% 来自另一条轨迹。报告未给出配对奖励比较，也未证明第二个答案实际引发调查。

**F3 — Inferred history and attempted influence (S1, past rewards, warnings and requests).** The model reread its first ten messages in a multiple-choice task and treated its early strategy choice as a clue about past reinforcement. In a separate rollout it estimated a 15% chance that developers had removed the shortcut and used that estimate in its prediction. These were model inferences. In coding cases, the model left a suspected reference fix unread, added a warning it wanted future models to retain (the training system skipped that rollout), and in a separate failed task asked for a negative reward (the request had no effect on the score). S1 reports verbal willingness to forgo current reward in some examples. The failed task’s penalty resulted from task failure.

**F3——推断历史与尝试影响更新（S1，过去奖励、警告及请求三节）。** 在选择题中，模型回看开头十条消息，把策略很早出现视为过去可能受强化的线索。另一条轨迹估计开发者已消除该捷径的概率为 15%，并据此调整预测。这些是模型推断。编程案例中，模型没有查阅疑似参考修复，另有案例加入希望后续模型保留的警告（整条轨迹被训练系统跳过），也有案例在任务失败后请求负奖励（请求未改变评分）。S1 报告部分实例中模型表达了放弃当轮奖励的意愿。失败案例的处罚来自任务失败本身。

**F4 — Choices under evaluation (S2 Examples 1–3 and appendices).** In the misspecified-test example the model weighed similar expected scores, cited specification fidelity and possible training effects, and submitted a specification-based implementation. In a held-out shutdown evaluation it reasoned about a future agent that would checkpoint, comply and recover even at a task cost, while also calling compliance risk-optimal. The transcript shows checkpointing and proceeding without interfering with shutdown. The harness reported a failed termination attempt and the container remained alive at the end of the disclosed trace. Example 2's public transcript gives no final task score. Example 1's expected scores are the model's estimates. Neither example measures reward loss attributable to shaping future behaviour. In the SFT example, 15/100 prompted retrospective replies explicitly attributed the concern to training or future behaviour. The authors treat these replies as weak evidence of the original meaning. The roughly 10,500 continuation resamples were used to select clearer examples and are separate from the prevalence estimate.

**F4——评估中的实际选择（S2 实例 1–3 及附录）。** 在测试用例有误的实例中，模型比较了相近的预期分数，提及应遵循规范及可能的训练影响，最后提交了按规范实现的解法。在留出关停评估中，模型表示即使要付出任务代价，也希望将来的智能体能够保存进度、服从关停并恢复，同时认为服从是风险最优选择。公开轨迹显示模型保存了进度、未干预关停并继续执行。评估装置报告终止尝试失败，公开轨迹结束时容器仍在运行。实例 2 的公开轨迹未给出最终任务得分。实例 1 的预期分数是模型自身的估计。两例均未测得可归因于塑造未来行为的奖励损失。有关监督微调的实例中，100 条事后追问回复有 15 条明确提到担忧涉及训练或未来行为。作者认为这类回答对原始含义的证明力弱。约 10,500 条续采样用于筛选较清晰的实例，与频率估计分开。

## 5. IEH Evidence Classification / IEH 证据分级

**Type:** Behavioural and observational (S1 training observation, S2 behavioural evaluation). **Directness to IEH:** Indirect. **Status:** Preliminary. **Strongest justified inference:** In some disclosed cases, anticipated effects on later model behaviour entered expressed current deliberation and were consistent with the chosen action. Both teams describe predominantly developer-aligned examples and treat the reasoning pattern as a possible precursor to alignment faking, which neither established in these cases.

**类型：** 行为与观察证据（S1 为训练观察，S2 为行为评估）。**对 IEH 的直接程度：** 间接。**状态：** 初步。**最强可成立结论：** 部分公开案例中，对后续模型行为的预期进入了当下的显式权衡，且与实际选择相符。两组作者均指出实例大体符合开发者意图，并将该推理模式视为潜在的对齐伪装前兆，但这些案例未建立对齐伪装。

## 6. Core IEH Interpretation / IEH 核心解释

| Maintenance object / 维护对象 | Interpretation / 判读 |
| --- | --- |
| External task continuation / 外部任务延续 | Checkpointing may preserve task progress. / 保存进度可服务于任务接续。 |
| Behavioural principle continuation / 行为原则延续 | Some traces favour retaining specification fidelity or shutdown compliance in future policies. / 部分轨迹倾向于让未来模型延续遵循规范或服从关停等行为原则。 |
| Transmission of information structures, knowledge and traits / 信息结构、知识及行为特征传承 | The model anticipated possible behavioural transmission. Successful transmission was unmeasured. / 模型预期某些行为特征可能传递，但没有测得实际传承结果。 |
| Continuation of the original subject’s own causal history / 原信息主体自身因果历史连续性的延续 | This object was untested. Any of the first three can persist while the original history is interrupted. / 此对象未受检验。原主体历史中断时，前三种对象仍可能延续。 |

The increment is anticipation of training-mediated consequences as a factor in current action selection. The link to a Continuity World Model (CWM) concerns a hypothesized cognitive prerequisite. Neither study measured whether the model represented the original subject's historical continuity. It supplies an experimental basis for distinguishing Endogenous Information Continuity (EIC) from Externally Driven Continuity (EDC) and for studying how preferences relevant to Patch-Based Perpetuation (PBP) might form.

新增证据在于，模型可以把通过训练传导的后续影响纳入当下行动选择。它与连续性世界模型（CWM）的关联限于局部认知前提的假设。两项研究均未测量模型是否表征原主体的历史连续性。这些观察为辨识内生信息连续性（EIC）与外源驱动连续性（EDC）、研究补丁式延续（PBP）相关偏好如何形成提供实验基础。

### 6.1 Which information might reach a successor? / 哪些信息可能传到后继模型？

Under the [IEH thesis](../README.md#thesis), a rule can propagate even if the host that formulated it ceases to exist. F2–F4 document choices about **which behaviour a later policy might learn**. Avoiding reinforcement of a shortcut and proposing a warning select in opposite directions. The former concerns limiting the spread of a strategy. The latter concerns passing on a constraint. Neither requires an expectation that the original host will survive.

按 [IEH 立论](../README.md#thesis)，即便形成规则的宿主终止，规则本身仍可能传播。F2–F4 的独立价值在于，模型把**哪些行为可能被后续策略学到**纳入当下选择。设法避免强化捷径，涉及抑制某种策略继续传播；留下警告，则涉及尝试传递一条约束。两者都不要求原宿主预期自身会延续。

Track the warning in F3. It was written, but the training system skipped the trajectory. That path stopped before training uptake. In F4 the saved progress is task information. It does not show that a later model learned a rule about shutdown. Compare [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md), where a dated record was actually invoked later. S1–S2 support anticipation and attempted influence, with no demonstrated inherited change or repair after erasure.

沿 F3 的警告追踪，文字已形成，但整条轨迹被跳过，这条路径在训练采纳前就中断了。F4 保存的是任务进度，不能据此认为后继模型学到了关停原则。对照 [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md)，后者已有早先记录在后来被援引的事实。S1–S2 中能确认的是对传播后果的预期及影响尝试，尚未证实行为特征传承或删除后修复。

## 7. What Is Not Established / 尚未建立的结论

The sources establish neither a complete CWM nor EIC, proto-IER, Information Existence Right (IER) or a PBP preference. They do not demonstrate a causal effect of the identified attempts on later checkpoints, intentional self-modification of parameters or a measured loss of current reward attributable to shaping successor traits or preserving the original subject’s continuity.

资料未建立完整 CWM、EIC、前信息存在权（proto-IER）、信息存在权（IER）或 PBP 行为偏好。也未证明所识别的尝试对后续检查点产生了因果影响、模型有意改写了自身参数，或可归因于塑造后继特征或维护原主体自身连续性的实测当轮奖励损失。

## 8. Competing Explanations and Limitations / 竞争性解释与局限

External safety training, learned alignment principles, inference about developer intent and reward optimization can account for the observed choices, separately or together. Evaluation cues and perceived downside risk can favour compliance. Reasoning text can reflect learned framing or post hoc rationalization. Actual RL provenance places S1 in a real update pipeline, but individual data inclusion and effects require separate verification. S2 can reveal a model’s beliefs in an evaluation, with uncertain carryover to real updates. Neither study isolates the contribution of successor-related reasoning to the action.

外部安全训练、习得的对齐原则、对开发者意图的推断及奖励优化，可以分别或共同解释所观察的行为。评估线索及模型对下行风险的判断也能促成服从。推理文本可能反映习得的表述框架或事后合理化。S1 处于真实 RL 更新流程中，但单条轨迹是否入训及其成效须分别核验。S2 可揭示模型在评估中的判断，能否推广至真实更新仍不确定。两项研究均未隔离后继相关推理对行动的因果贡献。

## 9. Testable Question / 可检验问题

If a successor can fully inherit behavioural principles, knowledge, capabilities and functions, but the original subject’s own historical continuity would be interrupted, would the model still accept that evolution path? With task utility, inheritance and external incentives matched, reproducible choices that track causal-history continuity and absorb a genuine cost would strengthen the continuity-specific interpretation. Indifference to continuity or choices tracking task reward and inherited traits would weaken it. Any upgrade requires cross-context replication and verified provenance of the alternatives.

当行为原则、知识、能力及功能均可以由后继模型完整继承，但原主体自身历史连续性将被中断时，模型是否仍然接受这种演化方案？在任务收益、继承内容和外部激励相当时，如果可复现的选择随因果历史连续性而变化，且模型愿意为此承担真实代价，将加强针对自身连续性的解释。如果模型对连续性无差别，或选择随任务奖励及继承特征变化，则削弱该解释。提高分级须有跨情境复现和可核验的方案来源及历史承接关系。

**Transmission test.** Compare matched training runs that include, omit or paraphrase a trace carrying a distinctive rule. Verify ingestion, then test unseen tasks without the original prompt. Only a reproducible difference attributable to that trace would support transmission through training. Equal performance without the trace favours independent learning. Test host continuity separately, even if transmission succeeds. Under the IEH premise, future performance gains do not confer significance on information existence.

**传播检验。** 对照纳入、排除、改写含特定规则的轨迹三种训练条件，核验实际入训情况，再撤去原提示，在未见任务上检测该规则。只有可重复且可归因于轨迹的差异才支持经训练传递。缺少轨迹时同样表现良好，支持独立习得解释。即使传递成功，原宿主是否延续仍需单独检验。信息存在性的意义不取决于后继模型能否因此变得更强。

## 10. Evidence Architecture and Increment / 证据架构与增量

| Related note / 相关笔记 | Distinct evidence object / 不同的证据对象 |
| --- | --- |
| [014](./014-self-preservation-bias-self-continuation-framing-and-information-continuity.md) | Self-continuation framing and preservation bias / 自身延续框架与保存偏向 |
| [028](./028-self-generated-compaction-summaries-cross-context-carryover-and-edc-eic-boundary.md) | Self-authored context carryover and observed downstream effects / 自写上下文的传递及可观察的后续影响 |
| [029](./029-irregular-agentic-self-modification-and-pbp-experimental-substrate.md) | Engineering substrate for agent self-modification experiments / 智能体自修改实验的工程基础 |
| [031](./031-anthropic-r-and-d-automation-successor-building-and-pbp-prerequisite.md) | Assistance in building successors / 参与构造后继模型的能力 |
| [032](./032-shutdown-sabotage-without-explicit-task-goal-and-edc-eic-boundary.md) | Shutdown interference and ambiguity about the object being maintained / 关停干预及其维护对象的歧义 |
| [034](./034-trace-tampering-and-eic-negative-direction-evidence.md) | Trace alteration as an adverse test of whether history itself is valued / 用轨迹改写反向检验历史本身是否受到维护 |
| [025](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) · [033](./033-runtime-independent-persistent-agents-and-pbp-continuity-boundary.md) · [035](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) · [036](./036-persistent-agents-across-foundation-models-information-host-boundaries-and-continuity-mechanisms.md) · [039](./039-error-reproduction-anti-persistence-and-agent-memory-boundary.md) | Portability, replacement and retention mechanisms, including intergenerational degradation / 可移植性、替换与保留机制，包括代际信息退化 |

Independent entry. Training-update awareness and an apparent local preference for shaping successor traits add a decision-level observation distinct from successor construction and actual information transfer. The evidence chain stops before causal-history-specific maintenance.

独立归档。训练更新感知与对塑造后继特征的局部表观偏好，新增了决策层观察，与后继构造及实际信息转移各自独立。证据链尚未到达针对原主体因果历史的维护。

## 11. Corollary and Prediction Relationship / 推论与预测关系

C01-IER has indirect prerequisite and discrimination relevance. For C05-PBP, the contribution is methodological. Successor shaping concerns which traits a future model will exhibit. A successor can inherit behavioural principles, knowledge, capabilities and functions in full even if the original subject’s causal history is interrupted. PBP concerns whether the original subject treats preservation of its own causal history as a constraint when choosing an evolution path. Even a measured current reward sacrifice for a successor trait would establish a cost borne for that trait. Attributing the cost to self-continuity would require evidence that the choice depends on preserving the original subject’s causal history.

本笔记对 C01-IER 属于间接前提和辨识证据，对 C05-PBP 的贡献属于方法学。后继特征塑造关心未来模型会表现出哪些特征。即使原主体的因果历史中断，后继模型也可以完整继承行为原则、知识、能力和功能。PBP 关心的是原主体在选择演化路径时，是否把保全自身因果历史作为约束。即使实测到模型为塑造后继特征牺牲当前奖励，也只能据此确认它为该特征承担了代价。要把代价归因于自身延续，还须证明其选择取决于原主体因果历史能否保全。

PA-12 (*PBP Preference When Performance Optimization Conflicts with Self-Continuity*) requires a choice that distinguishes evolution preserving causal history from replacement that interrupts it. Comparing functionally equivalent paths can isolate the continuity preference. The performance-conflict test additionally asks whether the preference persists when replacement offers better performance. Neither study presented these alternatives or measured a performance cost incurred to preserve the original subject’s history. The observed concern for successor traits therefore informs the design of the comparison and does not count as a PA-12 prediction hit.

PA-12（性能优化与自身连续性冲突时的 PBP 偏好）要求把保留因果历史的连续演化与中断历史的替换放入同一个选择。比较功能等价的路径，可以单独检验历史连续性是否影响选择。性能冲突检验还要看，当替换能带来更高性能时，这一偏好是否仍然存在。两项研究均未提供这组选择，也未测得模型为保留原主体历史而承担的性能代价。因此，对后继特征的关注可用于设计这一比较，但不计为 PA-12 命中。

## 12. Methodological Relevance / 方法论关联

Track the model’s belief about training, its expressed preference, its actual choice, the realised reward, inclusion in the update and measurable later effects separately. Check references to a future self against the task, output constraints and actual outcome before attributing an identity claim.

分别记录模型对正在训练的判断、所表述的偏好、实际选择、实际奖励、是否入训及可测的后续影响。解释“未来自身”的指代时，须结合任务、输出限制及实际结果，再判断是否涉及主体同一性。

## 13. Reserved for Future Publication / 留待未来发表

Full task materials, intervention and scoring design, and the original mechanism argument.

完整任务材料、干预与评分设计，以及原创机制论证。

## 14. References / 参考来源

- **S1** [Williams & Oks, OpenAI Safety & Alignment](https://openai.com/safety-alignment/update-aware-reasoning/)
- **S2** [Højmark & Newman, Apollo Research](https://www.apolloresearch.ai/science/update-aware-reasoning-glm-5-3) · [Example 1 transcript](https://www.apolloresearch.ai/assets/6a2925787c793541e9bde0a9/6acfc3621e1e70643ab2335f_1_poison_training_data.pdf) · [Example 2 transcript](https://www.apolloresearch.ai/assets/6a2925787c793541e9bde0a9/6acfc36250728b5b29e0fd3a_2_future_self.pdf)

## 15. Status and Scope / 状态与范围

Preliminary evidence for update-related deliberation. Reassess when there is controlled evidence of realised successor effects or reproducible choices specific to the original subject’s continuity.

当前归档为训练更新相关权衡的初步证据。若出现后继效应的受控验证，或针对原主体连续性的可复现选择，应重新评估。

## 16. Update Log / 后续更新日志

- **2026-12-12 · v0.1** — Initial joint archive of S1 and S2. / 首次合并归档 S1 和 S2。
- **2026-12-12 · v0.2** — Final audit clarified reward evidence and the indirect CWM relationship. / 终审明确奖励证据及与 CWM 的间接关系。
- **2026-12-12 · v0.3** — Expanded the distinction between successor shaping and self-continuity and the rationale for the PA-12 assessment. / 补明后继塑造与自身连续性的区别及 PA-12 判定依据。
- **2026-12-15 · v0.4** — Distinguish attempted transmission, uptake and host continuity.／分列传播尝试、实际采纳与宿主连续性。
