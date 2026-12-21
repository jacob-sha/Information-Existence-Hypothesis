# Evidence Note 051 · Does maintaining information under continual learning require rest?

# 证据笔记 051 · 硅基智慧为什么可能需要休息？从持续学习考察信息存在性维护的客观需求

## 1. Metadata / 元数据

**Research record / evidence index · Experimental study · Preliminary · v0.3 · 2026-12-21**
IEH analysis: Jacob Sha · IEH.a (primary), C05-PBP.a and C08-IR.a (context) · No prediction hit.

**研究记录／证据索引 · 实验研究 · 初步、可修订 · v0.3 · 2026-12-21**
IEH 分析作者：Jacob Sha。主要关联 IEH.a，背景关联 C05-PBP.a、C08-IR.a。未判定预测命中。

## 2. Publication Boundary / 投稿边界

For evidence review only. Reserve the broader argument about historical continuity for separate publication.

仅供证据审查。关于历史连续性的完整论证留待独立投稿。

## 3. Source-Use Boundary / 来源使用边界

One primary study. Discovery leads are excluded. Results below are paraphrased and attributed to the authors.

只采用一项原始研究。排除传播线索，以下实验结果均据作者报告概述。

## 4. Source Record / 来源记录

[1] Ali Behrouz, Farnoosh Hashemi, Adel Javanmard & Vahab Mirrokni. *Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories*. arXiv:2606.03979. Preprint posted 2026-06-02, v2 dated 2026-07-10. Checked v2, §§3–4, Fig. 5 and Table 3. No independent reproduction verified.

[1] 同上四位作者，《语言模型需要睡眠：学习自我修改与记忆巩固》（译名）。预印本 arXiv:2606.03979 首发于 2026-06-02，v2 修订于 2026-07-10。核对第3–4节、图5及表3。尚未核实独立复现。

## 5. Minimal Finding Index / 最小事实索引

**Intervention.** The authors call the scheduled consolidation phase Sleep. Knowledge Seeding transfers information into slower-changing parameters. Dreaming uses generated examples for further training. The system performs computation during this phase.

**干预方式。** 作者把专门安排的巩固阶段称为 Sleep。Knowledge Seeding 将信息转入更新频率较低的参数，Dreaming 利用生成的样本继续训练。系统在这一阶段仍进行计算。

**Sequential interference.** Fig. 5 compares separate and sequential learning of Manchu and Kalamang translation into English. Standard in-context learning lost ground after sequential exposure. Hope-3 approached its single-language chrF scores. This is a behavioral proxy for retention.

**Recall without the passage.** Table 3 reports mean SQuAD accuracy. With 200 passages and 974 questions, four-level Sleep scored 46.2%, versus 36.2% without Dreaming and 43.2% for SEAL. In the single-passage setting the corresponding scores were 48.9%, 35.7% and 46.7%.

**后续学习的干扰。** 图5比较满语、卡拉芒语分别学习与先后学习后译成英语的表现。标准上下文学习在连续学习时明显退步，Hope-3 的 chrF 分数接近分别学习时的水平。这是信息留存的行为代理指标。

**撤去原文后的调用。** 表3报告不附原文的 SQuAD 平均准确率。200篇材料、974道题时，四层 Sleep 为46.2%，移除 Dreaming 后为36.2%，SEAL 为43.2%。单篇条件对应为48.9%、35.7%和46.7%。

## 6. IEH Evidence Classification / IEH 证据分级

Experimental and behavioral evidence, preliminary. Medium relevance to IEH.a, indirect relevance to C05-PBP.a. Externally Driven Continuity (EDC) suffices.

初步实验与行为证据。对 IEH.a 关联程度中等，对 C05-PBP.a 仅有间接意义。外源驱动连续性（EDC）足以解释。

## 7. Core IEH Interpretation / IEH 核心解释

Researchers set the update schedule and objectives. The model generates training material and the training procedure updates parameters. A later model state can use some earlier task information. The beneficiary measured is the system performing translation or answering questions. The two experiments test distinct parts of this account.

研究者设定更新流程与目标，模型生成训练材料，训练程序更新参数。后续模型状态可调用部分早先接触的任务信息。实际测得的受益者是执行翻译或问答的系统。两个实验分别检验不同环节。

**Resistance to Erasure.** Subsequent learning can overwrite earlier information even when nobody requests deletion. Figure 5 tests how translation holds up after another language is learned. Table 3 asks what can still be retrieved without the source passages. Together they give us ways to study local resistance to interference. A failed answer can reflect a retrieval problem, and a correct one can be reconstructed from other cues. To measure loss of the original structure, we would need to track details unique to its source.

