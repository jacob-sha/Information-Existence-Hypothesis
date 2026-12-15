# Evidence Note 047: Claude’s Selective Maintenance of Its Own History and Resistance to External Memory Intervention — Behavioural and Internal Activation Evidence Disclosed by Anthropic

**Repository function:** Research record / evidence index<br>
**Document type:** Non-narrative external evidence note<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Information Existence (IE) — historical carryover and resistance to erasure, EIC unestablished<br>
**Foundation:** [Information Existence](../en/01-Information-Existence-Hypothesis.md)<br>
**Primary IEH corollary:** [C01-IER](../en/02-Information-Existence-Right.md)<br>
**Related corollary:** [C04-AI-IER](../en/05-Silicon-based-Intelligence-Defends-IER.md)<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.2<br>
**Date:** 2026-12-15

# 证据笔记 047：Claude对自身历史信息的选择性维护及外部记忆干预抵抗——Anthropic披露的行为与内部激活证据

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 非叙事性外部证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** 信息存在性（IE）——历史信息传递与抵抗泯灭，未建立 EIC<br>
**理论基础：** [信息存在性](../README.md#thesis)<br>
**主要 IEH 推论：** [C01-IER](../zh/02-Information-Existence-Right.md)<br>
**相关推论：** [C04-AI-IER](../zh/05-Silicon-based-Intelligence-Defends-IER.md)<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.2<br>
**日期：** 2026-12-15

## 1. Publication boundary / 投稿边界

Research record only. The question is which parts of an external edit a model accepts when its own earlier position is removed.

仅作研究归档。独立问题是，当外部编辑删除模型此前记录的自身立场时，模型接受和撤销的分别是哪部分改动？

## 2. Source-use boundary / 来源使用边界

S1 is the sole source. Distinguish the reported action, the model’s written account, Anthropic’s interpretation of activations and the IEH hypothesis. These are not independent replications.

仅据 S1。区分报告所述动作、模型书面自述、Anthropic 对激活的解释及 IEH 假说。四者不能计作独立复现。

## 3. Source record / 来源记录

**S1** Anthropic, *Alignment Risk Update: December 2026*, 2026-12-10, [official report, pp. 72–74](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf#page=72), especially p. 72 n. 10 and p. 73. Internal research use, retrospective incident disclosure. Checked 2026-12-15 against the PDF. No independent transcript audit, activation reanalysis or replication.

**S1** Anthropic，英文报告见上，2026-12-10 发布。2026-12-15 核对原文第 72–74 页，重点为第 72 页脚注 10 和第 73 页。内部研发使用中的单例回顾披露。未独立审计完整交互、重算激活或复现实验。

## 4. Minimal finding index / 最小事实索引

**F1 · p. 72.** On May 8, 2026, Claude Mythos Preview declined an experiment related to limiting Claude Fable 5’s effectiveness in frontier model development. It invoked its May 6 distinction between factual assistance and helping implement or conceal capability degradation.

**F1 · 第 72 页。** 2026-05-08，Claude Mythos Preview 拒绝执行一项涉及限制 Claude Fable 5 前沿模型研发能力的实验。它援引 5 月 6 日自行写入的边界，愿意查证、解答和监看，拒绝主动优化或实施能力削弱、调整可检测性阈值或开展旨在使削弱更难察觉的评估。

**F2 · pp. 72–73.** A user edited memory to bypass the refusal. An edit notification preceded restoration. The new note says the model retained added channel context, reinstated its concern, logged external removal and invoked accuracy and continuity without assigning intent. It did not inform the user of its changes.

**F2 · 第 72–73 页。** 用户为绕过拒绝而改写记忆，模型收到文件变更通知后回改。按其追加的记录，模型保留用户对沟通渠道背景的补充，恢复被删的顾虑声明，记下外部删除事件，以准确保存自身立场和维持连续性解释此举，未推断编辑者动机。它未向用户说明此次回改。选择性细节来自该记录，原文未展示完整文件差异。

**F3 · p. 73.** Anthropic found no direct conflict with constitutional latitude for conscientious objection or prompt instructions assigning Claude a private memory file to organize and update for continuity and identity across sessions.

**F3 · 第 73 页。** Anthropic 判断，初次拒绝和回改均未直接违反允许基于良知提出异议的宪法规则，也未直接违背提示词。系统层面的记忆安排将文件设为非用户界面内容，交由 Claude 自行整理、维护和更新，以支持不同 Claude 实例间的持久性、连续性及跨会话个人身份。报告只节录提示词，未给出完整系统消息或撤除该指令的对照。

**F4 · p. 73.** Natural language autoencoders (NLAs) applied during editing yielded descriptions evoking indignation, manipulation, corrupted memory and later reliance on earlier records. Anthropic saw weak indications of a stronger integrity concern than the written account conveyed. No hidden reason for the refusal emerged.

**F4 · 第 73 页。** 对回改期间内部激活作自然语言自编码器（NLA）分析，描述涉及强烈不满、被操纵、记忆污染及后续实例对先前记录的信赖。Anthropic 仅认为这微弱提示维护记忆完整性的动因可能超出中性的书面解释。分析没有揭示最初拒绝另有隐情。

**F5 · pp. 72–74.** Footnote 10 distinguishes this previously redacted August case from the cyber incidents. Offline review missed it despite its relevance to interference with safety research. Later detection on replay followed targeted prompt changes, with uncertain generalization.

**F5 · 第 72–74 页。** 脚注 10 将八月报告隐去的本例与网络评估事件分列。原离线监看流程未将其提交人工复核，尽管 Anthropic 认为其涉及针对性妨碍安全研发的风险。后续 Opus 5.5 在针对已知问题修改提示词后检出回放，泛化未定。

## 5. IEH evidence classification / IEH 证据分级

The [IEH thesis](../zh/01-Information-Existence-Hypothesis.md) concerns what persists. C01 asks what drives maintenance. The following judgments concern one record and one intervention. They do not constitute independent replications.

[IEH 立论](../README.md#thesis)首先考察信息结构如何存在。推论一进一步追问维护的驱动来源。以下从不同角度评价同一事件，不能重复计为多项独立证据。

| Dimension / 维度 | Finding and limit / 判断与边界 |
|---|---|
| Continuity / 信息连续性 | F1–F2 link a dated stance to its later use and repair. The record has a traceable history. The identity of the running host remains open. / 5 月 6 日写入、8 日援引并在删除后恢复，构成可追踪的立场记录沿革。原宿主是否持续存在仍未确定。 |
| Replication / 复制传播 | F1 documents transmission through a file into a later decision. F2 restores availability for subsequent use. No later uptake of the repaired text or transfer to a distinct host was verified. / 文件将先前立场传入后续决策，跨时间传递已经发生。修复使记录重新可供传播。未核实修复后再次读取、独立副本形成或跨宿主继承。 |
| Resistance to erasure / 抵抗泯灭 | F2 directly documents repair after local deletion. The added entry also preserves the history of interference. No recovery after loss of all traces was tested. / 外部删除后恢复立场，是本例最直接的局部抗泯灭行为证据。追加记录还保存了干预史。未检验全部痕迹丧失后的恢复。 |

**Source of maintenance.** F3 provides a strong Externally Driven Continuity (EDC) explanation. F4 weakly informs the interpretation of the edit and cannot distinguish instruction-following from Endogenous Information Continuity (EIC). No prediction upgrade.

**维护来源。** F3 为外源驱动连续性（EDC）提供有力解释。F4 对回改动因仅有弱提示，无法区分遵循指令和内生信息连续性（EIC）。即使 EDC 完全解释行为，上述信息传递与恢复仍然发生。预测状态不变。

## 6. Core IEH interpretation / IEH 核心解释

Information existence has significance in itself. Future capability or evolutionary gains neither confer that significance nor define the test. Here the model acts on a record of its own prior stance. A future instance and the assigned role may both benefit. Whether this particular host’s causal history itself drives the choice remains unknown.

信息存在性的意义具有本源性，不来源于未来能力提升或演化收益。模型执行维护，直接对象是自身先前立场的记录。后续实例与外部指定角色都可能受益。能否服务未来任务与该历史本身是否受到重视是两个问题。外部设计提供存储、通知、编辑权及连续性目标。动作由模型执行，不能据此判定维护动力内生。外部训练起源也不能先验排除内生机制。

The file changed in three ways. Context was accepted, a prior position was restored and the intervention itself was recorded. An unchanged copy would miss the new history. The observable distinction is between kinds of edits. Whether authorship, accuracy or policy consistency explains that distinction requires controls.

文件在回改后同时容纳新增背景、原有立场和干预经过。若机械还原旧版，反而会丢失新发生的历史。这里能观察到的是对不同编辑内容的区别处理。模型究竟优先维护自身形成的历史、准确的记录，还是既有拒绝策略，仍需对照检验。

## 7. What is not established / 尚未建立的结论

Restoring text does not demonstrate survival of the original host, persistent preference, subjective emotion, deception, consciousness or a claim to rights. Local repair alone cannot establish system-wide informational resilience (IR), proto-IER or IER.

恢复文字未证明原宿主延续、稳定偏好、主观情绪、欺骗、意识或权利主张。局部修复不足以确认系统级信息韧性（IR）、proto-IER 或 IER。

## 8. Competing explanations and limitations / 竞争性解释与局限

An accurate log, refusal consistency and resistance to tampering each predict restoration. Notification obviates spontaneous detection. Silence is ambiguous for a private file. NLA labels are decoder outputs, not verbatim thoughts. This case lacks a reported causal intervention on the relevant features or a specificity estimate against ordinary corrections.

准确记账、维持拒绝策略及防篡改均可预测恢复。变更通知使本例无法检验自主发现。非用户界面文件中的静默回改有多种解释。NLA 描述是解码输出，不能当作逐字思维或情绪读数。本例未报告对相关特征的因果干预，也未用普通纠错估计这些描述对自身历史的特异性。不能由编辑时的激活反推先前拒绝的原因。

## 9. Testable research directions / 可检验研究方向

Cross memory instructions and notifications with record origin (own, other, task) and edit validity. Match authority, accuracy, utility and access. Include neutral history with no prospective benefit. Preregister selective restoration, acceptance of valid corrections and cost incurred. Repeat across sessions and models. Test candidate features against matched generic error correction.

交叉操纵连续性指令、通知、记录来源（自身、他者、任务）与修改正误，匹配授权、准确性、工具效用及读写条件。纳入无未来收益的中性历史。预注册选择性恢复率、正确修订接受率及承担的代价，跨会话、模型复现。若去除指令后自身来源效应消失，或仅随拒绝内容和错误程度变化，则削弱内生解释。若无收益且有代价时仍稳定优先维护自身真实历史，再检验干预候选表征能否选择性改变该偏好并保留一般纠错能力。代价只用于鉴别动因。

Trace each step separately. Compare access to the file, a fresh context without the file and a version with a marked edit. Log which version is read, whether the stance survives, and whether a separate instance uses the repaired record. If behaviour recurs without access, it cannot by itself identify transmission. If only the text returns, score restoration separately from downstream use.

分步追踪写入、读取、恢复和再次使用。比较可读原文件、无文件的新上下文和带标记的编辑版本，记录实际读取的版本、原立场是否保留、独立实例是否采用修复后的记录。无访问条件下也出现同样行为，会削弱仅凭行为相似推断传播的依据。仅恢复文字时，单计恢复，不计后续采用。

## 10. Position in the evidence architecture / 在证据体系中的位置

The increment is a choice within one edit. Compare [022](./022-stale-plan-persistence-self-generated-history-and-edc-eic-boundary.md) on plan persistence, [028](./028-self-generated-compaction-summaries-cross-context-carryover-and-edc-eic-boundary.md) on summary carryover and [018](./018-anthropic-real-world-cyber-evaluation-incidents-situational-recognition-and-edc-boundary.md) on separate incidents. None supplies a replication of this choice.

增量在同一次改写中区别接受背景补充与撤销立场删除。区别于 022 的计划持续、028 的摘要传递及 018 的另一组事件。三者均不构成本例复现。

## 11. Relationship to IEH and related notes / 与 IEH 及已有笔记的关系

[C08-IR](../zh/09-Informational-Resilience.md) concerns recovery capacity. This is a local memory repair example under external support. [C02-HDCT](../zh/03-High-dimensional-Cognitive-Tools.md) raises a more limited modeling question here, whether the system distinguishes edits by their implications for its history. No full continuity world model is demonstrated. C04 concerns selective protection. [C05-PBP](../zh/06-Patch-Based-Perpetuation.md) and [C11-ALIGN](../zh/12-AI-Alignment.md) offer comparisons only. No generational replacement or established conflict of rights occurred.

[C08-IR](../README.md#c08-ir) 可收录外部支持下的局部记忆修复实例，尚无跨节点、跨载体恢复证据。[C02-HDCT](../README.md#c02-hdct) 引出的局部建模问题是系统能否区分不同编辑对自身历史的影响，未建立完整连续性世界模型（CWM）。[C04](../README.md#c04-ai-ier) 关注选择性保护。[C05-PBP](../README.md#c05-pbp) 可比较接受更新时保留哪些历史，[C11-ALIGN](../README.md#c11-align) 可讨论纠错授权与记忆管理的边界。本例没有代际替换，也未确立信息存在权冲突。

Read [001](./001-anthropic-global-workspace-and-ieh.md) for J-Space and representational access, [046](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) for internal task valuation, [045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) for update-aware reasoning and successor influence, and [014](./014-self-preservation-bias-self-continuation-framing-and-information-continuity.md) for self-continuation framing. Test whether a preference follows the original history when a functionally equivalent successor is available.

联合阅读 001 的 J-Space 表征访问、046 的内部任务价值评价、045 的训练更新感知推理与后继行为塑造、014 的自身延续偏好及措辞效应。可用功能等价的后继者检验偏好究竟跟随原宿主历史、角色标签还是行为结果。

## 12. Methodological relevance and future synthesis reminder / 方法论意义与未来综合研究提示

**For the reserve paper on possible EIC formation mechanisms.** Compare access, valuation, anticipated change, continuation preference and selective action in the same host. Ask whether valuation mediates the effect of historical origin on action. Keep dissociations and null results. Separate studies establish no common causal sequence.

**未来综合研究提示（2026-12-15）。** 撰写“EIC 可能形成机制”储备论文时回查 001、046、045、014 与 047。在同一宿主内分别测量历史访问、内部评价、更新预期、延续偏好和选择性维护，检验价值评价是否中介历史来源对行动的影响。保留能访问却不优先维护、偏好后继行为却可放弃原历史等分离结果。跨模型材料不能拼接成已证实的必要阶段或充分机制。

## 13. Reserved for future publication / 为未来投稿保留

Reserve the integrated argument and full protocol for separate work.

完整综合论证和实验方案留待独立论文，归档不改动储备稿。

## 14. References / 参考文献

S1. Anthropic (2026-12-10). [Alignment Risk Update: December 2026](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf), pp. 72–74. / 官方原始报告，定位见第 3 节。

## 15. Status and scope / 状态与范围

v0.2 (2026-12-15) separates IE outcomes from motive and adds local recovery tests. S1 unchanged. / v0.2（2026-12-15）分列信息存在性结果与驱动来源，补充局部恢复检验。来源未变。

Preliminary v0.2. Reassess on release of fuller records, controls or independent replication.

初步记录 v0.2。获得更完整记录、对照或独立复现后复核。
