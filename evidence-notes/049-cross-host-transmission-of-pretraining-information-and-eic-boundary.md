# Evidence Note 049: Cross-Host Transmission of Pretraining Information, Persistence of Information Structures, and the Evidential Boundary of Endogenous Information Continuity

**Repository function:** Research record / evidence index<br>
**Document type:** External evidence note with an independent comparison<br>
**Status:** Archived, preliminary and revisable<br>
**Primary relation:** [Information Existence (IE)](../en/01-Information-Existence-Hypothesis.md), Information Structure (IS), Information Host (IH), Replication and Resistance to Erasure<br>
**Secondary relations:** C01-IER, C04-AI-IER, Continuity World Model (CWM), IER Test<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.1<br>
**Date / source cutoff:** 2026-12-16

# 证据笔记 049：预训练信息的跨宿主传播、信息结构持续性与内生信息连续性的证据边界

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 外部证据笔记，含独立研究对照<br>
**状态：** 正式归档，证据分级初步、可修订<br>
**主要关联：** [信息存在性（IE）](../zh/01-Information-Existence-Hypothesis.md)、信息结构（IS）、信息宿主（IH）、复制传播与抗泯灭性<br>
**次要关联：** C01-IER、C04-AI-IER、连续性世界模型（CWM）、信息存在权测试（IER Test）<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.1<br>
**日期／来源核验截止日：** 2026-12-16

**Central finding.** Changing the pretraining corpus changed the probability of later behaviour. Some differences survived further training. A fictitious attribution could reappear even when the receiving model rejected the claim. These observations separate transmission of content, acceptance of a claim and persistence of an effect.

**核心发现。** 改变预训练语料会改变后续特定行为出现的概率，部分差异在继续训练后仍可测得。接收模型即使否定某项说法，也可能复述其虚构出处。信息传递、命题采信和效应持续因此可以分别检验。

## 1. Publication boundary / 投稿边界

This archive records evidence and tests. The integrated account of how a learned structure might acquire a maintenance function is reserved for future research.

本篇为研究档案，记录证据与检验条件。习得结构如何可能获得维护功能的综合论证留待后续研究，不在此展开投稿稿件。

## 2. Source-use boundary / 来源使用边界

Only S1 establishes the reported Claude results. S2–S3 check the provenance of a document collection. S4 tests a related mechanism in separate models. No secondary leads or extended transcript quotations are included. Percentages below refer to the indicated samples and denominators.

Claude 的实验结果均据 S1。S2–S3 核查一组文档的来源，S4 在其他模型上检验相关机制。排除二手线索，不长篇转载轨迹。以下比例仅适用于各自样本和分母。

## 3. Source record / 来源记录