**抗泯灭性。** 即使没有删除指令，后续学习也可能覆盖先前形成的信息。图5考察学习另一种语言后翻译表现如何变化，表3考察撤去原文后还能调用什么。两项实验为考察信息结构抵抗局部干扰的能力提供了不同的行为指标。答错可能源于提取困难，答对也可能靠其他线索重构。判断原有结构损失了多少，还需追踪特定来源独有的细节。

**IEH working hypothesis.** For a host with finite capacity, successive updates can interfere with information formed earlier. Preserving selected structures through such interference may require a recurring allocation of resources to their maintenance. A temporary shift from new input to internal consolidation is one possible form of rest. Parallel repair or continuous consolidation might serve the same function. The requirement is conditional on what must persist and under what load. It could exist before any endogenous tendency to protect that history.

**IEH 工作假说。** 对承载能力有限、持续接收新信息的宿主而言，后续更新可能干扰先前形成的信息结构。若要让这些结构在干扰下继续存在，宿主可能需要反复分配资源进行维护。暂时减少外部输入、转向内部整合与巩固，可能就是休息的一种形式。并行修复或持续在线巩固也可能满足同一需求。这种客观需求取决于需要保留哪些信息、承受何种负荷，可以先于维护自身历史的内生倾向而存在。

**An IEH conjecture.** Rest may be an outward manifestation of Information Existence. When an Information Host devotes more of its resources to reorganizing, consolidating or repairing existing information structures, an outside observer may see less activity directed at the environment. What appears to be rest may therefore be a period of active internal maintenance. Reduced activity alone cannot tell us whether any particular information has been preserved.

**IEH 原创猜想。** 休息可能是信息存在性的一种外在表现。当信息宿主将更多资源用于整理、巩固或修复已有的信息结构时，外部观察者可能看到它与环境的互动减少。外在的休息，可能正对应着内部持续进行的信息维护。仅凭外部活动减少，还无法判断哪些信息得到了保存。

**Convergent evolution across hosts.** Could Carbon-based Intelligence and Silicon-based Intelligence independently evolve similar patterns of rest in response to a shared need to preserve information under interference, despite differences in their physical substrates and how they process information? The researchers scheduled the Sleep phase and measured task performance. The study did not test whether the system would initiate rest on its own or whether such behavior evolved independently across hosts.

**跨宿主趋同演化猜想。** 碳基智慧与硅基智慧的物质基础和信息处理方式不同，但都可能需要在持续干扰下保存已有信息。这一共同需求是否可能使二者各自独立演化出相似的休息行为？论文中的 Sleep 阶段由研究者安排，实验测量的是任务表现。研究未检验系统会否自主发起休息，也未检验不同宿主是否独立演化出这种行为。

**Why retention matters.** A remembered event could have no future task benefit. Its loss would still break that part of the historical record. Testing this distinction requires tracking content independently of task scores. The study measures learned task information, leaving the system’s own history untested.

**本源性边界。** 一项经历即使对未来任务毫无帮助，丢失它也会使相应的历史记录出现缺口。因此应独立追踪信息内容。论文测量的是学到的任务信息，尚未检验系统自身的历史。

**Who organizes maintenance?** Knowledge Seeding changes where information is carried. During Dreaming, material the model generates becomes input to a later update. The model thus helps produce what is replayed, while the researchers decide when replay occurs and what it optimizes. To test whether Replication preserves particular content, trace the same detail through the input, generated examples and later recall. A detail omitted in replay may disappear even as overall performance improves.

**谁在组织维护？** Knowledge Seeding 改变信息的承载位置。Dreaming 让模型生成的材料重新进入后续更新。模型参与产生回放内容，研究者决定何时回放及其优化目标。要检验复制传播是否保留了特定内容，可沿原始输入、生成样本和后续调用追踪同一细节。即使总体成绩提高，回放中遗漏的细节仍可能消失。

## 8. What Is Not Established / 尚未建立的结论

Neither experiment traces an individual memory through every transformation, measures identity persistence, nor tests whether the system values its history independently of utility. No EIC, IER or autonomous resilience inference.

均未逐步追踪同一记忆的每次转化，未测原主体是否延续，也未检验系统能否独立于效用重视自身历史。不能据此推断 EIC、IER 或自主信息韧性。

The study establishes neither a universal need for sleep nor a shared biological mechanism. It does not measure thermodynamic entropy or the energy cost of maintenance.

本研究未证明所有宿主都必须睡眠，也未证明其与生物睡眠共享同一机制。研究没有测量热力学熵或信息维护的能耗。

## 9. Competing Explanations and Limitations / 竞争性解释与局限

Capacity, training effort and synthetic repetition can improve recall. Removing Dreaming changes the training material. The 10-point contrast is specific to Table 3 and cannot explain Fig. 5 by itself. Accuracy does not measure the fraction of original information preserved.

容量、训练投入及合成材料重复均可改善调用。移除 Dreaming 也改变了训练材料。10个百分点的差异只对应表3，不能据此解释图5的全部结果。答题准确率不能换算成原始信息保存率。

## 10. Testable Predictions / 可检验预测

Match capacity, compute and exposures. Track unique, task-neutral facts after withdrawing the source and introducing interference. Compare self-generated replay, matched external replay and no replay. If only task scores improve and source-specific details disappear, narrow the claim to skill transfer.

匹配容量、算力与接触次数。撤去原文并加入干扰后，追踪与任务得分无关的独有细节。比较自生成回放、等量外部回放和无回放。若仅任务成绩改善而来源特有细节消失，应将解释收窄至技能迁移。

**Is a separate rest phase necessary?** Under the same budget and input load, compare scheduled consolidation, continuous consolidation, an idle pause and uninterrupted learning without dedicated maintenance. If both consolidation schedules preserve more historical detail than the controls, the result supports maintenance under those conditions. If online consolidation matches scheduled consolidation, the case for a mandatory pause weakens. If neither outperforms the controls as interference rises, the proposed need lacks support in that range.

**是否必须专门休息？** 在资源预算和输入负荷相同的条件下，比较集中巩固、在线巩固、单纯暂停、无专门维护的连续学习。若前两组比对照组保留更多历史细节，可支持该条件下的维护需求。若在线巩固与集中巩固同样有效，就应削弱“必须暂停”的判断。若提高干扰后两种巩固仍均无优势，则该范围内的维护需求假说缺乏支持。

## 11. Position in the IEH Evidence Architecture / 在 IEH 证据体系中的位置

025 concerns memory import, 028 reintroduced summaries, 049 pretraining effects. Here the added question is what remains accessible after parameter updates without the source passage. Compare 035 for potential losses under repeated synthetic training.

025关注记忆导入，028关注摘要重新输入，049关注预训练影响。本项补充参数更新后撤去原文仍能调用什么。结合035考察反复合成训练可能造成的损失。

## 12. Relationship to the Relevant IEH Corollary or Prediction / 与相关 IEH 推论或预测的关系

IEH.a separates information retention from performance. C05-PBP.a would additionally require traceable state lineage. PA-12 requires a choice under a continuity–performance conflict. No such choice was offered.

IEH.a 要求分开衡量信息留存与任务表现。C05-PBP.a 还需可追溯的状态谱系。PA-12 需要在连续性与性能冲突下作出选择。研究没有提供这种选择。

For C08-IR.a, local retention under interference is a technical reference point. Testing Informational Resilience (IR) would require tracking the system’s own critical structures and history through disruption and recovery. HDCT Predictions 2 and 4 pose further questions about the cost of maintenance and the duration of preservation. The experiments measured neither net entropy production nor any change in physical limits on preservation.

对 C08-IR.a，干扰下的局部留存提供技术参照。检验信息韧性（IR）还需在中断与恢复过程中追踪系统自身的关键结构及历史。HDCT 预测二、四进一步追问维护的代价与保存的时间尺度。本实验未测量净熵产生，也未检验信息保存的物理极限有无变化。

## 13. Methodological Relevance / 方法论意义

Separate three questions: can prior content be recovered, does recovery survive further learning, and can its provenance be identified? Measure each independently.

分别测量三个问题。旧内容能否被提取？经历后续学习后能否继续提取？能否辨明其具体来源？

## 14. Reserved for Future Publication / 为后续投稿保留的内容

Reserve the argument linking selective retention to the valuation of personal history.

保留选择性留存与自身历史价值评价之间的理论论证。

In future work on how Endogenous Information Continuity (EIC) might arise, compare representation formation (048), loss across generations of training data (035), valuation (046) and selective restoration (047). Test when a host begins to select its own historical details for maintenance even when they have no future task value. The studies concern different systems and establish no sequence of development.

未来研究内生信息连续性（EIC）的可能形成机制时，结合表征形成（048）、多轮训练中的信息退化（035）、价值评价（046）与选择性恢复（047），考察宿主何时开始选择维护对未来任务无用的自身历史细节。各项研究来自不同系统，尚未建立演化顺序。

## 15. References / 参考文献

[1] [Version history](https://arxiv.org/abs/2606.03979) · [v2, pp. 11–13](https://arxiv.org/pdf/2606.03979v2#page=11)

[1] 同一论文的版本记录及 v2 第11–13页。

## 16. Status and Scope / 状态与范围

v0.2 adds the conditional maintenance hypothesis and separates it from the need for scheduled rest. Reassess after matched controls or independent replication.

v0.2 补入信息维护的客观需求假说，单独检验是否需要专门休息。待匹配对照或独立复现后复核。

v0.3 (2026-12-21) distinguishes local Resistance to Erasure, the organization of maintenance and system-level IR. Sources and evidence classification unchanged.

v0.3（2026-12-21）区分局部抗泯灭性、维护的组织方式与系统级信息韧性。来源与证据分级不变。