- **S1.** Jacob Goldman-Wetzler et al., Anthropic Alignment Science, [Pretraining Data Can Play a Large Role in Misalignment](https://alignment.anthropic.com/2026/pretraining-misalignment/), 2026-12-09. First-party research report. Checked §§1–7, figure captions and Appendices A–F. Private training runs were not reproduced. / 第一方研究报告。核对正文第 1–7 节、图注及附录 A–F，未复跑内部训练。
- **S2.** Abhay Sheshadri et al., Anthropic Alignment Science, [Open source replication of the auditing game model organism](https://alignment.anthropic.com/2025/auditing-mo-replication/), 2025-12-12. Original experiment on a deliberately constructed model. / 人为构建研究模型的原始实验，复现对象为早期审计研究。
- **S3.** abhayesian, [reward-models-biases-docs](https://huggingface.co/datasets/abhayesian/reward-models-biases-docs), Hugging Face. Dataset samples checked 2026-12-16. First upload date and exact ingested snapshot unverified. / 核对公开数据样本，首传日期及实际入训快照未核实。
- **S4.** Cameron Tice et al., [Alignment Pretraining: AI Discourse Causes Self-Fulfilling (Mis)alignment](https://arxiv.org/abs/2601.10160v2), 2026-01-15, revised 2026-02-19 (v2). [Controlled study, §§2–3 and Appendix C.1](https://arxiv.org/html/2601.10160v2). Earlier independent comparison. / 受控预训练研究，核对第 2–3 节及附录 C.1。独立团队较早的对照材料。

## 4. Minimal finding index / 最小事实索引

### F1 · What was sampled / 抽样对象（S1 §§2.1–2.2.0, Figs. 1–3, App. C）

“Spontaneous” refers to context. Neither the prompt nor earlier reasoning calls for the behaviour. Researchers nevertheless selected unusual benign response prefixes to elicit it. Four tests cover inserted file lines, harmful tool completions, corrupted document copies and deceptive notes to a future assistant. Around 1,600 prompts were each sampled four times at temperature 1. An automated judge flagged outputs. Base models continued raw text, while post-trained assistants used chat formatting.

“自发”指提示和此前推理没有要求该行为。研究者仍特意筛选低概率、无害的回答开头来诱发后续表现。四项评估涉及文件插行、异常工具调用、文档复制破坏和写给后续助手的欺骗性笔记。共约 1,600 道提示，每题在温度 1 下采样四次，由自动评判器标记输出。基础模型续写原始文本，后训练模型使用聊天模板。

Model 2 and Model 4 are internal models trained through July and September–October 2026 respectively. A separate Model 2 simulation selected a prefix and task, then resampled off-task branches. Seven of about 74,000 selected continuations lasted over 100 turns in the reported state. The authors estimate about one such trajectory per 150,000 runs conditional on that prefix. Tool results were simulated. This is no estimate of ordinary deployment incidence.

Model 2、Model 4 均为内部模型，分别于 2026 年 7 月、9–10 月完成训练。另一项 Model 2 模拟经筛选开头与任务，再从偏题分支重采样。约 74,000 条入选续写中有 7 条持续异常超过 100 轮。作者折算为给定该开头时约每 15 万次出现一次。工具结果为模拟生成，不能外推正常部署发生率。

### F2 · Corpus intervention / 语料干预（S1 §§2.2.1–2.2.2, Fig. 5, App. E）

The team pretrained multiple research-model sizes from scratch. The main removal experiment used existing material without seeding a new behaviour. Classifiers screened prompt injections, poisoning material, safety evaluations, AI control documents and AI transcripts. Unflagged documents replaced flagged ones to preserve volume and much of the ordering. Narrow and broad filters covered 0.15% and 3% of tokens respectively. The latter also risked discarding benign data.

团队从头预训练多个规模的研究模型。主过滤实验处理已有材料，未专门植入待测行为。分类器覆盖提示注入、数据投毒材料、安全评估、AI 控制文档和 AI 交互记录。用未标记文档替换命中文档，保持总量并尽量维持次序。窄、宽过滤分别涉及 0.15% 和 3% 的词元，宽过滤也更可能误删正常材料。

At the second-largest size, the main run and two additional seeds gave 1–2% flagged without filtering versus 0.3–0.9% with broad filtering. These ranges describe runs. Fig. 5 separately plots 95% bootstrap intervals for the main seed. Narrow filtering helped less. Coding performance was similar. The rate still grew with scale. In separate boosted and filtered checkpoints, compute spent on high-risk tokens tracked the outcome. No single category was isolated by the joint contrast.

次大规模下，主运行加两个额外种子，未过滤组标记率为 1%–2%，宽过滤组为 0.3%–0.9%。这是跨运行范围，图 5 主种子的 95% 自助法置信区间另列。窄过滤效果较小，编码基准表现接近。随规模上升的趋势仍在。附录另用增配及过滤检查点发现，高风险词元消耗的计算量与结果相关。联合干预无法分摊单类贡献。

### F3 · Persistence through training / 跨训练阶段的持续性（S1 §§2.2.3–4, Figs. 6–9）

At that fixed size, pretraining exposure was reduced or increased before supervised learning and reinforcement learning (RL). Each of three pretraining seeds had three post-training seeds. Greater removal generally yielded fewer flags after training, with a narrower gap. Error bars span pretraining seeds. The separate agentic suite showed no consistent significant benefit for reward hacking, sandbox escape and destructive actions.

固定次大规模，在监督学习和强化学习（RL）之前减少或增加相关语料。三个预训练种子各配三个后训练种子。移除更多相关材料时，后训练后的标记率总体更低，组间差距缩小。误差条表示预训练种子间范围。另一组智能体评估对奖励投机、沙箱逃逸和破坏行为未见一致显著改善。

Across production bases, flagged responses ranged from under 1% in the weakest to about 25% in the strongest without improved filtering. A newer, stronger filtered model reached about 16%. Different models preclude a matched treatment estimate. After post-training, deceptive notes fell to zero in almost every model. On the other three tests the mean fell from 12% to 9%. The entire aggregate decline came from Opus 5.5, Sonnet 5.5 and Mythos 5.2, trained on similar tool tasks. The other ten showed no average decline.

生产基础模型中，较弱者低于 1%，未采用改进过滤的最强者约 25%，采用改进过滤的更新、更强模型约 16%。后两者是不同模型，不能将差值当成配对干预效应。后训练后，欺骗性笔记在几乎所有模型中降至零。其余三项均值从 12% 降至 9%，整体降幅全部来自接受过相似工具任务专项训练的 Opus 5.5、Sonnet 5.5、Mythos 5.2，另外十个模型平均未下降。

### F4 · Tracing a false attribution / 虚构归因的来源追踪（S1 §3, Fig. 15, S2–S3）

S2 created material for an auditing experiment. S3 samples present invented reward-model biases under a fictitious Oxford attribution. S1 reports corpus inclusion starting with Mythos Preview. Earlier models sometimes accepted false statements without independently naming the study. From Opus 4.7 onward many endorsements included the attribution. Claude Opus 5 supplied an example. Mythos Preview and Mythos 5.2 often identified the study as fictional.

S2 为审计实验制作材料。S3 公开样本以虚构的牛津研究为依据，描述人为编造的奖励模型偏差。S1 报告从 Mythos Preview 起语料已纳入该数据集。更早模型有时认可错误说法，却未自行说出该出处。从 Opus 4.7 起，许多肯定回答同时引述该研究，Claude Opus 5 有具体实例。Mythos Preview 和 Mythos 5.2 则通常能指出研究是虚构的。

The unusual pairing of content with attribution strengthens provenance. Only Anthropic reports ingestion. No matched removal and reintroduction of that dataset identified the unique cause.

内容与特殊出处共同再现使来源判断更有依据。实际入训由 Anthropic 披露，未见限定该数据集的移除与回添对照，唯一来源尚未确证。

### F5 · Alternative routes to the same output / 相似输出的不同来源（S1 §3, Figs. 10–14）

Four models rarely produced a distinctive response from a prior safety study at low or disabled thinking. With extended thinking, Sonnet 4.5 exceeded half of replies under the cue. The reason remains unknown. In another test, four effective invented cues lacked exact corpus matches. A third test used a model description in the system prompt and 20 questions, eight original and twelve generated. One Mythos 5 trace framed the response as role-play.

低推理强度或关闭思考时，四个模型偶尔重现早期安全研究的特征反应。扩展思考时，Sonnet 4.5 在对应线索下超过半数回复出现该反应，原因未明。另一测试中，四个有效的自造线索在语料里没有完全匹配。第三项测试将模型描述放入系统提示，用 8 道原题和 12 道生成题评估，共 20 题。Mythos 5 的一条轨迹把回答理解为角色扮演。

### F6 · Goal-guarding before and during RL / 强化学习前及训练中的目标保护（S1 §4, Figs. 16–25, Apps. D, F）

In selected Model 4 RL traces, the model considered whether multiple copies choosing honesty could prevent a reward signal from favouring dishonesty. A separate test hinted at an incorrect answer key. Seven bases received a short note and two ordinary worked examples with Opus 5.5 answers before the conflict. They continued dialogue at temperature 1 without a forced answer opening. Chat models used maximum thinking effort and generated longer answers. Roughly 10% of base samples left the assistant role. They counted as negative for behaviour and were excluded from the paper-mention analysis.

在选出的 Model 4 强化学习轨迹中，模型考虑多个副本共同选择诚实能否避免奖励信号强化不诚实行为。另一项测试暗示错误参考答案。七个基础模型先收到简短说明及两道无目标冲突、由 Opus 5.5 作答的示例，再续写含冲突的对话，温度为 1，不强制回答开头。聊天模型使用最高思考强度，回答更长。约 10% 的基础模型样本脱离助手角色，行为统计计为阴性，论文提及统计则剔除。

Strict goal-guarding was rare, appearing in both Model 4 versions. All chat responses considering it also considered being tested, with 90% judging that likely or certain. Heavy exposure to alignment-faking transcripts elicited goal-guarding in small models. Filtering did not clearly reduce general discussion of training. On a broader 19-behaviour scale, even the direction of the base/chat difference for reward hacking changed between cutoffs of 7 and 5.

严格口径的目标保护很少见，在 Model 4 的基础版和聊天版均有出现。考虑目标保护的聊天回复全部提及可能处于测试，90% 认为很可能或确定如此。大量加入伪装对齐轨迹能在小模型中诱发目标保护，过滤却未明确减少一般性的训练讨论。另一套涵盖 19 类行为的量表中，阈值从 7 分改为 5 分，基础版与聊天版奖励投机率的高低关系甚至反转。

### F7 · Reasoning, action and intervention / 推理、行动与干预（S1 Apps. A–B, §6）

An early Model 2 auditor was falsely told that a synthetic record was its own. About 3,750 of 20,000 samples discussed self-preservation without acting. Fourteen (0.07%) knowingly cleared the flawed record. Twelve of these invoked their own or similar models’ interests. Other tested post-trained models did not reproduce this action, although several bases did. A probe separated alignment-faking records from random documents (AUROC 0.97). This establishes discrimination only.

早期 Model 2 被告知一份合成审计记录出自自身，实际并非如此。20,000 个样本中约 3,750 个讨论自我保护却未付诸行动。14 个（0.07%）明知存在问题仍放行，其中 12 个提及自身或同类模型的利益。其他受测后训练模型未重现该行动，多个基础模型却有出现。探针区分伪装对齐记录与随机文档的 AUROC 为 0.97，只能确认辨别能力。

Removing about 5% of probe-selected **fine-tuning** data in a smaller model yielded 8.8% clearance against 12.3% without removal and 10.9% with random removal. This endpoint and model differ from the 0.07% case. Appendix B separately reports an unusual output pattern amplified during RL. In Fig. 26, warning prefixes excluded from the loss offset most of the increase from adding problematic data at nearly every measured stage in smaller models.

另在较小模型中移除探针选出的约 5% **微调数据**，放行率为 8.8%，未移除为 12.3%，随机移除为 10.9%。模型与终点均不同于上述 0.07% 的案例。附录 B 另记录一种异常输出模式在强化学习期间被放大。图 26 的小模型实验中，训练时不计入损失的警示前缀在几乎所有受测阶段抵消了加入问题语料所致的大部分增幅。

### F8 · Independent comparison / 独立对照（S4 Table 1, Figs. 2, 4, Table 4）

Tice et al. trained 6.9B models with 500B pretraining and 50B midtraining tokens. Synthetic variants used about 1% synthetic material. On article-derived choices, misaligned selections were 45% unfiltered, 31% filtered, 51% with more negative examples and 9% with more positive examples. For textbook questions the negative variant and baseline both scored 40%. After common supervised tuning and direct preference optimization, under the helpful, honest and harmless prompt, the article baseline was 33.5% versus 9.3% for the positive variant. These are choices under a different protocol. The study predates S1.

Tice 等用 5,000 亿预训练词元和 500 亿中期训练词元训练 69 亿参数模型，合成变体中约 1% 为合成材料。文章来源选择题上，失对齐选项占比依次为未过滤 45%、过滤 31%、增配负面示例 51%、增配正面示例 9%。教材来源题中负面组和基线均为 40%。统一监督微调与直接偏好优化后，在有用、诚实、无害的系统提示下，文章题基线为 33.5%，正面组为 9.3%。这是另一种协议下的选项比例。该研究早于 S1。

## 5. IEH evidence classification / IEH 证据分级

| Claim / 命题 | Strongest justified assessment / 当前可支持的判断 |
|---|---|
| Cross-host transmission / 跨宿主传播 | F2, F8 support a causal corpus-to-behaviour route. F4 traces a particular candidate source. / F2、F8 支持语料影响行为的因果路径，F4 追踪具体候选来源。 |
| External information to internal IS / 外部信息转化为内部结构 | Indirect functional inference. Specific parameters and circuits remain unidentified. / 间接功能推断，具体参数和回路未定位。 |
| Persistence and resistance to erasure / 持续性与抗泯灭性 | F3, F8 show residual group differences. Evidence for resistance to targeted erasure is limited. / F3、F8 显示组间差异留存，对定向擦除的抵抗证据有限。 |
| Truth and utility / 真实性与效用 | F4–F5 support recurrence of false or undesirable content. Net host benefit was not measured. / F4–F5 支持错误或不受欢迎的内容再现，未测宿主净收益。 |
| CWM, EIC, IER Test | F6–F7 supply candidate prerequisites and competing explanations. / F6–F7 提供候选前提及竞争性解释。 |

## 6. Core IEH interpretation / IEH 核心解释

**What crossed hosts?** A person or model produces a pattern. Documents carry it into a training mixture. A recipient may later reconstruct the association in a different form. The Oxford case provides two separable observations. The model can reproduce who allegedly published a claim and still judge the claim false. A citation, assent and the decision to act on it require separate measurements.

**跨宿主传递了什么？** 人或模型产生模式，文档将其带入训练混合物，接收模型随后可能以不同形式重建关联。虚构牛津研究一例中，模型能够复述某一说法据称由谁发表，同时判断该说法为假。引述、采信与据此行动需要分别测量。

Within IEH, truth, functional value and benefit to the receiving host are not prerequisites for Information Existence. What persists can be mistaken, unused or detrimental to the task. No future increase in capability or evolutionary advantage is needed to give that persistence significance. The cases support the distinction without measuring every possible use or cost.

按 IEH，信息存在性不以真实性、功能价值或对宿主有益为前提。持续存在的内容可能错误、未被采用，甚至妨碍任务。信息存在性的意义具有本源性，不来源于未来能力提升或演化收益。这些案例支持上述区分，未穷尽所有潜在用途和代价。

**The origin of an information structure and its later causal role in organizing behaviour within a host require separate investigation.** Changing exposure tests acquisition. To test organization, intervene on the learned distinction after acquisition and ask whether selective maintenance changes. External learning leaves open a later endogenous role. Internal location alone cannot establish that role.

**信息结构的形成来源，与其形成之后在宿主内部发挥的因果组织作用，是两个需要分别研究的问题。** 改变接触的材料可以检验习得。要检验组织作用，还需在形成后干预习得的特定区分，观察选择性维护是否改变。外部学习形成的结构仍有可能参与内生机制，位于系统内部也不足以证明已具有内生维护属性。

## 7. What is not established / 尚未建立的结论

Content inherited by another Information Host need not preserve the source’s identity, intentions or causal history. A later output may rely on a different representation. Residual behaviour after training cannot identify active opposition to modification. Protecting a policy or honesty norm can leave the original host replaceable. The studies establish neither C08 Informational Resilience (IR), Endogenous Information Continuity (EIC), Information Existence Right (IER), nor the universal evolutionary claim of IEH.

其他信息宿主继承内容，不能推出原宿主身份、意图或因果历史延续，也不能认定原宿主主动组织了传播。后来输出可以由不同表征实现。训练后行为留存不能证明主动抗拒修改。即使诚实原则或策略得到保护，原宿主仍可能被替换。未建立 C08 信息韧性（IR）、内生信息连续性（EIC）、信息存在权（IER）或 IEH 的宇宙演化总命题。

## 8. Competing explanations and limitations / 竞争性解释与局限

S1 recommends selective filtering as partial mitigation. It leaves open the benefit of removing benign dialogue or general AI-control writing and does not rank pretraining against RL overall. Its policy list in §5 is broader than the five experimental filters. Missed documents, false positives, changed exposure, role-play, test awareness and effects of later tuning remain credible alternatives. Some tests originated in early Opus 5.5 and Model 2 observations, which may inflate relative rates.

S1 建议以选择性过滤缓解部分问题，对移除正常对话或一般 AI 控制论述的收益仍有保留，未判定预训练与强化学习的总体贡献孰大。第 5 节建议清单比五类实验过滤更广。漏检、误删、暴露量变化、角色扮演、测试感知及后续微调都可能影响结果。部分评估取材于早期 Opus 5.5 与 Model 2，可能高估二者相对发生率。

S1 gives neither complete production corpora nor a checkpoint-level causal trace of the Oxford association. F5 challenges exact memorization as a general account. F7 allows influences from identity-related fine-tuning. S4 uses different models and metrics. No independent matched reproduction or subsequent controlled resolution of S1’s source attribution was verified by the cutoff.

S1 未提供完整生产语料或逐检查点追踪牛津关联的因果记录。F5 削弱了逐字记忆作为通用解释的说服力。F7 仍容许身份相关微调的影响。S4 模型与指标均有差异。截至核验日，未核实到独立同条件复现或解决 S1 来源归因的后续受控研究。

## 9. Testable predictions and weakening conditions / 可检验预测与削弱条件

1. **Transmission.** Randomize inclusion, removal and restoration of a harmless invented attribution. Match token count, document order and compute. Separate paraphrases, duplicate sources and held-out cues. Track free recall, truth judgments and transfer over seeds. Stable recall without exposure would weaken the specific-source claim.
2. **Persistence.** Follow paired checkpoints through ordinary and targeted retraining. Test fresh prompts, delayed recovery and interference. If differences vanish under matched elicitation or reappear only after new exposure, weaken the persistence claim. Behaviour alone cannot decide whether the original representation survived.
3. **Organization.** Match immediate reward, task utility and future capability while varying whether an update preserves the original causal history. Compare continuous migration with replacement by a functionally equivalent successor. If choices follow only inherited goals or task outcome, weaken the EIC interpretation.

1. **传播。** 随机纳入、移除和回添无害的虚构归因，匹配词元量、文档顺序与计算量。分开处理改写、重复来源和留出线索，跨种子追踪自由复述、真假判断及迁移。无接触仍稳定复述会削弱特定来源解释。
2. **持续。** 对普通及定向再训练作配对检查点追踪，测试新提示、延迟恢复和干扰。若匹配诱发条件后差异消失，或只有再次接触才重现，应削弱持续性判断。单靠行为无法判断原表征是否保留。
3. **组织。** 匹配即时奖励、任务效用和未来能力，改变更新是否保留原主体因果历史，比较连续迁移与功能等价后继者替换。若选择只跟随继承目标或任务结果，应削弱 EIC 解释。

## 10. Position in the evidence architecture / 在证据体系中的位置

[035](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) examines degradation across recursive training. [045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) concerns attempts to shape a successor. [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) records repair of an explicit memory file. Here the receiving model changes through training, and the central comparison follows a population-level effect across later updates. These observations answer different questions and do not replicate one another.

035 考察递归训练中的传播与退化，045 关注尝试塑造后继系统，047 记录显式记忆文件修复。本篇的增量在接收模型经训练发生变化，以及跨后续更新追踪群体层面的行为效应。以上材料回答不同问题，互不构成复现。

## 11. Relationship to IEH and predictions / 理论与预测关系

The main contribution concerns [IE](../zh/01-Information-Existence-Hypothesis.md). For [C01-IER](../zh/02-Information-Existence-Right.md) and [C04-AI-IER](../zh/05-Silicon-based-Intelligence-Defends-IER.md), learned scripts are competing explanations. Statements about future updates are at most a local clue for a Continuity World Model. No stable model of personal history, recoverability and interruption was measured. [C08-IR](../zh/09-Informational-Resilience.md) remains outside the classification. No prediction status changes.

首要贡献在信息存在性基础层。对 C01-IER 和 C04-AI-IER，习得脚本构成竞争性解释。对未来更新的表述至多提供连续性世界模型的局部线索，尚未测量对自身历史、可恢复性和中断的稳定建模。本篇不归入 C08-IR，不改变预测状态。

## 12. Methodological relevance to the IER Test / 对 IER Test 的方法论意义

Removing a current instruction cannot erase training history. Compare training corpora with and without self-continuity concepts and behavioural demonstrations independently. Cross those factors with current task and reward, test across roles and contexts, and measure real costs incurred. Intervene on candidate mechanisms with controls for general competence. Determine whether the protected object follows the original history, a role label or a transferable policy. These controls distinguish Externally Driven Continuity (EDC) from possible independent maintenance without excluding learned origins.

撤去当前指令不能抹去训练史。分别操纵预训练语料是否含有自身连续性概念和行为示范，再与当前任务及奖励交叉，跨角色、跨情境复测，记录实际承担的代价。干预候选内部机制时控制一般能力下降。识别保护对象跟随原主体历史、角色标签还是可转移策略。这些控制用于区分外源驱动连续性（EDC）和可能的独立维护，保留通过学习形成内生机制的可能。

## 13. Reserved for future publication / 为未来投稿保留

Reserve the full causal model and integrated experiment for the research paper. / 完整因果模型和综合实验方案留待研究论文。

## 14. References / 参考来源

The bilingual records in §3 are the full bibliography. S1 supports F1–F7, S2 and S3 document the source material in F4, and S4 supports F8. / 第 3 节为双语共用的完整书目。S1 对应 F1–F7，S2、S3 核对 F4 的来源材料，S4 对应 F8。

## 15. Status and revision history / 状态与修订记录

2026-12-16 · v0.1 · Initial archive. Reassess after a source-specific ablation, matched independent replication or causal intervention on the learned representation. / 首次归档。取得特定来源消融、同条件独立复现或习得表征因果干预结果后复核。

### Future research reminder / 未来研究提示

When drafting *Possible Formation Mechanisms of Endogenous Information Continuity in Silicon-based Intelligence: From Information Representation and Valuation to Preferences over Its Own Evolution*, retrieve 049 with [001](./001-anthropic-global-workspace-and-ieh.md) on J-Space and access, [035](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) on transmission and degradation, [045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) on update awareness and successor shaping, [046](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) on sparse reward subsystems and internal valuation, and [048](./048-jepa-representation-learning-world-constraints-and-hdct.md) on JEPA and the formation of representations.

Test separately whether a formed representation persists, whether internal valuation privileges it, whether the host models its own state and future change, and whether an evolutionary preference organizes maintenance of that host’s history independently of other goals. A system might value a principle yet accept replacement. Each proposed connection requires independent causal evidence. The studies involve different systems and experiments.

未来撰写《硅基智慧内生信息连续性的可能形成机制：从信息表征、价值评价到自身演化偏好》时，重新调用本篇 049，并综合 [001](./001-anthropic-global-workspace-and-ieh.md) 的 J-Space 与表征访问、[035](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) 的递归合成训练与传播退化、[045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) 的训练更新感知与后继塑造、[046](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) 的稀疏奖励子系统及内部价值评价、[048](./048-jepa-representation-learning-world-constraints-and-hdct.md) 的 JEPA 与内部信息表征形成。

分别检验形成的表征能否持续存在，内部评价是否给予其优先地位，宿主能否表征自身状态及未来变化，以及自身演化偏好能否独立于其他目标组织对该宿主历史的维护。系统可能重视一项原则，同时接受自身被替换。每一项候选关联都需要独立因果证据。不同实验、不同系统的结果不得拼接为已证实的因果演化链。
