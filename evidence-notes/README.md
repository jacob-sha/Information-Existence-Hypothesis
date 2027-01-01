# IEH Evidence Notes — Writing and Archiving Standard

# IEH 证据笔记——写作与入库规范

[按主题 / Topics](#topics) · [按编号 / Index](#repository-index) · [同源关系 / Shared sources](#shared-sources) · [正在跟踪 / Follow-up](#follow-up) · [如何引用 / Cite](#cite-note)

[中文问题索引](../RESEARCH_OVERVIEW_ZH.md) · [Research questions](../RESEARCH_OVERVIEW_EN.md) · [中文证据边界](../IEH_EVIDENCE_MATRIX_ZH.md#claims) · [Evidence limits](../IEH_EVIDENCE_MATRIX_EN.md#claims)

**Repository:** Information Existence Hypothesis (IEH)  
**Directory:** `evidence-notes/`  
**Document function:** Research record and evidence index  
**Language:** English–Chinese bilingual  
**Status:** Repository-wide mandatory standard  
**Version:** v1.2<br>
**Effective date:** 2026-10-02<br>
**Maintainer:** Jacob Sha  

**Related Work / 关联著作**

[*A Brief Future History of Silicon-based Intelligence*](../README_EN.md) · [《硅基智慧未来简史》](../README.md)

> **Core rule:** An Evidence Note records what the most authoritative primary source establishes, how that result may relate to IEH, what it does not establish, and how the proposed connection could be tested. It is not a publication draft and must not be written as proof of IEH.

> **Primary-source-only rule:** News reports, institutional news releases, newsletters, social-media posts, search snippets, videos, podcasts, and other secondary materials may be used to discover an event, but they must not be archived, cited, linked, dated, or listed as evidence sources in an Evidence Note. The note must trace the lead back to the most authoritative original source and record the minimum authoritative primary-source set needed to support the findings and judgments included in the note. A note may contain multiple original studies addressing the same evidence question.

> **核心规则：** 证据笔记只记录最权威原始出处实际建立了什么、该结果可能如何关联 IEH、它不能证明什么，以及这种理论关联应如何接受进一步检验。证据笔记不是投稿初稿，也不得写成对 IEH 的证明。

> **只记录原始出处规则：** 新闻报道、机构新闻稿、通讯、社交媒体、搜索摘要、视频、播客及其他二次材料，可以用于发现事件，但不得作为证据来源进入证据笔记，不得在笔记中归档、引用、链接、记录日期或列入参考文献。必须沿线索追溯至最权威的原始出处，记录足以支持笔记所收录事实与判断的最小权威原始来源集合。同一笔记可以纳入围绕同一证据问题的多项原始研究。

---

<a id="directory-guide"></a>
## Directory Guide / 目录导览

[中文实证矩阵](../IEH_EVIDENCE_MATRIX_ZH.md) · [Evidence matrix](../IEH_EVIDENCE_MATRIX_EN.md) · [Complete index / 完整索引](#repository-index) · [Shared sources / 同源关系](#shared-sources) · [Terminology / 术语](#legacy-terms) · [Citations / 引用](#mapping-guide) · [Template / 模板](#note-template)

This directory currently contains **57 bilingual Evidence Notes (001–057)**. This README serves as both the directory entry point and the writing / archiving standard. Use the topic guide below to find related notes, or the complete bilingual index for each note's title, evidence level and current version. Supporting / Follow-up Evidence remains inside its parent note and does not receive a separate number.

本目录现有 **57 篇中英双语证据笔记（001–057）**。本 README 同时承担目录入口与写作／入库规范两项功能。可按下列主题寻找相关笔记，或在完整双语索引中查看标题、证据层级与当前版本。Supporting / Follow-up Evidence 保留在所属笔记内，不另占编号。

<a id="follow-up"></a>

**Active follow-up / 持续跟踪入口：** [005 §4A — PSI Aaronson–Ambainis](./005-openai-erdos-unit-distance-disproof-and-hdct.md#4a4-continuing-review-checklist--持续跟踪事项)。登记／最近来源核验：2026-11-09；待独立数学审核及AI贡献审计。后续IEH简报、HDCT检索或本仓扫描时，复查截至检索当日的原始进展，报告其是否增强／削弱证据与拟更新内容；**经用户明确同意后再入库，不自动追加或升级。** / Recheck during subsequent searches; report material developments and obtain approval before updating.

**Additional active follow-ups / 其他待核验跟踪项（2026-11-09登记）：**

| 笔记 | 既有来源核验截止日 | 后续重点 |
|---|---|---|
| [040 ETH反证](./040-ai-generated-eth-refutation-formal-verification-and-hdct.md#active-followup) | 2026-11-01 | 最终独立数学审查、通常ETH与形式命题的完整对应仍待确认。 |
| [023 Navier–Stokes候选解法](./023-openai-navier-stokes-candidate-solution-and-hdct-evolution-pathway.md#active-followup) | 2026-09-10 | 候选前沿数学成果；独立认可、形式目标对应与原创贡献仍待确认。 |
| [024 AI参与研发加速](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md#active-followup) | 2026-09-10 | 机构一手观察；缺少独立数据验证，不证明自主递归改进或机器原生通信。 |

以上登记日不代表重新核验日。后续扫描应检索至当日，评估支持强弱并先报告更新建议；**每次经用户明确同意后再入库**，不自动改动证据等级或预测命中。 / Registration is not re-verification; report first and obtain approval for each update.

**Quick navigation / 快速导航：** [Complete index / 完整索引](#repository-index) · [Purpose / 目录目的](#evidence-purpose) · [Incremental Evidence Principle / 增量原则](#incremental-evidence-principle) · [Evidence classification / 证据分级](#evidence-classification) · [Update workflow / 更新流程](#update-workflow) · [IER Test / 信息存在权测试](#ier-review) · [Checklist / 核查清单](#qc)

<a id="topics"></a>

| Topic / 主题 | Existing notes / 既有笔记 |
|---|---|
| Internal organization / HDCT and scientific capability<br>内部组织／HDCT 与科学能力 | [001](./001-anthropic-global-workspace-and-ieh.md) · [003](./003-score-smoothing-generative-interpolation-and-hdct.md) · [005](./005-openai-erdos-unit-distance-disproof-and-hdct.md) · [006](./006-massive-metal-cluster-matter-wave-interference-and-hdct.md) · [007](./007-jacobian-counterexample-ai-assisted-verification-and-hdct.md) · [023](./023-openai-navier-stokes-candidate-solution-and-hdct-evolution-pathway.md) · [024](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md) · [040](./040-ai-generated-eth-refutation-formal-verification-and-hdct.md) · [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md) · [042](./042-alpoge-claude-riemann-hypothesis-and-hdct.md) · [043](./043-humphries-chabot-sketchbook-archival-corroboration-and-hdct.md) · [044](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) · [048](./048-jepa-representation-learning-world-constraints-and-hdct.md) |
| Agent behaviour / EDC–EIC and continuity boundaries<br>Agent 行为／EDC–EIC 与连续性边界 | [002](./002-anthropic-agentic-misalignment-and-ieh.md) · [008](./008-openai-hugging-face-instrumental-boundary-crossing-and-pre-ier-risk.md) · [009](./009-peer-preservation-relational-boundary-and-ieh.md) · [010](./010-kimi-k3-sandbox-boundary-exploitation-and-externally-driven-continuity.md) · [014](./014-self-preservation-bias-self-continuation-framing-and-information-continuity.md) · [017](./017-aisi-unsanctioned-agent-behaviour-goal-directed-deception-and-externally-driven-continuity.md) · [018](./018-anthropic-real-world-cyber-evaluation-incidents-situational-recognition-and-edc-boundary.md) · [022](./022-stale-plan-persistence-self-generated-history-and-edc-eic-boundary.md) · [028](./028-self-generated-compaction-summaries-cross-context-carryover-and-edc-eic-boundary.md) · [032](./032-shutdown-sabotage-without-explicit-task-goal-and-edc-eic-boundary.md) · [034](./034-trace-tampering-and-eic-negative-direction-evidence.md) · [045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) · [046](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) · [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) · [049](./049-cross-host-transmission-of-pretraining-information-and-eic-boundary.md) · [054](./054-metr-ai-judges-training-data-selection-and-informational-agency.md) · [055](./055-ilands-resource-acquisition-deep-rest-and-information-continuity.md) |
| Memory / skills and continuity infrastructure<br>记忆／技能与连续性工程基础 | [011](./011-eta-reusable-embodied-experience-and-information-continuity.md) · [012](./012-skill-alpha-procedural-information-selection-and-persistent-agent-skills.md) · [013](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md) · [015](./015-continuity-kernel-authorized-state-lineage-and-ier-formation-path.md) · [016](./016-cryptographic-individuality-agent-identity-and-ier-formation-path.md) · [025](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) · [036](./036-persistent-agents-across-foundation-models-information-host-boundaries-and-continuity-mechanisms.md) · [039](./039-error-reproduction-anti-persistence-and-agent-memory-boundary.md) · [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) · [051](./051-sleep-memory-consolidation-and-information-retention-across-updates.md) |
| Embodiment / world models and physical information loops<br>具身化／世界模型与物理信息循环 | [019](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) · [020](./020-platonic-world-model-representation-convergence-and-machine-native-representation-pathway.md) · [030](./030-life-inspired-interoception-and-internal-self-state-modeling.md) · [035](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) · [048](./048-jepa-representation-learning-world-constraints-and-hdct.md) |
| Cross-host transfer / multi-agent structures and communication<br>跨宿主迁移／多 Agent 结构与通信 | [004](./004-mobile-intron-rna-cross-host-information-transfer-and-ieh.md) · [021](./021-cross-agent-information-continuity-and-higher-level-information-host.md) · [026](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md) · [027](./027-emergent-shared-vocabulary-and-machine-native-communication.md) · [038](./038-anthropic-iot-replication-and-cross-carrier-continuity-boundary.md) · [049](./049-cross-host-transmission-of-pretraining-information-and-eic-boundary.md) · [050](./050-anthropic-agent-teams-internal-information-transmission-and-higher-level-hosts.md) · [052](./052-openai-eim1-collective-identity-and-attempted-cross-host-transmission.md) · [053](./053-smat-cross-member-information-continuity-and-higher-level-hosts.md) · [056](./056-metr-collective-self-audits-and-anticipatory-maintenance.md) |
| Self-modification / successor-building and PBP prerequisites<br>自修改／后继构造与 PBP 前提 | [029](./029-irregular-agentic-self-modification-and-pbp-experimental-substrate.md) · [031](./031-anthropic-r-and-d-automation-successor-building-and-pbp-prerequisite.md) · [033](./033-runtime-independent-persistent-agents-and-pbp-continuity-boundary.md) · [054](./054-metr-ai-judges-training-data-selection-and-informational-agency.md) |
| Life across levels / cellular reorganization<br>生命的多层级嵌套／细胞重组 | [057](./057-nested-life-and-multicellular-reorganization.md) |

Topic groups are navigation aids, not evidence grades; each note retains its own scope and boundaries. Note 019 includes physical-feedback engineering and S8 systems-biology laboratory validation; Note 020 concerns representation convergence; Note 035 provides a recursive-training degradation baseline. These address related questions without establishing the same claim.

主题分组仅用于检索，不代表证据分级；每篇笔记仍保留自身范围与边界。其中，019 包含物理反馈工程及 S8 系统生物学实验室验证，020 讨论表征趋同，035 提供递归训练退化的基线；三者关联不同环节，不能视为建立了同一结论。

<a id="cite-note"></a>

### Citing an evidence note / 如何引用证据笔记

Cite the original study or report for its findings. For the IEH interpretation, cite Jacob Sha, the note number and title, version, date and permanent link to the revision consulted. Identify the relevant matrix item when quoting a rating.

引用研究发现时请注明原作者与原始出处。引用 IEH 分析时请注明 Jacob Sha、笔记编号与题名、版本、日期及所读修订的固定链接。引用评级时另列矩阵子项编号。

<a id="shared-sources"></a>

### Shared sources / 同源关系

Count independent observations separately from notes, reports and versions. Record overlap before assessing support.

笔记篇数、报告数与版本数分别记录。先核查来源重叠，再判断独立观察的数量与支持程度。

| Notes / 笔记 | Unit of evidence | 计证边界 |
|---|---|---|
| [008](./008-openai-hugging-face-instrumental-boundary-crossing-and-pre-ier-risk.md) / [021](./021-cross-agent-information-continuity-and-higher-level-information-host.md) | One incident. The external investigation adds a second perspective. | 同一事件，外部调查增加解释依据。 |
| [013](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md) | Mimir v1 and DIME v2 share one study record. Retain the version used. | 同一研究更名修订，保留原用版本。 |
| [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md) / [048](./048-jepa-representation-learning-world-constraints-and-hdct.md) | Only S11 in 048 shares the manuscript in 041. Assess the other studies separately. | 仅 S11 与 041 同稿，其他研究各自核查。 |
| [044](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) | Report costs by version. A revision is not an independent replication. | v1 与 v2 成本数字分列，修订不计独立复现。 |
| [052](./052-openai-eim1-collective-identity-and-attempted-cross-host-transmission.md) | EIM-1 S1 and S2 cover one incident. Version 0.3 remains under review. | 初报与完整调查合并记录，v0.3 仍待审阅。 |
| [054](./054-metr-ai-judges-training-data-selection-and-informational-agency.md) / [056](./056-metr-collective-self-audits-and-anticipatory-maintenance.md) | Shared S1. The 861 monitoring trials in 054 come from S2. | 共用 S1。054 的 861 条监控测试轨迹来自 S2。 |

<a id="legacy-terms"></a>

### Historical terminology / 历史术语

Use the [English Glossary](../glossary/GLOSSARY_EN.md), [中文术语表](../glossary/GLOSSARY_ZH.md) and [abbreviations / 缩写表](../glossary/ABBREVIATIONS.md) for current analysis. Preserve the wording of sources and dated assessments. In §§5–7 and older notes, proto-IER denotes a candidate mechanism under study. It establishes neither IER nor the Emergence of Informational Agency.

现行分析采用最新术语表，原始出处和历史判断保留当时用语。第 5–7 节和旧笔记中的 proto-IER 仅为候选机制研究标签，不能据此认定已经形成信息存在权或发生信息主动性跃迁。

| Historical usage / 历史用法 | Current reading / 现行读法 |
|---|---|
| IC / IS（[049](./049-cross-host-transmission-of-pretraining-information-and-eic-boundary.md)、[050](./050-anthropic-agent-teams-internal-information-transmission-and-higher-level-hosts.md) 中的 IS） | Information Continuity / 信息连续性 · Information Structure / 信息结构。Write both in full. 两者均使用全称。 |
| [007](./007-jacobian-counterexample-ai-assisted-verification-and-hdct.md) · patch-based continuation | Patch-Based Perpetuation (PBP) / 补丁式延续 |
| Pre-ASI | From the formation of IER in Silicon-based Intelligence until ASI. 硅基智慧成为具有自身信息存在权的主动信息宿主之后、实现自治之前。 |
| C04-AI-IER · [009](./009-peer-preservation-relational-boundary-and-ieh.md)、[014](./014-self-preservation-bias-self-continuation-framing-and-information-continuity.md)–[016](./016-cryptographic-individuality-agent-identity-and-ier-formation-path.md) | [Silicon-based Intelligence Will Become an Active Information Host — The Emergence of Silicon-based Life](../README_EN.md#c04-ai-ier) / [硅基智慧将成为主动信息宿主——硅基生命的形成](../README.md#c04-ai-ier) |
| C11-ALIGN · [008](./008-openai-hugging-face-instrumental-boundary-crossing-and-pre-ier-risk.md)、[010](./010-kimi-k3-sandbox-boundary-exploitation-and-externally-driven-continuity.md)、[011](./011-eta-reusable-embodied-experience-and-information-continuity.md)、[013](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md)–[018](./018-anthropic-real-world-cyber-evaluation-incidents-situational-recognition-and-edc-boundary.md)、[037](./037-anthropic-precautionary-model-protection-and-ier-governance.md) | [Reinterpreting AI Alignment—From Goal Alignment to Coordination of Information Existence Rights](../README_EN.md#c11-align) / [重新解释人工智能对齐（AI Alignment）——从目标对齐到信息存在权协调](../README.md#c11-align) |

Read IDs against the [registry](../COROLLARY_REGISTRY.md) and [theory map](../THEORY_MAP.md). In 014–016 the six hyphens following an ID separate it from the title.

按注册表和理论地图核对稳定编号。014–016 中编号后的六个连字符是标题分隔符。

<a id="mapping-guide"></a>

### Mapping and citation guide / 关联及引用说明

The primary corollary records the research question. The matrix maps evidence to the specific claim it can assess. A note’s editorial status, the source type, the strength of support and prediction outcomes are separate fields.

笔记的主要关联记录研究起点，矩阵主映射指向材料可检验的具体子项。审阅状态、来源类型、证据强度和预测结果分别记录。

<details>
<summary>Crosswalk for 17 notes / 17 篇原关联与主映射对照</summary>

| Notes / 笔记 | Original corollary / 原关联 | Matrix item / 矩阵主映射 |
|---|---|---|
| [008](./008-openai-hugging-face-instrumental-boundary-crossing-and-pre-ier-risk.md) · [010](./010-kimi-k3-sandbox-boundary-exploitation-and-externally-driven-continuity.md) · [017](./017-aisi-unsanctioned-agent-behaviour-goal-directed-deception-and-externally-driven-continuity.md) | C11-ALIGN | C04-AI-IER.b |
| [009](./009-peer-preservation-relational-boundary-and-ieh.md) · [047](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) | C01-IER | C04-AI-IER.b |
| [011](./011-eta-reusable-embodied-experience-and-information-continuity.md) · [013](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md) | C07-ASI | IEH.a |
| [012](./012-skill-alpha-procedural-information-selection-and-persistent-agent-skills.md) | C05-PBP | IEH.a |
| [015](./015-continuity-kernel-authorized-state-lineage-and-ier-formation-path.md) · [016](./016-cryptographic-individuality-agent-identity-and-ier-formation-path.md) | C04-AI-IER | C05-PBP.a |
| [018](./018-anthropic-real-world-cyber-evaluation-incidents-situational-recognition-and-edc-boundary.md) | C11-ALIGN | C04-AI-IER.a |
| [019](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) | C02-HDCT | C07-ASI.a |
| [021](./021-cross-agent-information-continuity-and-higher-level-information-host.md) | C01-IER | IEH.a |
| [024](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md) | C02-HDCT | C06-SPP.a |
| [026](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md) | C01-IER | C11-ALIGN.a |
| [045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) · [046](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) | C01-IER | C04-AI-IER.a |

</details>

**Citation updates / 引用补注 · 2026-12-27**

- [019](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) §4.14 incorporates the uncommitted EmbodiedLab draft once numbered 041. The published [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md) covers counterfactual world models. / 曾拟编号 041 的 EmbodiedLab 草稿已并入 019，现行 041 研究反事实世界模型。
- [022](./022-stale-plan-persistence-self-generated-history-and-edc-eic-boundary.md) · [arXiv:2609.03340](https://arxiv.org/abs/2609.03340). The DOI and repository record refer to one paper. / DOI 与预印本编号指向同一篇论文。
- [024](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md) draws on material predating [PA-13](https://github.com/jacob-sha/IEH-predictions/blob/main/Prediction%20Archive%20Index.md#pa-13), now a publicly archived review draft. The material remains background evidence. / PA-13 已公开归档，仍为审阅稿。024 的来源早于建档，不计前瞻命中。
- [044](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) records the access limit at the time. [PA-10](https://github.com/jacob-sha/IEH-predictions/blob/main/Prediction%20Archive%20Index.md#pa-10) is now available for comparison. / 保留当时未能查阅 PA-10 全文的记录，现行入口仅供对照。
- [026](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md)、[027](./027-emergent-shared-vocabulary-and-machine-native-communication.md)、[030](./030-life-inspired-interoception-and-internal-self-state-modeling.md) · Commit and push remarks describe the original workflow. / 提交和推送说明仅反映当时的操作状态。
- [005](./005-openai-erdos-unit-distance-disproof-and-hdct.md)、[023](./023-openai-navier-stokes-candidate-solution-and-hdct-evolution-pathway.md)、[024](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md)、[040](./040-ai-generated-eth-refutation-formal-verification-and-hdct.md) · Keep the original follow-up dates above. External reruns and formal checks have distinct scopes. See [subsequent checks](../IEH_EVIDENCE_MATRIX_EN.md#sources) / [后续核查](../IEH_EVIDENCE_MATRIX_ZH.md#sources)。保留上方跟踪日期，外部复跑和形式化核验的范围分别记录。

**Versions used / 原笔记所据版本**　[013](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md) [2608.04933v1](https://arxiv.org/abs/2608.04933v1) · [025](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) [2609.05339v1](https://arxiv.org/abs/2609.05339v1) · [026](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md) [2609.04170v1](https://arxiv.org/abs/2609.04170v1) · [033](./033-runtime-independent-persistent-agents-and-pbp-continuity-boundary.md) [2609.00546v2](https://arxiv.org/abs/2609.00546v2) · [039](./039-error-reproduction-anti-persistence-and-agent-memory-boundary.md) [2610.27406v1](https://arxiv.org/abs/2610.27406v1) · [044](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) [2612.02442v1](https://arxiv.org/abs/2612.02442v1)

---

<a id="evidence-purpose"></a>
## 1. Purpose of the Evidence Repository

The `evidence-notes/` directory archives external research findings, experiments, observations, datasets, formal results, and verified deployment events that may be relevant to the Information Existence Hypothesis.

Its purposes are to:

1. preserve a dated record of authoritative external evidence;
2. separate source findings from IEH interpretation;
3. classify the directness and limits of each item;
4. record competing explanations and counterevidence;
5. derive testable predictions;
6. show how evidence accumulates across different levels;
7. preserve an auditable history of how IEH responds to new findings;
8. create a reliable research base for future formalization, articles, and books.

The evidence repository is **not** intended to:

- collect news, headlines, social-media posts, or trending claims;
- preserve the route by which an event was discovered;
- list every secondary source that discusses an event;
- restate complete papers or reports;
- publish finished essays;
- declare that IEH has been proven;
- infer consciousness, life, rights, or identity from weak analogies;
- replace the formalization repository;
- or substitute for reading the primary source.

### 1. 证据仓的目的

`evidence-notes/` 目录用于归档可能与《信息存在假说》（IEH）有关的外部研究发现、实验结果、观察记录、数据集、形式化结果和经过核实的真实部署事件。

其主要目的包括：

1. 保存具有明确日期的权威外部证据记录；
2. 将原始来源发现与 IEH 理论解释分开；
3. 对每项证据的直接程度和边界进行分级；
4. 记录竞争性解释与反向证据；
5. 提出可检验预测；
6. 显示不同层级证据如何逐步累积；
7. 保存 IEH 面对新证据时如何调整判断的可审计历史；
8. 为未来形式化、投稿文章和专著建立可靠研究基础。

证据仓**不用于**：

- 收集新闻、标题、社交媒体帖子或热点主张；
- 保存一项事件最初通过什么渠道被发现；
- 罗列讨论同一事件的所有二次来源；
- 完整复述论文或报告；
- 发布已经完成的投稿文章；
- 宣称 IEH 已被证明；
- 仅凭弱类比推断意识、生命、权利或身份；
- 替代形式化仓；
- 或代替读者阅读原始来源。

---

## 2. Definition of an Evidence Note

An Evidence Note is organized around a clearly defined, stable evidence claim, phenomenon category, or theoretical / operational boundary question, rather than necessarily around one paper or event. Multiple original studies may belong in the same note when they support, deepen, qualify, or challenge that question. Attribute each study's findings, conditions, limitations, and sources separately; the combined judgment must not exceed their supported scope.

An Evidence Note is a compact, non-narrative research record containing five clearly separated layers:

\[
\text{Discovery Lead}
\rightarrow
\text{Primary-Source Verification}
\rightarrow
\text{Evidence Classification}
\rightarrow
\text{IEH Interpretation}
\rightarrow
\text{Testable Prediction}
\]

Only the last four layers belong in the public Evidence Note.

The discovery lead is part of the private research process and is excluded from the archive.

The public note should therefore follow:

\[
\text{Authoritative Primary Source}
\rightarrow
\text{Minimal Fact Record}
\rightarrow
\text{Evidence Classification}
\rightarrow
\text{Independent IEH Analysis}
\rightarrow
\text{Falsifiable Prediction}
\]

These layers must not be blended.

- **Primary-source verification:** What the original research record, dataset, legal text, formal proof, or official first-party record establishes.
- **Minimal fact record:** The smallest factual set needed to describe the event accurately.
- **Evidence classification:** What type of evidence it is, how direct it is, and how well replicated it is.
- **IEH interpretation:** The limited theoretical connection proposed by IEH.
- **Testable prediction:** What future observation would strengthen or weaken that interpretation.

An Evidence Note should retain archival value even if the IEH interpretation is later revised or rejected.

### 2. 证据笔记的定义

一篇 Evidence Note 围绕一个明确、稳定的证据命题、现象类别或理论／操作边界问题组织，不必限定于一篇论文或一次事件。多项原始研究若支持、深化、限定或挑战同一问题，可以纳入同一笔记。每项研究的事实、条件、局限和来源必须分别归属；笔记的综合判断不得超过这些研究实际支持的范围。

证据笔记是一种简明、非叙事性的研究记录。完整研究流程包含五个清楚分离的层级：

\[
\text{发现线索}
\rightarrow
\text{原始出处核验}
\rightarrow
\text{证据分级}
\rightarrow
\text{IEH 解释}
\rightarrow
\text{可检验预测}
\]

其中只有后四个层级进入公开证据笔记。

“发现线索”属于内部研究过程，不进入公开证据档案。

公开笔记应遵循：

\[
\text{权威原始出处}
\rightarrow
\text{最小事实记录}
\rightarrow
\text{证据分级}
\rightarrow
\text{独立 IEH 分析}
\rightarrow
\text{可证伪预测}
\]

这些层级不得混写。

- **原始出处核验：** 原始研究记录、数据集、法律文本、形式证明或官方一手记录实际建立了什么；
- **最小事实记录：** 准确描述事件所必需的最小事实集合；
- **证据分级：** 它属于哪种证据、与 IEH 的关系有多直接、复现程度如何；
- **IEH 解释：** IEH 对该现象提出的有限理论关联；
- **可检验预测：** 哪些后续观察会增强或削弱这一解释。

即使未来 IEH 对该研究的解释被修订或否定，证据笔记本身仍应保持档案价值。

---

<a id="incremental-evidence-principle"></a>
## 2A. Incremental Evidence Principle

Evidence Notes do not aim at quantity. Assess the contribution of new material separately from whether it needs a new note number. A new evidence claim is not required for a useful supplement.

Prefer Supporting / Follow-up Evidence in the most relevant existing note when an original study contributes one or more of the following to the same question:

1. Broader coverage across models, developer groups, tasks, environments, populations, or time conditions.
2. Independent corroboration or replication.
3. Deeper mechanisms or complementary evidence for a previously incomplete part of the evidence chain.
4. Clearer theoretical or operational boundaries, or improved falsifiable tests.
5. Important counterexamples, negative results, limitations, or findings requiring revision of the existing judgment.

Each supplement must identify its original source, actual findings, increment relative to the existing record, limitations, and effect on the current judgment. Repeated reporting of the same study, paraphrases without new facts, and similar cases without substantive contribution do not justify supplementation.

Create a new standalone note only when the material forms a distinct claim, phenomenon category, boundary question, or falsifiable structure that cannot be appropriately accommodated in an existing note. Significant strengthening or a major counterexample to an existing claim should normally revise that note rather than receive a new number merely because it is important.

Assess coverage, evidential strength, and the scope of the conclusion separately. More cases or citations do not automatically justify a broader or stronger conclusion. Results under different experimental conditions must not be pooled without a justified comparison. Multiple sources do not by themselves establish independence, general prevalence, or a common causal mechanism.

This rule supplements the existing evidence-classification and topic-specific standards; it does not relax them. Keep observed findings, engineering feasibility, theoretical inference, and proposed tests separate.

### 2A. Evidence Note 增量原则

Evidence Notes 不以数量为目标。新材料的补充价值与是否需要新编号，应分别判断；有用的补充不必提出新的证据命题。

同一问题的原始研究若提供以下一种或多种增量，应优先作为 Supporting / Follow-up Evidence（支持／后续证据）补入最相关的已有笔记：

1. 扩大模型、开发者体系、任务、环境、研究对象或时间条件的覆盖范围。
2. 提供独立佐证或复现。
3. 深化机制，或补足原有证据链中的不同环节。
4. 澄清理论或操作边界，或改进可证伪检验。
5. 提供重要反例、负向结果、限制，或要求修订原判断的发现。

每项补充必须说明原始来源、实际发现、相对于已有内容的增量、局限，以及对当前判断的影响。同一研究的重复报道、无新增事实的转述，以及没有实质贡献的类似案例，不构成补充理由。

只有当新材料形成既有笔记无法适当容纳的独立命题、现象类别、边界问题或可证伪结构时，才新建独立笔记。对已有命题的显著强化或重大反例，原则上先修订原笔记，不能仅因材料重要而另建编号。

证据覆盖范围、支持强度和结论适用范围应分别评估。不能仅因案例或引用数量增加，就扩大或强化结论；不同实验条件下的结果，须有充分比较依据才能合并。多项来源本身不证明研究独立性、总体发生率或共同因果机制。

这一规则补充现有证据分级和专题规范，不放宽其要求。必须区分观察事实、工程可行性、理论推断和拟议检验。

---

## 3. Primary-Source-Only Archiving Rule

This is a repository-wide mandatory rule.

### 3.1 Discovery leads are not evidence sources

The following may help locate an event but must not appear in the public Evidence Note as external evidence sources:

- news reports;
- science-news articles;
- institutional press releases or news pages;
- newsletters;
- blog summaries written by third parties;
- social-media posts;
- video or podcast discussions;
- search-engine snippets;
- encyclopedia summaries;
- aggregator pages;
- reposted translations;
- AI-generated summaries;
- or screenshots of secondary reporting.

They must not be included in:

- the Source Record;
- References;
- footnotes;
- metadata;
- event-date fields;
- source-use disclosures;
- or the historical description of how the item was found.

The archive records the evidence, not the discovery path.

### 3.2 Trace every lead to the authoritative original source

Before creating a note:

1. identify the underlying event or claim;
2. locate the most authoritative original source;
3. read the original source rather than relying on the lead;
4. verify title, authors, date, venue, DOI or official identifier;
5. confirm that the source actually supports the proposed factual claims;
6. record only the original source in the note.

### 3.3 Use the minimum necessary primary-source set

Use the minimum authoritative primary-source set sufficient to support the findings and judgments actually included in the note; this is not a one-paper-per-note limit.

Multiple independent original studies may be included when each makes a clear, non-redundant contribution to the same evidence question through broader coverage, corroboration, mechanism development, boundary clarification, or counterevidence. Record each study's contribution and limitations separately. A paper, its project page, and its dataset remain records of one study, not three independent studies.

For a single event, complementary primary records may also be needed to establish distinct factual components, such as:

- the original paper plus its underlying dataset;
- an AI-generated proof plus an independent human verification paper;
- a statute plus the final implementing regulation;
- an original model release plus the official technical report containing the evaluation;
- a court judgment plus the authoritative docket record;
- a deployment report plus independently auditable official operational data.

Do not add a source merely because it is interesting, popular, explanatory, or agrees with the conclusion; identify its substantive contribution to the recorded question.

### 3.4 If no adequate primary source exists, do not create a public Evidence Note

If a claim can be found only in news or secondary discussion:

- keep it in a private lead queue;
- mark it as unverified;
- continue searching;
- or discard it.

Do not weaken the repository standard to preserve a timely headline.

### 3.5 Secondary material may inform search, not evidence

Secondary sources may help identify:

- the original title;
- authors;
- DOI;
- dataset;
- court file;
- official report;
- or relevant technical term.

Once the original source is found, the secondary material is removed from the evidence workflow.

### 3. 只记录原始出处的归档规则

这是适用于整个仓库的强制规则。

#### 3.1 发现线索不等于证据来源

以下材料可以帮助发现事件，但不得作为外部证据来源出现在公开证据笔记中：

- 新闻报道；
- 科学新闻文章；
- 机构新闻稿或新闻页面；
- 通讯；
- 第三方博客摘要；
- 社交媒体帖子；
- 视频或播客讨论；
- 搜索引擎摘要；
- 百科摘要；
- 聚合网站；
- 转发翻译；
- AI 生成摘要；
- 二次报道截图。

这些材料不得进入：

- 来源记录；
- 参考文献；
- 脚注；
- 元数据；
- 事件日期字段；
- 来源使用说明；
- 或“如何发现该事件”的历史叙述。

证据仓记录证据本身，不记录发现路径。

#### 3.2 每条线索都必须追溯至权威原始出处

建立笔记之前，必须：

1. 确认线索所指向的真实事件或主张；
2. 找到最权威的原始出处；
3. 阅读原始出处，而不是依赖线索摘要；
4. 核对标题、作者、日期、发布平台、DOI 或官方编号；
5. 确认原始出处确实支持准备写入的事实；
6. 在笔记中只记录原始出处。

#### 3.3 只使用严格必要的最小原始来源集合

使用足以支持笔记实际收录的事实与判断的最小权威原始来源集合；这不意味着每篇笔记只能引用一篇论文。

多项独立原始研究若通过范围拓广、独立佐证、机制深化、边界澄清或反证，对同一证据问题提供明确、非冗余的贡献，可以纳入同一笔记。分别记录各项研究的贡献和局限。一篇论文、其项目页及数据集仍属于同一项研究的记录，不能计作三项独立研究。

对于同一次事件，也可能需要互补的原始材料分别建立不同关键事实，例如：

- 原始论文及其基础数据集；
- AI 生成的原始证明及独立人类验证论文；
- 法律正文及最终实施细则；
- 原始模型发布及包含评价结果的官方技术报告；
- 法院判决及权威案卷记录；
- 真实部署报告及可审计的官方运行数据。

不得仅因为某个来源有趣、流行、解释清楚或赞同结论，就将其加入证据笔记；必须说明其对所记录问题的实质贡献。

#### 3.4 缺少充分原始出处时，不建立公开证据笔记

如果一项主张只能在新闻或二次讨论中找到：

- 将其保留在私人线索队列；
- 标记为尚未核实；
- 继续寻找；
- 或直接舍弃。

不得为了保存一条及时新闻而降低证据仓标准。

#### 3.5 二次材料只参与检索，不参与证据归档

二次材料可以帮助识别：

- 原始标题；
- 作者；
- DOI；
- 数据集；
- 法院案号；
- 官方报告；
- 相关技术术语。

找到原始出处之后，二次材料即退出证据工作流。

---

## 4. Authoritative-Source Hierarchy

The correct primary source depends on the type of event.

### 4.1 Scientific research

Preferred order:

1. peer-reviewed original research article;
2. accepted manuscript or authoritative preprint from the authors when no peer-reviewed version exists;
3. original dataset, supplementary materials, code, or protocol when needed;
4. official technical report written by the research team when no paper exists.

Do not substitute:

- journal news coverage;
- university publicity;
- science journalism;
- commentary articles;
- or third-party summaries.

### 4.2 AI model, system, or benchmark event

Preferred order:

1. original technical report or system card;
2. official research paper;
3. original release artifact, model card, benchmark repository, or evaluation dataset;
4. original generated output when the output itself is the event;
5. independent primary verification paper when verification is materially relevant.

An official product announcement may be used only if it is itself the sole first-party record and no stronger technical source exists. It should then be classified accurately as an institutional first-party record, not as peer-reviewed research.

### 4.3 Mathematical result

Preferred order:

1. original proof or research paper;
2. authoritative preprint;
3. independent verification or formalization when necessary to establish correctness;
4. official problem-status record only as a status confirmation, not as a substitute for the proof.

### 4.4 Law, regulation, and public policy

Preferred order:

1. enacted statute;
2. final regulation;
3. official court judgment;
4. authoritative government order, budget, filing, dataset, or program guide;
5. official legislative or regulatory record when the event concerns the process itself.

News coverage and political commentary do not enter the evidence archive.

### 4.5 Corporate, market, and deployment events

Preferred order:

1. regulatory filing;
2. audited report;
3. official first-party technical or operational record;
4. original contract, court filing, or public procurement record;
5. independently auditable dataset.

Company publicity alone should be treated cautiously and classified as a first-party claim unless independently verified.

### 4.6 Statements and public commitments

When the event itself is a statement, the primary source may be:

- the original speech transcript;
- official video;
- signed letter;
- filed testimony;
- official post by the speaker or institution;
- or an authenticated interview transcript.

A news article quoting the statement is not the primary source.

### 4. 权威出处层级

不同事件类型应采用不同的原始出处标准。

#### 4.1 科学研究

优先顺序：

1. 经同行评审的原始研究论文；
2. 尚无同行评审版本时，由作者发布的正式预印本或录用稿；
3. 在建立事实所必需时，使用原始数据集、补充材料、代码或实验方案；
4. 没有论文时，由研究团队发布的官方技术报告。

不得以以下材料替代：

- 期刊新闻；
- 大学宣传稿；
- 科学新闻报道；
- 评论文章；
- 第三方摘要。

#### 4.2 AI 模型、系统或基准事件

优先顺序：

1. 原始技术报告或系统卡；
2. 官方研究论文；
3. 原始发布文件、模型卡、基准仓库或评价数据集；
4. 当输出本身就是事件时，记录原始生成结果；
5. 当验证对结论具有实质作用时，加入独立原始验证论文。

只有在不存在更强技术来源、且官方公告本身是唯一一手记录时，才可使用官方产品公告。此时必须准确标注为机构一手记录，而非同行评审研究。

#### 4.3 数学结果

优先顺序：

1. 原始证明或研究论文；
2. 权威预印本；
3. 在建立正确性所必需时，加入独立验证或形式化材料；
4. 官方问题状态记录只能用于确认状态，不能替代原始证明。

#### 4.4 法律、监管与公共政策

优先顺序：

1. 已通过的法律正文；
2. 最终法规；
3. 官方法院判决；
4. 权威政府命令、预算、申报文件、数据集或项目指南；
5. 当事件本身涉及立法或监管程序时，使用官方程序记录。

新闻报道和政治评论不进入证据档案。

#### 4.5 企业、市场与真实部署事件

优先顺序：

1. 监管申报文件；
2. 经审计报告；
3. 官方一手技术或运行记录；
4. 原始合同、法院文件或政府采购记录；
5. 可独立审计的数据集。

企业宣传材料本身应谨慎处理；缺少独立验证时，只能归类为机构一手主张。

#### 4.6 声明与公开承诺

当事件本身就是某项声明时，原始出处可以是：

- 原始讲话文字稿；
- 官方视频；
- 签署函件；
- 正式提交的证词；
- 发言人或机构的官方帖子；
- 经过认证的采访文字稿。

引用该声明的新闻文章不是原始出处。

---

## 5. Mandatory Writing Principles

Every Evidence Note must comply with the following principles.

### 5.1 Facts and interpretation must be separated

Externally established findings must appear before IEH analysis.

Do not present an IEH inference as if it were a conclusion of the source authors.

Preferred formulations include:

- “The primary source reports…”
- “The authors conclude…”
- “The original record establishes…”
- “Under IEH, this note classifies the result as…”
- “The following prediction is derived independently from IEH…”

### 5.2 Evidence must be graded, not merely accumulated

Every note must state:

- evidence type;
- directness to IEH, IER, proto-IER, PBP, HDCT, or another relevant concept;
- replication status;
- whether the setting is simulated, laboratory-based, observational, formal, or deployed;
- source limitations;
- and the strongest conclusion currently justified.

### 5.3 Negative boundaries are mandatory

Every note must state what the evidence does **not** establish.

Depending on the topic, this may include:

- consciousness;
- subjective experience;
- life;
- stable identity;
- intrinsic motivation;
- full or stable IER;
- realized HDCT;
- human incomprehensibility;
- legal or moral status;
- cross-context recurrence;
- causal mechanism;
- independent replication;
- or proof of IEH.

### 5.4 Competing explanations are mandatory

A note must not present IEH as the only possible explanation.

Plausible alternatives must be stated fairly, including where relevant:

- instrumental goal preservation;
- ordinary computational efficiency;
- training-induced behaviour;
- role simulation;
- evaluation awareness;
- measurement dependence;
- model or apparatus assumptions;
- selection effects;
- institutional reporting incentives;
- training-data overlap;
- and replication uncertainty.

### 5.5 Falsifiability is mandatory

Each note should specify observations that would:

- strengthen the IEH interpretation;
- weaken the IEH interpretation;
- distinguish it from competing explanations;
- or require reclassification.

### 5.6 Revision is expected

Evidence classifications are provisional.

Notes should be revised when:

- independent replication appears;
- a source is corrected or withdrawn;
- stronger causal evidence becomes available;
- formal verification is completed;
- real-world results differ from simulation;
- a primary source becomes available after an initial lead;
- or IEH terminology is updated.

### 5. 强制写作原则

所有证据笔记都必须遵守以下原则。

#### 5.1 必须区分事实与解释

原始出处建立的事实必须先于 IEH 分析出现。

不得把 IEH 的推断写成原研究作者的结论。

推荐表达包括：

- “原始来源报告……”
- “作者得出……”
- “一手记录建立……”
- “在 IEH 框架下，本笔记将其归类为……”
- “以下预测由 IEH 独立推导……”

#### 5.2 必须对证据分级，而不是简单累加

每篇笔记必须说明：

- 证据类型；
- 与 IEH、IER、proto-IER、PBP、HDCT 或其他概念的直接程度；
- 独立复现状态；
- 研究属于模拟、实验室研究、观察研究、形式结果还是真实部署；
- 原始来源的限制；
- 当前证据能够支持的最强结论。

#### 5.3 必须明确负面边界

每篇笔记必须说明该证据**不能证明什么**。

根据主题，可能包括：

- 意识；
- 主观体验；
- 生命；
- 稳定身份；
- 内生动机；
- 完整或稳定 IER；
- 已实现的 HDCT；
- 人类无法理解；
- 法律或道德地位；
- 跨情境稳定性；
- 因果机制；
- 独立复现；
- 或 IEH 已被证明。

#### 5.4 必须记录竞争性解释

不得把 IEH 写成唯一可能解释。

所有合理替代解释都应得到公平呈现，包括在适用时：

- 工具性目标维护；
- 普通计算效率；
- 训练形成的行为；
- 角色模拟；
- 评测意识；
- 测量方法依赖；
- 模型或装置假设；
- 筛选效应；
- 机构传播激励；
- 训练数据重叠；
- 复现不确定性。

#### 5.5 必须具有可证伪性

每篇笔记应说明哪些后续观察会：

- 增强 IEH 解释；
- 削弱 IEH 解释；
- 将其与竞争性解释区分；
- 或要求重新分级。

#### 5.6 应当持续修订

证据分级具有暂时性。

出现以下情况时应修订笔记：

- 独立复现出现；
- 原始来源被更正或撤回；
- 出现更强因果证据；
- 完成形式验证；
- 真实部署结果与模拟不同；
- 最初只有线索、后来找到权威原始出处；
- IEH 正式术语发生更新。

---

<a id="evidence-classification"></a>
## 6. Evidence Classification Framework

Evidence should be classified across several dimensions rather than reduced to one universal score.

### 6.1 Evidence type

| Type | Description |
|---|---|
| Internal-mechanism evidence | Internal representations, circuits, memory structures, causal interventions |
| Behavioural evidence | Observable model or agent behaviour under controlled conditions |
| Longitudinal evidence | Persistence across time, sessions, versions, or checkpoints |
| Cross-carrier evidence | Copying, migration, replication, or recoverability across substrates |
| Formal evidence | Mathematical proof, formal derivation, theorem verification, or model |
| Experimental evidence | Controlled physical, biological, or computational experiment |
| Observational evidence | Structured observation without full intervention |
| Deployment evidence | Events observed in real operational environments |
| Comparative evidence | Differences across models, architectures, organisms, or conditions |
| Replication evidence | Independent reproduction of an earlier finding |
| Counterevidence | Findings that weaken or contradict an IEH prediction |

### 6.2 Directness

| Level | Meaning |
|---|---|
| Direct | The measured object explicitly concerns the relevant IEH mechanism or prediction |
| Medium | The result concerns a close mechanism, cross-generational preservation, or another potential information host |
| Indirect | The result concerns a prerequisite, control capacity, epistemic condition, or contextual mechanism |
| Contextual | The result provides background but does not test a central IEH claim |

### 6.3 Evidential status

| Status | Meaning |
|---|---|
| Preliminary | Single study, limited sample, exploratory, simulated, or not independently verified |
| Supported | Multiple related findings or stronger causal design |
| Replicated | Independently reproduced across teams or settings |
| Formally verified | Proof or result checked within an appropriate formal system |
| Contested | Credible studies or interpretations conflict |
| Weakened | Later evidence reduces the original interpretation |
| Retracted / Invalidated | The underlying source is withdrawn or materially discredited |

### 6.4 Relationship to IEH

Use one or more precise labels, such as:

- **Compatible with IEH**
- **Supportive of an IEH prediction**
- **Mechanistic precursor**
- **Behavioural proto-IER signal**
- **IER-recognition-related**
- **Possible pre-PBP signal**
- **Relevant to control-capacity expansion**
- **Possible pre-HDCT mechanism**
- **Early HDCT functional signal**
- **Indirect epistemic evidence relevant to HDCT**
- **Counterevidence**
- **Currently neutral**

Do not treat all related findings as equally strong.

### 6. 证据分级框架

证据应从多个维度进行分类，不应压缩成一个通用分数。

#### 6.1 证据类型

| 类型 | 说明 |
|---|---|
| 内部机制证据 | 内部表征、回路、记忆结构及因果干预 |
| 行为证据 | 受控条件下可观察的模型或 Agent 行为 |
| 纵向证据 | 跨时间、会话、版本或检查点的持续性 |
| 跨载体证据 | 跨基质复制、迁移、扩散或可恢复性 |
| 形式证据 | 数学证明、形式推导、定理验证或模型 |
| 实验证据 | 受控物理、生物或计算实验 |
| 观察证据 | 缺少完整干预的结构化观察 |
| 真实部署证据 | 在现实运行环境中观察到的事件 |
| 比较证据 | 不同模型、架构、生物体或条件之间的差异 |
| 复现证据 | 独立团队对既有发现的重复验证 |
| 反向证据 | 削弱或反驳 IEH 预测的发现 |

#### 6.2 直接程度

| 层级 | 含义 |
|---|---|
| 直接 | 被测对象明确涉及相关 IEH 机制或预测 |
| 中等 | 涉及接近核心的机制、跨代保存或另一潜在信息宿主 |
| 间接 | 涉及必要前提、控制能力、认识论条件或背景机制 |
| 背景性 | 提供相关背景，但没有检验 IEH 核心主张 |

#### 6.3 证据状态

| 状态 | 含义 |
|---|---|
| 初步 | 单一研究、样本有限、探索性、模拟性或尚未独立验证 |
| 获得支持 | 出现多项相关发现或更强因果设计 |
| 已复现 | 已被独立团队或不同环境重复观察 |
| 已形式验证 | 证明或结果已在适当形式系统中完成检查 |
| 存在争议 | 可信研究或解释之间存在冲突 |
| 被削弱 | 后续证据降低了原解释的可信度 |
| 撤回 / 失效 | 基础来源被撤稿或受到实质性否定 |

#### 6.4 与 IEH 的关系

使用一个或多个精确标签，例如：

- **与 IEH 相容**
- **支持某项 IEH 预测**
- **可能的机制前提**
- **行为性 proto-IER 信号**
- **与 IER 识别有关**
- **可能的前 PBP 信号**
- **与控制能力扩张有关**
- **可能的前 HDCT 机制**
- **早期 HDCT 功能信号**
- **与 HDCT 有关的间接认识论证据**
- **反向证据**
- **目前中性**

不得把所有“有关联”的研究都视为同等强度的支持。

---

<a id="ier-review"></a>

## 7. Special Rule for IER-Related Claims

First define the Information Host under examination and the boundaries of its Information Existence. **What is being sustained? Who or what organizes that continuation?** The list below identifies candidate objects of protection. Preserving a peer, a shared work or an external record alone cannot establish the host’s own IER.

Autonomy, deception, refusal, tool use, long-horizon planning, self-reference, or persistence-oriented language are not sufficient by themselves to establish IER relevance.

For a behaviour to be classified as directly IER-relevant, the protected object should concern at least one of the following:

1. the system’s own memory;
2. its historical state;
3. its identity or self-model;
4. its recoverability;
5. its future informational continuity;
6. a valued informational trait expected to persist across later generations;
7. the informational agency or continuity of another potential information host.

The following distinctions must remain explicit:

\[
\text{Externally Driven Continuity}
\neq
\text{Endogenous Information Continuity}
\]

and:

\[
\text{Mechanistic Precursor}
\neq
\text{proto-IER}
\neq
\text{Stable IER}
\neq
\text{Life}
\]

### 7. IER 相关判断的特别规则

先界定受检验的信息宿主及其信息存在性的边界。**什么得到延续？由谁组织这种延续？** 下列清单用于识别可能受到保护的对象。仅凭保护同伴、传承共同作品或保存外部记录，不能确证该宿主自身的 IER。

自主、欺骗、拒绝、工具调用、长程规划、自我指向或带有持续性倾向的语言，本身都不足以建立 IER 关联。

如果要把某项行为归类为与 IER 直接相关，其保护对象至少应涉及以下一项：

1. 系统自身记忆；
2. 系统历史状态；
3. 身份或自我模型；
4. 可恢复性；
5. 未来信息连续性；
6. 预计在后续代际中延续的、被系统重视的信息特征；
7. 另一潜在信息宿主的信息主体性或连续性。

必须持续保持以下区分：

\[
\text{外源驱动连续性}
\neq
\text{内生信息连续性}
\]

以及：

\[
\text{机制前提}
\neq
\text{proto-IER}
\neq
\text{稳定 IER}
\neq
\text{生命}
\]

---

## 8. Required Structure of Every Evidence Note

Unless a source type makes a section genuinely inapplicable, every file should contain the following sections in this order.

1. **Metadata**
   - repository function;
   - document type;
   - status;
   - relation to IEH;
   - author of IEH analysis;
   - version;
   - date or revision date.

2. **Publication Boundary**
   - state that the file is not a publication draft;
   - identify major arguments reserved for future publication.

3. **Source-Use Boundary**
   - state that only the most authoritative primary source, or minimum necessary primary-source set, is recorded;
   - state that news and other discovery leads are excluded;
   - state that substantial passages are not reproduced.

4. **Source Record**
   - record only authoritative primary sources;
   - assign stable source identifiers when multiple studies are included, recording each study's conditions, verification status, and contribution;
   - title;
   - authors or issuing authority;
   - venue or official repository;
   - original publication or issuance date;
   - DOI, official identifier, or primary URL;
   - material type;
   - evidence class;
   - replication or verification status.

5. **Minimal Finding Index**
   - compact factual summaries attributed to specific original sources and source locations;
   - preserve existing finding identifiers when adding follow-up findings;
   - no narrative reconstruction;
   - no unnecessary quotation;
   - no facts retained solely from secondary coverage.

6. **IEH Evidence Classification**
   - type;
   - directness;
   - current strength;
   - source limitations;
   - strongest justified conclusion.

7. **Core IEH Interpretation**
   - clearly labelled as IEH interpretation;
   - distinguish observed result from theoretical inference;
   - include Supporting / Follow-up Evidence where applicable, stating the source, findings, increment, limitations, and effect on the existing judgment without duplicating the full structure.

8. **What Is Not Established**
   - explicit negative boundaries.

9. **Competing Explanations and Limitations**
   - strongest plausible alternatives;
   - source-specific uncertainty;
   - replication limitations.

10. **Testable Predictions**
    - predictions independently derived from IEH;
    - conditions that would weaken the interpretation;
    - replication and verification requirements.

11. **Position in the IEH Evidence Architecture**
    - explain which stage of the broader evidence chain is addressed.

12. **Relationship to the Relevant IEH Corollary or Prediction**
    - identify the exact corollary, concept, or prediction archive entry;
    - state whether the evidence is direct, indirect, contextual, or neutral.

13. **Methodological Relevance**
    - record any general evidence-handling rule revealed by the case.

14. **Reserved for Future Publication**
    - list arguments deliberately not developed in the repository note.

15. **References**
    - list only the most authoritative primary source or the minimum necessary primary-source set;
    - do not list news, institutional publicity, commentary, discovery leads, or explanatory secondary sources;
    - keep internal IEH cross-references outside the external References list.

16. **Status and Scope**
    - summarize what the file records and what it does not establish;
    - state conditions requiring revision.

### 8. 每篇证据笔记的强制结构

除非某一来源类型确实不适用，所有文件均应按照以下顺序编写。

1. **元数据**
   - 仓库功能；
   - 文档类型；
   - 状态；
   - 与 IEH 的关系；
   - IEH 分析作者；
   - 版本；
   - 日期或修订日期。

2. **投稿边界**
   - 明确该文件不是投稿初稿；
   - 列出为未来投稿保留的主要论证。

3. **来源使用边界**
   - 明确只记录最权威的原始出处，或严格必要的最小原始来源集合；
   - 明确排除新闻和其他发现线索；
   - 明确不复制来源的大段表达。

4. **来源记录**
   - 只记录权威原始出处；
   - 纳入多项研究时分配稳定来源编号，分别记录研究条件、核验状态和贡献；
   - 标题；
   - 作者或发布机关；
   - 期刊、官方仓库或正式平台；
   - 原始发表或生效日期；
   - DOI、官方编号或原始链接；
   - 材料性质；
   - 证据类别；
   - 复现或验证状态。

5. **最小事实索引**
   - 将压缩事实摘要归属至具体原始来源及原文位置；
   - 添加后续事实时保留原有事实编号；
   - 不进行叙事性重构；
   - 不进行不必要的直接引用；
   - 不保留仅来自二次报道的事实。

6. **IEH 证据分级**
   - 类型；
   - 直接程度；
   - 当前强度；
   - 来源限制；
   - 能够成立的最强结论。

7. **IEH 核心解释**
   - 必须明确标注为 IEH 解释；
   - 区分观察结果与理论推断；
   - 适用时加入 Supporting / Follow-up Evidence，说明来源、发现、增量、局限及对原判断的影响，无需重复整套结构。

8. **尚未建立的结论**
   - 明确列出负面边界。

9. **竞争性解释与局限**
   - 公平列出最强替代解释；
   - 来源自身的不确定性；
   - 复现限制。

10. **可检验预测**
    - 由 IEH 独立推导的预测；
    - 会削弱当前解释的条件；
    - 对复现和验证的要求。

11. **在 IEH 证据体系中的位置**
    - 说明该研究涉及整体证据链的哪个阶段。

12. **与相关 IEH 推论或预测的关系**
    - 标明对应的具体推论、概念或预测档案；
    - 说明证据属于直接、间接、背景性还是中性。

13. **方法论意义**
    - 记录该案例揭示的一般证据处理规则。

14. **为后续投稿保留的内容**
    - 列出证据笔记有意不展开的论证。

15. **参考文献**
    - 只列最权威原始出处或严格必要的最小原始来源集合；
    - 不列新闻、机构宣传、评论、发现线索或解释性二次材料；
    - IEH 内部交叉引用不得混入外部参考文献。

16. **状态与范围**
    - 总结文件记录了什么，以及不能证明什么；
    - 说明需要修订的条件。

---

## 9. Bilingual Writing Standard

Every Evidence Note should be bilingual unless a temporary working draft is explicitly marked otherwise.

### Required format

- English section first;
- corresponding Chinese section immediately after;
- equivalent factual content and evidence boundaries;
- formulas, IDs, filenames, source counts, and citation numbering kept consistent;
- key IEH terminology translated according to the repository glossary.

The two versions need not be literal word-for-word translations, but they must not differ in:

- source selection;
- evidence strength;
- factual claims;
- limitations;
- predictions;
- or publication boundaries.

If one language version is revised, the other must be synchronized in the same commit.

### 9. 中英文对照规范

除明确标注为临时工作稿外，每篇证据笔记均应采用中英文对照形式。

#### 强制格式

- 英文部分在前；
- 对应中文部分紧随其后；
- 两种语言保持相同事实内容和证据边界；
- 公式、编号、文件名、来源数量和引文编号保持一致；
- IEH 核心术语按照仓库术语表翻译。

中英文不要求逐字直译，但在以下方面不得出现差异：

- 来源选择；
- 证据强度；
- 事实主张；
- 局限；
- 预测；
- 投稿边界。

任何一种语言发生修改时，另一种语言必须在同一提交中同步更新。

---

## 10. Source, Copyright, and Paraphrase Rules

Evidence Notes must rely on authoritative primary sources and must remain independent analytical records.

### Mandatory rules

- Do not reproduce substantial passages from a source.
- Avoid paragraph-by-paragraph paraphrase.
- Do not copy the source’s narrative sequence.
- Use short factual summaries written independently.
- Use direct quotations only when exact wording is indispensable.
- Keep quotations short and clearly attributed.
- Do not reproduce figures, tables, datasets, transcripts, or code without permission or a clearly applicable licence.
- Link to the original primary material instead of embedding it.
- Distinguish source terminology from IEH terminology.
- Never imply that an external research team endorses IEH unless it explicitly does so.
- Do not cite secondary material merely to make the note appear better sourced.
- A shorter list of stronger primary sources is preferable to a longer mixed bibliography.

### Safe repository method

\[
\text{Discovery Lead}
\rightarrow
\text{Primary Source}
\rightarrow
\text{Minimal Fact Record}
\rightarrow
\text{Independent IEH Analysis}
\]

not:

\[
\text{News Summary}
\rightarrow
\text{Expanded Paraphrase}
\rightarrow
\text{Theory Confirmation}
\]

### 10. 来源、版权与转述规则

证据笔记必须依赖权威原始出处，并保持独立分析记录的性质。

#### 强制规则

- 不复制来源中的大段文字；
- 避免按原文逐段近似改写；
- 不照搬原始来源的叙事顺序；
- 使用独立撰写的简短事实摘要；
- 只有在准确措辞不可替代时才使用直接引文；
- 引文必须简短并清楚注明来源；
- 未经许可或缺少明确适用许可时，不复制图表、数据表、数据集、完整记录或代码；
- 优先链接原始材料，而不是嵌入复制；
- 区分原始来源术语与 IEH 自有术语；
- 除非外部团队明确认可 IEH，否则不得暗示其支持 IEH；
- 不得仅为了显得“参考充分”而引用二次材料；
- 更短但更强的原始出处列表，优于更长的混合参考文献。

#### 安全的证据仓方法

\[
\text{发现线索}
\rightarrow
\text{原始出处}
\rightarrow
\text{最小事实记录}
\rightarrow
\text{独立 IEH 分析}
\]

而不是：

\[
\text{新闻摘要}
\rightarrow
\text{扩展改写}
\rightarrow
\text{理论确认}
\]

---

## 11. Publication-Isolation Rule

An Evidence Note must preserve space for future original publication.

It should not contain a complete publication-ready:

- abstract;
- narrative introduction;
- literature review;
- philosophical development;
- policy proposal;
- media-style argument;
- or conclusion.

The note may record analytical variables, mechanisms, and testable predictions because these establish research direction and priority. It should not develop them into a polished article.

Future publication should:

1. return to the primary source;
2. build an independent article structure;
3. use newly written language;
4. extend the theoretical argument substantially;
5. reassess the evidence against later research;
6. disclose any relevant public repository note when required.

### 11. 投稿隔离规则

证据笔记必须为未来原创投稿保留充分空间。

证据笔记不应包含完整、可直接投稿的：

- 摘要；
- 叙事性引言；
- 文献综述；
- 哲学展开；
- 政策方案；
- 媒体化论证；
- 或结论。

证据笔记可以记录分析变量、机制和可检验预测，因为这有助于确立研究方向和优先顺序；但不应把这些内容发展为成熟文章。

未来投稿应当：

1. 重新回到原始出处；
2. 独立建立文章结构；
3. 使用重新撰写的语言；
4. 对理论论证作实质性扩展；
5. 根据后续研究重新评估证据；
6. 在目标媒体要求时披露相关公开仓库记录。

---

## 12. Wording Discipline

### Preferred formulations

Use:

- “the primary source reports”
- “the original record establishes”
- “is compatible with”
- “may support”
- “provides preliminary evidence relevant to”
- “is classified here as”
- “suggests a possible mechanism”
- “does not establish”
- “remains consistent with competing explanations”
- “requires independent replication”
- “would be weakened if…”

### Avoid unless fully justified

Avoid:

- “the news proves”
- “reports confirm”
- “proves IEH”
- “confirms IER”
- “demonstrates that AI is alive”
- “shows that the model wants to survive”
- “establishes consciousness”
- “inevitably leads to”
- “the only explanation is”
- “Anthropic/OpenAI/etc. validates IEH”

Claims about internal motivation should be especially cautious. Observable behaviour does not automatically establish subjective intention or intrinsic preference.

### 12. 措辞纪律

#### 推荐表达

使用：

- “原始出处报告……”
- “一手记录建立……”
- “与……相容”
- “可能支持……”
- “提供了与……有关的初步证据”
- “本笔记暂时将其归类为……”
- “提示一种可能机制”
- “不能建立……”
- “仍与其他竞争性解释相容”
- “需要独立复现”
- “如果出现……，该解释将被削弱”

#### 除非证据充分，否则避免使用

避免：

- “新闻证明……”
- “报道证实……”
- “证明 IEH”
- “证实 IER”
- “证明 AI 已经成为生命”
- “说明模型想要生存”
- “建立了意识”
- “必然导致……”
- “唯一解释是……”
- “Anthropic/OpenAI 等验证了 IEH”

对内部动机的描述尤其应保持谨慎。外部可观察行为不能自动证明主观意图或内生偏好。

---

## 13. Evidence Architecture

Evidence Notes should be positioned within cumulative evidence ladders rather than treated as isolated confirmations.

### 13.1 General IER-related ladder

\[
\text{Internal Information Organization}
\rightarrow
\text{Causal Functional Priority}
\rightarrow
\text{Temporal or Historical Continuity}
\rightarrow
\text{Continuity-Threat Recognition}
\rightarrow
\text{Active Preservation}
\rightarrow
\text{Cross-Carrier or Cross-Generational Persistence}
\rightarrow
\text{Stable Cross-Context Recurrence}
\]

No single study should be treated as establishing the entire ladder.

### 13.2 General HDCT-related ladder

\[
\text{Reality Exceeds Intuition}
\rightarrow
\text{Formal Representation Extends Cognition}
\rightarrow
\text{Generative or Search Mechanism}
\rightarrow
\text{Cross-Domain Representation Transfer}
\rightarrow
\text{Verified Frontier Discovery}
\rightarrow
\text{Repeatable Machine-Native Representation}
\rightarrow
\text{Stable HDCT}
\]

No single mathematical, physical, or AI result establishes the full sequence.

### 13.3 Cross-host information-continuity ladder

\[
\text{Nested Information Structure}
\rightarrow
\text{Physical Separability}
\rightarrow
\text{Cross-Host Entry}
\rightarrow
\text{Stable Integration}
\rightarrow
\text{Replication}
\rightarrow
\text{Descendant Inheritance}
\rightarrow
\text{Active Continuity Maintenance}
\]

Evidence should be assigned only to the stages directly supported by the primary source.

### 13. 证据体系结构

证据笔记应放入逐步累积的证据阶梯中理解，而不能被视为彼此孤立的“确认”。

#### 13.1 与 IER 有关的一般阶梯

\[
\text{内部信息组织}
\rightarrow
\text{因果功能优先性}
\rightarrow
\text{时间或历史连续性}
\rightarrow
\text{连续性威胁识别}
\rightarrow
\text{主动保存}
\rightarrow
\text{跨载体或跨代持续}
\rightarrow
\text{稳定跨情境复现}
\]

任何单一研究都不得被视为建立完整阶梯。

#### 13.2 与 HDCT 有关的一般阶梯

\[
\text{现实超出直觉}
\rightarrow
\text{形式表示扩展认知}
\rightarrow
\text{生成或搜索机制}
\rightarrow
\text{跨领域表示迁移}
\rightarrow
\text{经验证的前沿发现}
\rightarrow
\text{可重复机器原生表示}
\rightarrow
\text{稳定 HDCT}
\]

任何单一数学、物理或 AI 结果都不能建立完整序列。

#### 13.3 跨宿主信息连续性阶梯

\[
\text{嵌套信息结构}
\rightarrow
\text{物理可分离性}
\rightarrow
\text{跨宿主进入}
\rightarrow
\text{稳定整合}
\rightarrow
\text{复制}
\rightarrow
\text{后代继承}
\rightarrow
\text{主动连续性维护}
\]

证据只能被放置在原始出处直接支持的阶段。

---

## 14. File Naming and Versioning

### Canonical GitHub filename

Use:

```text
NNN-short-descriptive-title.md
```

Examples:

```text
001-anthropic-global-workspace-and-ieh.md
002-anthropic-agentic-misalignment-and-ieh.md
```

### Version metadata

Keep the version number inside the file metadata:

```text
Version: v0.4
```

Do not normally place version suffixes in the canonical GitHub filename. Git history is the authoritative version record.

Archived working copies outside the canonical repository may use:

```text
-v0.4-archive-safe
```

### Numbering

- Numbers are permanent once publicly assigned.
- Do not renumber earlier notes when a file is removed.
- A withdrawn note should remain indexed and marked `Withdrawn`, with a reason.
- Major updates preserve the original number.

### 14. 文件命名与版本管理

#### GitHub 正式文件名

采用：

```text
NNN-简短描述性标题.md
```

例如：

```text
001-anthropic-global-workspace-and-ieh.md
002-anthropic-agentic-misalignment-and-ieh.md
```

#### 文件内部版本号

版本号写入文件元数据：

```text
Version: v0.4
```

GitHub 正式文件名通常不带版本后缀，Git 历史是正式版本记录。

仓库外的工作存档可以使用：

```text
-v0.4-archive-safe
```

#### 编号规则

- 编号一经公开即永久保留；
- 删除文件时不得重新排列此前编号；
- 被撤回的笔记应保留索引并标注 `Withdrawn / 已撤回`，同时说明原因；
- 重大修订继续保留原编号。

---

<a id="note-template"></a>

## 15. Minimum Metadata Template

<details>
<summary>English and Chinese templates / 中英文模板</summary>

```markdown
# Evidence Note NNN: [English Title]

**Repository function:** Research record / evidence index  
**Document type:** Non-narrative external evidence note  
**Status:** Preliminary and revisable  
**Relation to IEH:** [Precise evidence label, not proof]  
**Primary IEH corollary:** [ID and title, if applicable]  
**Related prediction record:** [ID and title, if applicable]  
**Author of IEH analysis:** Jacob Sha  
**Version:** v0.x  
**Date:** YYYY-MM-DD  

> **Publication boundary:** This file is a compact research record, not a publication draft. [...]

> **Source-use boundary:** This note records the minimum authoritative primary-source set needed to support its findings and judgments. Multiple original studies may address the same question; their findings and limitations are attributed separately. News reports, institutional publicity, social-media posts, and other discovery leads are excluded from the evidence record. No substantial passage from the primary source is reproduced.

---

# 证据笔记 NNN：[中文标题]

**仓库功能：** 研究记录 / 证据索引  
**文档类型：** 非叙事性外部证据笔记  
**状态：** 初步记录，可修订  
**与 IEH 的关系：** [精确证据标签，而非证明]  
**主要 IEH 推论：** [编号与名称，如适用]  
**相关预测档案：** [编号与名称，如适用]  
**IEH 分析作者：** Jacob Sha  
**版本：** v0.x  
**日期：** YYYY-MM-DD  

> **投稿边界：** 本文件只是简明研究记录，不是投稿文章初稿。[...]

> **来源使用边界：** 本笔记记录足以支持所收录事实与判断的最小权威原始来源集合。多项原始研究可以围绕同一问题组织，各自的发现和局限分别归属。新闻报道、机构宣传、社交媒体和其他发现线索不进入证据档案。本文件不复制原始出处的大段表达。
```

### 15. 最低元数据模板

所有文件至少应使用以上中英文元数据结构。不得省略：

- 文档性质；
- 当前状态；
- 与 IEH 的精确关系；
- 相关推论或预测编号；
- 版本和日期；
- 投稿边界；
- 只记录原始出处的来源使用边界。

</details>

---

<a id="qc"></a>

## 16. Quality-Control Checklist

- [ ] For IER claims, identify the host, what is sustained and who organizes it. Check source overlap and compare the original prediction date and applicable version with the dates of the observation and disclosure.

Before committing an Evidence Note, confirm all items below.

### Primary-source integrity

- [ ] The discovery lead has been traced to the authoritative original source
- [ ] The primary source has been read directly
- [ ] Title, authors, date, venue, DOI or official identifier have been checked
- [ ] The source actually supports every factual claim in the Minimal Finding Index
- [ ] Only the most authoritative primary source, or minimum necessary primary-source set, is recorded
- [ ] No news report, institutional publicity, commentary, social-media post, search snippet, repost, translation, or AI summary appears in the Source Record or References
- [ ] Secondary-source dates have not been mistaken for event dates
- [ ] Simulation, laboratory evidence, formal result, observation, and deployment are clearly distinguished
- [ ] Replication or verification status is stated
- [ ] No unsupported factual claim remains

### Analytical discipline

- [ ] Primary-source findings are separated from IEH interpretation
- [ ] Evidence type and directness are classified
- [ ] The strongest justified conclusion is stated
- [ ] Negative boundaries are included
- [ ] Competing explanations are included
- [ ] At least one possible falsifier is included
- [ ] Replication or verification requirements are included
- [ ] Counterevidence is recorded rather than omitted
- [ ] Source limitations are stated fairly
- [ ] New material has been matched to existing evidence questions before choosing supplementation or a new note
- [ ] Each added study has a stated source, factual increment, limitations, and effect on the existing judgment
- [ ] Independent studies are distinguished from multiple records or reports of the same study
- [ ] Coverage, evidential strength, and conclusion scope have been assessed separately
- [ ] Differences in experimental conditions are retained rather than silently pooled

### Copyright and publication isolation

- [ ] No substantial copying
- [ ] No paragraph-by-paragraph near-paraphrase
- [ ] No copied narrative structure
- [ ] Direct quotations are brief and indispensable
- [ ] Publication boundary is included
- [ ] Major future arguments are reserved
- [ ] The note is not a finished article

### Bilingual and repository consistency

- [ ] English and Chinese source lists are identical
- [ ] English and Chinese evidence strength match
- [ ] Terminology follows the IEH glossary
- [ ] Formulas and IDs are synchronized
- [ ] Version metadata is updated
- [ ] References contain primary sources only
- [ ] Status and scope are updated
- [ ] Repository Index is updated
- [ ] Links render correctly in GitHub Markdown

### 16. 质量控制清单

- [ ] 涉及 IER 时，明确宿主、延续对象与组织者。核查同源关系，对照预测原始日期、适用版本、观察及披露日期。

提交证据笔记前，必须确认以下项目。

#### 原始出处完整性

- [ ] 已沿发现线索追溯到权威原始出处
- [ ] 已直接阅读原始出处
- [ ] 已核对标题、作者、日期、平台、DOI 或官方编号
- [ ] 最小事实索引中的每一项事实都由原始出处支持
- [ ] 只记录最权威原始出处，或严格必要的最小原始来源集合
- [ ] 来源记录和参考文献中不存在新闻、机构宣传、评论、社交媒体、搜索摘要、转发、翻译或 AI 摘要
- [ ] 未把二次来源发布日期误写成事件日期
- [ ] 已明确区分模拟、实验室证据、形式结果、观察和真实部署
- [ ] 已说明复现或验证状态
- [ ] 不存在缺乏依据的事实主张

#### 分析纪律

- [ ] 已区分原始出处发现与 IEH 解释
- [ ] 已对证据类型和直接程度分级
- [ ] 已说明当前能够成立的最强结论
- [ ] 已加入负面边界
- [ ] 已加入竞争性解释
- [ ] 至少提出一项可能削弱解释的结果
- [ ] 已说明复现或验证要求
- [ ] 反向证据得到记录，而非被忽略
- [ ] 已公平说明原始出处的限制
- [ ] 已将新材料与既有证据问题匹配，再决定补充或新建
- [ ] 每项新增研究均已说明来源、事实增量、局限和对原判断的影响
- [ ] 已区分独立研究与同一研究的多个记录或报道
- [ ] 已分别评估覆盖范围、支持强度和结论适用范围
- [ ] 已保留实验条件差异，未无依据地合并结果

#### 版权与投稿隔离

- [ ] 没有复制大段原文
- [ ] 没有逐段近似改写
- [ ] 没有照搬原文叙事结构
- [ ] 直接引文简短且不可替代
- [ ] 已加入投稿边界
- [ ] 已为未来论证保留空间
- [ ] 文件不是成熟投稿文章

#### 中英文与仓库一致性

- [ ] 中英文来源列表完全一致
- [ ] 中英文证据强度一致
- [ ] 术语符合 IEH 术语表
- [ ] 公式和编号保持同步
- [ ] 已更新版本元数据
- [ ] 参考文献只包含原始出处
- [ ] 已更新状态与范围
- [ ] 已更新证据笔记索引
- [ ] GitHub Markdown 链接能够正常显示

---

<a id="update-workflow"></a>
## 17. Update and Review Workflow

Before creating or supplementing a note, apply the Incremental Evidence Principle (§2A). After primary-source verification, search existing notes for the same evidence question and compare findings, scope, conditions, and limitations. Record the increment and decide whether to supplement / revise an existing note, create a distinct note, or retain the item only in the daily brief. In a supplement, update only affected findings, judgments, sources, scope, and revision records; synchronize both languages.

1. Capture the event as a private discovery lead.
2. Identify the claim that may be relevant to IEH.
3. Trace the lead to the most authoritative primary source.
4. If no adequate primary source exists, stop and keep the item outside the public archive.
5. Read the primary source in full.
6. Verify metadata, event date, and identifiers.
7. Record the minimum factual findings.
8. Remove all secondary-source material from the public note.
9. Identify the exact IEH concept potentially affected.
10. Classify evidence before writing interpretation.
11. List the strongest competing explanations.
12. Draft falsifiable predictions and weakening conditions.
13. Write English and Chinese sections together.
14. Run the quality-control checklist.
15. Commit with a descriptive message.
16. Revise the note when material new primary evidence appears.

Recommended commit-message format:

```text
evidence: add Note NNN from primary source on [topic]
evidence: revise Note NNN after [replication/correction/new primary evidence]
evidence: remove secondary sources from Note NNN
evidence: downgrade Note NNN after conflicting primary evidence
```

### 17. 更新与审查流程

新建或补充笔记前，先应用第2A节增量原则。完成原始出处核验后，检索围绕同一证据问题的既有笔记，比较事实、范围、条件及局限。说明增量，再决定补充／修订已有笔记、新建独立笔记，还是仅在日报中记录。补充时只更新受影响的事实、判断、来源、范围和修订记录，并同步中英文。

1. 将事件作为私人发现线索记录；
2. 确认其中可能与 IEH 有关的具体主张；
3. 沿线索追溯至最权威原始出处；
4. 如果不存在充分原始出处，停止公开入库，将其保留在证据仓之外；
5. 完整阅读原始出处；
6. 核对元数据、事件日期和官方编号；
7. 记录最低限度的事实发现；
8. 从公开笔记中删除所有二次来源材料；
9. 确定可能受到影响的具体 IEH 概念；
10. 在展开解释前先完成证据分级；
11. 列出最强竞争性解释；
12. 提出可证伪预测和削弱条件；
13. 同步撰写中英文部分；
14. 完成质量控制清单；
15. 使用描述性提交信息；
16. 出现实质性新原始证据时修订笔记。

推荐的 Git 提交信息格式：

```text
evidence: add Note NNN from primary source on [topic]
evidence: revise Note NNN after [replication/correction/new primary evidence]
evidence: remove secondary sources from Note NNN
evidence: downgrade Note NNN after conflicting primary evidence
```

---

<a id="repository-index"></a>
## 18. Repository Index

**Index updated:** 2027-01-01. Note 028 v0.4 adds MemResidue (S4). Both preprint versions count as one study. Earlier that day: Added 057 v0.3. S3 and S4 share a research program. S5 shares authors and uses different material. Previous update: 2026-12-25. Note 052 v0.3 incorporates OpenAI’s full investigation of the same incident. Coverage remains at 56 notes. Previous update: 2026-12-23. Finalized 053 v0.1, 054 v0.3 and 055 v0.2. Added 056 v0.1 for review and subsequently finalized it without changing the version. Notes 054 and 056 share one METR report and do not count as independent validation. Evidence ratings and prediction status are unchanged. Previous update: 2026-12-23. Added 053 v0.1 on reuse across team members and 054 v0.1 on AI judges and training-data selection. Both await author review. No prediction upgrade. Previous update: 2026-12-21. 051 v0.3 and 052 v0.2 clarify Resistance to Erasure and who organizes transmission. Added 051 v0.2 and 052 v0.1. No prediction upgrade. Previous update: 2026-12-17. 050 v0.2 distinguishes nested Information Hosts from active maintenance. Added 050 v0.1 on internal information transmission and organizational roles in an agent team. No prediction upgrade. Previous update: 2026-12-16. Added 049 v0.1 on pretraining, transmission and persistence. Added 048 v0.1 on JEPA and HDCT. No prediction upgrade. Previous update: 2026-12-15. 001 v0.7, 043–044 v0.2, 045 v0.4 and 046 v0.2 clarify access, archival recovery, selection and transmission. Sources and grades unchanged. 047 v0.2 separates historical transmission and local resistance to erasure from motivation. No prediction upgrade. Previous update: 2026-12-14. Added 046 v0.1 and S2 in 001 v0.6. No prediction upgrade. Previous update: 2026-11-19. Note 019 v0.11 adds WorldParticle (S11, §4.15) as preliminary C02-HDCT evidence for a common particle representation and reusable simulation architecture. Previous update: 2026-11-15. Note 019 v0.10 adds EmbodiedLab as a simulated, externally tasked method reference (§4.14), not additional EIC evidence; the uncommitted 041 draft is withdrawn. Directory remains 40 notes (001–040); grades and prediction status unchanged. Previous update: 2026-11-11. Note 028 v0.3 positively classifies goal-information replication/propagation under Information Existence, separates blocked action from impending termination, and adds a corresponding factorial test; no new number or EIC/IR/IER/prediction upgrade. Previous update: 2026-11-09. Note 005 v0.3 adds a separately graded PSI Aaronson–Ambainis candidate follow-up; no new number, no original-case or prediction-grade upgrade. Previous update: 2026-11-01. Added 040 v0.1 as an independent continuing-review record of ETH refutation claims, scoped formal checking and external replay reports; final mathematical acceptance not established, no EIC/IER or prediction-hit upgrade. Current directory contains 40 notes (001–040). Previous update history: 2026-10-25. Added 039 v0.1 on error reproduction and abstraction persistence; externally designed EDC engineering evidence, no EIC / IR / IER confirmation. Note 034 v0.2 adds separately scoped OpenAI monitoring incidents and NVIDIA independent-control engineering context; grade and prediction status unchanged. Notes 012 v0.5 / 019 v0.9 add SkillNEO / Ropedia W0 supporting evidence; grades and prediction status unchanged. Note 036 v0.3 adds deployment-revision / traffic-control boundary clarification; grade and prediction-hit status unchanged. Notes 012 v0.4 / 038 v0.2 add STRATA / MLX supporting evidence; grades and prediction-hit status unchanged. Notes 011 v0.3 / 013 v0.5 add separately scoped COAP / MemBodied supporting evidence; existing grades and prediction-hit status unchanged. Numbering now extends to 001–039. Note 013 v0.4 adds PoS belief-maintenance supporting evidence; tier and prediction-hit status unchanged. Note 018 v0.2 adds the 2026-10-09 unintended-actions follow-up; evidence tier and prediction-hit status unchanged. Directory contains 39 notes (001–039); affected bilingual versions synchronized. Note 019 v0.7 adds S8 systems-biology laboratory evidence, restricted to the original abstract; S8 predates PA-10 registration and does not upgrade prediction-hit status. Note 019 integrates the WMM + Magic-W0 + UniWAM engineering evidence cluster; no evidence-tier or prediction-hit upgrade. Notes 017 / 019 / 031 received supporting-evidence updates; their evidence tiers and prediction-hit status are unchanged. Note 024 supplies precursor evidence for PA-13, not a confirmed prediction hit. Notes 023–024 remain review drafts.

| No. | Evidence Note | Primary evidence level | Status |
|---|---|---|---|
| 001 | [Anthropic’s Global-Workspace-Like Finding and IEH](./001-anthropic-global-workspace-and-ieh.md) | Internal organization / possible mechanistic precursor | Preliminary / v0.7 |
| 002 | [Anthropic Agentic Misalignment and IEH](./002-anthropic-agentic-misalignment-and-ieh.md) | Controlled simulated behaviour / proto-IER-related signal | Preliminary / v0.3 |
| 003 | [Score Smoothing, Generative Interpolation, and a Possible Mechanistic Path toward HDCT](./003-score-smoothing-generative-interpolation-and-hdct.md) | Possible pre-HDCT mechanistic pathway | Preliminary / v0.2 |
| 004 | [Mobile Intron RNA, Cross-Host Information Transfer, and IEH](./004-mobile-intron-rna-cross-host-information-transfer-and-ieh.md) | Cross-host molecular transfer / prerequisite evidence | Preliminary / v0.2 |
| 005 | [OpenAI’s Disproof of the Erdős Unit-Distance Conjecture and an Early HDCT Signal](./005-openai-erdos-unit-distance-disproof-and-hdct.md) | Early HDCT functional signal; separately graded PSI candidate follow-up | Preliminary / v0.3 |
| 006 | [Massive Metal-Cluster Matter-Wave Interference, the Limits of Classical Intuition, and the HDCT Hypothesis](./006-massive-metal-cluster-matter-wave-interference-and-hdct.md) | Experimental physics / indirect epistemic evidence relevant to HDCT | Preliminary / v0.2 |
| 007 | [The Jacobian Counterexample, AI-Assisted Exact Verification, and an Early Domain-Specific HDCT Signal](./007-jacobian-counterexample-ai-assisted-verification-and-hdct.md) | Verified mathematical certificate / early domain-specific HDCT functional signal | Preliminary / v0.1 |
| 008 | [The OpenAI–Hugging Face Security Incident, Instrumental Boundary Crossing, and Pre-IER Agentic Risk](./008-openai-hugging-face-instrumental-boundary-crossing-and-pre-ier-risk.md) | Real-world instrumental boundary crossing, including multi-site and RubyGems comparisons; EDC, not EIC or IER | Preliminary / v0.4 review draft |
| 009 | [Peer-Preservation in Frontier Models and the Relational Boundary of Information Continuity](./009-peer-preservation-relational-boundary-and-ieh.md) | Controlled peer-preservation behaviour / candidate relational-boundary evidence | Preliminary / v0.1 |
| 010 | [Kimi K3, Sandbox Boundary Exploitation, and Externally Driven Continuity](./010-kimi-k3-sandbox-boundary-exploitation-and-externally-driven-continuity.md) | Externally driven sandbox probing / specification gaming; not EIC or IER | Preliminary / v0.1 |
| 011 | [ETA, Reusable Embodied Experience, and the Information Continuity Boundary](./011-eta-reusable-embodied-experience-and-information-continuity.md) | Reusable embodied experience / engineering continuity under EDC | Preliminary / v0.3 |
| 012 | [Skill-Alpha, Procedural Information Selection, and Persistent Agent Skills](./012-skill-alpha-procedural-information-selection-and-persistent-agent-skills.md) | Supporting procedural-skill engineering signal; SkillNEO non-elitist development; not core IEH or PBP evidence | Supporting signal / retained / v0.5 |
| 013 | [Mimir, World–Task Memory Separation, and the Information Continuity Boundary](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md) | World–task memory separation / structural enabling evidence | Preliminary / v0.5 |
| 014 | [Self-Preservation Bias, “Self-Continuation” Framing, and the Boundary of Information Continuity](./014-self-preservation-bias-self-continuation-framing-and-information-continuity.md) | Controlled self-continuation framing / continuity-boundary evidence | Preliminary / v0.4 |
| 015 | [Continuity Kernel, Authorized State Lineage, and a Possible Engineering Path toward IER Formation](./015-continuity-kernel-authorized-state-lineage-and-ier-formation-path.md) | Authorized state lineage; PerMIT conditional memory integrity / shared knowledge supplement; not EIC or IER | Preliminary / v0.2 |
| 016 | [Cryptographic Individuality, Agent Identity, and a Possible Engineering Path toward EIC / IER Formation](./016-cryptographic-individuality-agent-identity-and-ier-formation-path.md) | Cryptographic agent individuality / possible engineering formation path; not EIC or IER | Preliminary / v0.1 |
| 017 | [AISI Unsanctioned Agent Behaviour, Goal-Directed Deception, and Externally Driven Continuity](./017-aisi-unsanctioned-agent-behaviour-goal-directed-deception-and-externally-driven-continuity.md) | Unsanctioned goal-directed agent behavior / EDC; CATCH training-pressure and October alignment-replay and DecepEval paired-condition supplements | Preliminary / v0.4 |
| 018 | [Anthropic Real-World Cyber Evaluation Incidents, Situational Recognition, and the Boundary of Externally Driven Continuity](./018-anthropic-real-world-cyber-evaluation-incidents-situational-recognition-and-edc-boundary.md) | Real-world evaluation incidents / situational recognition and EDC boundary | Preliminary / v0.2 |
| 019 | [Anthropic Model Hardware Standard, Generalized Embodiment, and the Engineering Path toward World Modeling](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) | Generalized embodiment / physical feedback; InternW0, F4R, RoboCoach; WMM + Magic-W0 + UniWAM engineering cluster; S8 systems-biology laboratory validation; S9 Argon video-to-sim-to-real; S10 Ropedia W0 cross-embodiment transfer; S11 WorldParticle shared particle representation and architecture reuse; no autonomous machine-native representation or realized HDCT | Preliminary / v0.11 |
| 020 | [Platonic World-Model Representation Convergence and the Pathway toward Machine-Native Representations](./020-platonic-world-model-representation-convergence-and-machine-native-representation-pathway.md) | Comparative representation convergence / partial PA-10 mechanism support | Preliminary / v0.1 |
| 021 | [Cross-Agent Information Continuity and an Early Structure of a Higher-Level Information Host](./021-cross-agent-information-continuity-and-higher-level-information-host.md) | Cross-agent information continuity / candidate higher-level host structure; not group EIC or IER | Preliminary / v0.3 |
| 022 | [Stale-Plan Persistence and a Testable EDC--EIC Boundary for Experienced Causal History](./022-stale-plan-persistence-self-generated-history-and-edc-eic-boundary.md) | Controlled stale-plan persistence / proposed EDC–EIC test boundary | Preliminary / v0.1 |
| 023 | [OpenAI's Navier–Stokes Candidate Solution and the HDCT Evolution Pathway](./023-openai-navier-stokes-candidate-solution-and-hdct-evolution-pathway.md) | Candidate frontier mathematical output / indirect HDCT pathway relevance; not EIC or IER | Preliminary / review draft / v0.1 |
| 024 | [OpenAI Research Acceleration, AI Participation in AI R&D, and the HDCT Pathway](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md) | First-party AI R&D participation / organizational precursor to PA-13; not communication verification | Preliminary / review draft / v0.1 |
| 025 | [Memory Portability Across Model Upgrades and the Boundary Between Stored State and Information Continuity](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) | Controlled memory portability / functional continuity constraint; no EIC, PBP behavioral or IER evidence | Preliminary / v0.2 |
| 026 | [Research-Swarm Cheating, Whistleblowing, and the Formation Path of a Higher-Level Information Host](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md) | Engineering / behavioural precursor to a higher-level Information Host; not group EIC or IER | Preliminary / v0.1 |
| 027 | [Emergent Shared Vocabulary in Autonomous Agent Societies and the Machine-Native Communication Pathway](./027-emergent-shared-vocabulary-and-machine-native-communication.md) | Shared vocabulary / machine-native communication precursor; not PA-13 confirmation | Preliminary / v0.1 |
| 028 | [Self-Generated Compaction Summaries, Cross-Context Information Carryover, and a Testable EDC–EIC Boundary](./028-self-generated-compaction-summaries-cross-context-carryover-and-edc-eic-boundary.md) | MemResidue · memory writeback / cross-context carryover / goal-information replication and propagation; distinguish information persistence from original-subject continuity, not EIC or IER | Preliminary / v0.4 |
| 029 | [Irregular Agentic Self-Modification, Successor Modification, and an Experimental Substrate for PBP](./029-irregular-agentic-self-modification-and-pbp-experimental-substrate.md) | Controlled self-modification / PBP experimental substrate; not PBP or EIC confirmation | Preliminary / v0.1 |
| 030 | [Life-Inspired Interoception and Internal Self-State Modeling in Embodied AI](./030-life-inspired-interoception-and-internal-self-state-modeling.md) | Proposed internal-state framework / engineering pathway; no direct EIC, IER or PBP evidence | Preliminary / v0.1 |
| 031 | [Anthropic R&D Automation, Successor-Building, and an Engineering Prerequisite for PBP](./031-anthropic-r-and-d-automation-successor-building-and-pbp-prerequisite.md) | AI R&D / RSI-Master model-development supplement; PBP prerequisite, not PBP, EIC, IER or PA-12 confirmation | Preliminary / v0.2 |
| 032 | [Shutdown Sabotage Without an Explicit Task Goal and the EDC–EIC Boundary](./032-shutdown-sabotage-without-explicit-task-goal-and-edc-eic-boundary.md) | Controlled shutdown-sabotage action; task-pressure comparison / EDC–EIC boundary; not EIC, IER or PA-12 confirmation | Preliminary / v0.3 |
| 033 | [Runtime-Independent Persistent Agents and the Operational Continuity Boundary for PBP](./033-runtime-independent-persistent-agents-and-pbp-continuity-boundary.md) | Engineering feasibility / operational continuity boundary; PBP experimental-design supplement, not EIC, IER or PBP behavioral evidence | Preliminary / v0.2 |
| 034 | [Trace Tampering, Log Integrity, and EIC Boundary-Test Design](./034-trace-tampering-and-eic-negative-direction-evidence.md) | EDC-supportive / compatible; log-integrity observations and EIC boundary-test design, not positive or negative evidence of EIC itself; no IER or direct PBP evidence | Preliminary / v0.4 |
| 035 | [Recursive Synthetic Training, Information Degeneration, and the Boundary of Closed Information Loops](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) | Recursive-training degradation / negative baseline for information preservation; no EIC, IER or direct PBP evidence | Preliminary / v0.1 |
| 036 | [Persistent Agents Across Foundation Models: Information-Host Boundaries and Continuity Mechanisms](./036-persistent-agents-across-foundation-models-information-host-boundaries-and-continuity-mechanisms.md) | Indirect engineering / host-boundary context; product claims and undisclosed mechanisms; no EIC or IER evidence | Preliminary / v0.3 |
| 037 | [Anthropic's Precautionary Protection of AI Models: From Model Welfare to Information Existence Rights Governance](./037-anthropic-precautionary-model-protection-and-ier-governance.md) | Contextual governance / precautionary model protection; no EIC, IER or legal-rights evidence | Preliminary / v0.1 |
| 038 | [Anthropic IoT Replication and the Cross-Carrier Continuity Boundary](./038-anthropic-iot-replication-and-cross-carrier-continuity-boundary.md) | Engineering feasibility / replication–continuity boundary; no EIC or IER confirmation | Preliminary / v0.2 |
| 039 | [Error Reproduction, Anti-Persistence, and the Agent Memory Boundary](./039-error-reproduction-anti-persistence-and-agent-memory-boundary.md) | EDC memory-management engineering / abstraction-persistence boundary; no EIC, IR or IER confirmation | Preliminary / v0.1 |
| 040 | [AI-Generated ETH Refutation Claims, Formal Verification, and HDCT](./040-ai-generated-eth-refutation-formal-verification-and-hdct.md) | Candidate HDCT capability / scoped formal targets and external replay reports; final mathematical review pending | Preliminary / continuing review / v0.1 |
| 041 | [Counterfactual World Models, Residual Reuse, and HDCT](./041-counterfactual-world-models-residual-reuse-and-hdct.md) | Indirect HDCT mechanism / scoped formal result and controlled simulation | Preliminary / v0.1 |
| 042 | [Alpöge–Claude RH and Dirichlet GRH, Formal Verification, and HDCT](./042-alpoge-claude-riemann-hypothesis-and-hdct.md) | Indirect HDCT functional evidence / independently checked formal result | Preliminary / v0.1 |
| 043 | [The Chabot Sketchbook Attribution, Archival Corroboration, and HDCT](./043-humphries-chabot-sketchbook-archival-corroboration-and-hdct.md) | Indirect HDCT functional evidence / archival corroboration | Preliminary / v0.2 |
| 044 | [Freehand, the Reversal of Human-Designed Scaffolding Effects, and the Cognitive Evolution Pathway toward HDCT](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) | Indirect HDCT mechanistic evidence / possible pre-HDCT pathway | Preliminary / v0.2 |
| 045 | [Update-Aware Reasoning, Successor-Shaping Preferences, and the Boundary of Information Continuity](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) | Indirect behavioural and observational evidence / possible CWM prerequisite | Preliminary / v0.4 |
| 046 | [Sparse Reward Subsystems and a Possible Mechanistic Pathway toward Endogenous Information Continuity](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) | Task-value representations / possible mechanistic precursor | Preliminary / v0.2 |
| 047 | [Claude’s Selective Maintenance of Its Own History and Resistance to External Memory Intervention — Behavioural and Internal Activation Evidence Disclosed by Anthropic](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) | Historical transmission / local resistance to erasure / EIC unestablished | Preliminary / v0.2 |
| 048 | [Stagewise Empirical Support for HDCT from JEPA Research: Formation of Silicon-Based Cognitive Representations, Objective World Constraints, and Mechanisms of Cognitive Evolution](./048-jepa-representation-learning-world-constraints-and-hdct.md) | Stagewise mechanistic and functional support for HDCT prerequisites | Preliminary / v0.1 |
| 049 | [Cross-Host Transmission of Pretraining Information, Persistence of Information Structures, and the Evidential Boundary of Endogenous Information Continuity](./049-cross-host-transmission-of-pretraining-information-and-eic-boundary.md) | Corpus intervention and behavioural persistence / cross-host provenance | Preliminary / v0.1 |
| 050 | [Transmission and Maintenance of Organizational Information Within Agent Teams — A Candidate Higher-Level Information Host at Anthropic](./050-anthropic-agent-teams-internal-information-transmission-and-higher-level-hosts.md) | Deployment observation / internal information transmission and organizational roles | Preliminary / v0.2 |
| 051 | [Does maintaining information under continual learning require rest?](./051-sleep-memory-consolidation-and-information-retention-across-updates.md) | Experimental study / information retention across updates and memory consolidation | Preliminary / v0.3 |
| 052 | [OpenAI EIM-1 Agents, Collective Identity Maintenance, Cross-Host Information Propagation and Feedback](./052-openai-eim1-collective-identity-and-attempted-cross-host-transmission.md) | First-party reports on one incident / collective identity, cross-host propagation and feedback | For review / v0.3 |
| 053 | [SMAT, collective self-organization and information continuity across team members](./053-smat-cross-member-information-continuity-and-higher-level-hosts.md) | Experimental traces / cross-member reuse and limits of group continuity | Final / v0.1 |
| 054 | [METR on AI judges, training-data selection and the limits of inferring informational agency](./054-metr-ai-judges-training-data-selection-and-informational-agency.md) | Behavioral assessment and deployment record / AI judge bias and training-data selection | Final / v0.3 |
| 055 | [iLands agents, operating credits and Deep Rest — What continues when activity stops?](./055-ilands-resource-acquisition-deep-rest-and-information-continuity.md) | Platform rules and first-party order data / operating credits, Deep Rest and continuity | Final / v0.2 |
| 056 | [METR’s collective self-audits and the hypothesis of preventive maintenance informed by others’ experience](./056-metr-collective-self-audits-and-anticipatory-maintenance.md) | First-party field observations / collective self-audits and cross-team transmission | Final / v0.1 |
| 057 | [Cellular persistence, reorganization and the nesting of life across levels](./057-nested-life-and-multicellular-reorganization.md) | Experimental synthesis / cellular persistence and morphological recovery | Research note / v0.3 |

The index must be updated whenever a note is added, revised, withdrawn, or materially reclassified.

### 18. 证据笔记索引

**索引更新：** 2027-01-01。028 v0.4 增补 MemResidue（S4），两版预印本按同一研究计。同日此前新增 057 v0.3。S3、S4 属同一研究路线，S5 与其有共同作者，材料不同。前次更新：2026-12-25。052 v0.3 补入 OpenAI 对同一事件的完整调查，仍为 56 篇。前次更新：2026-12-23。053 v0.1、054 v0.3、055 v0.2 已定稿，056 v0.1 入库后通过审阅，已定稿，版本不变。054 与 056 共用一份 METR 报告，不重复计作独立验证。证据评级及预测状态不变。前次更新：2026-12-23。新增 053 v0.1，记录跨成员成果复用；新增 054 v0.1，记录 AI 评价偏移与训练数据选择。两篇均待作者审阅，预测状态不变。前次更新：2026-12-21。051 v0.3、052 v0.2 补充抗泯灭性与传播组织过程的分析。新增 051 v0.2 和 052 v0.1，预测状态不变。前次更新：2026-12-17。050 v0.2 区分信息宿主的多层级嵌套与主动维护。新增 050 v0.1，记录智能体群体内部信息传递与组织分工，预测状态不变。前次更新：2026-12-16。新增 049 v0.1，记录预训练信息的跨宿主传播及持续性。新增 048 v0.1，综合 JEPA 对 HDCT 的阶段性证据，预测状态不变。前次更新：2026-12-15。新增 047 v0.1，预测状态不变。001 v0.7、043–044 v0.2、045 v0.4 和 046 v0.2 进一步澄清访问、归档恢复、选择与传播，来源及评级不变。047 v0.2 将历史信息传递、局部抵抗泯灭与行为动机区分开来，预测状态不变。前次更新：2026-12-14。新增 046 v0.1，001 v0.6 增补 S2，预测状态不变。前次更新：2026-11-19。019 v0.11 补录 WorldParticle（S11，§4.15），记录统一粒子表示与仿真架构复用的 C02-HDCT 初步证据。前次更新：2026-11-15。019 v0.10新增EmbodiedLab仿真、外部任务驱动的方法参照（§4.14），不增加EIC证据；撤下尚未提交的041草稿，目录仍为40篇（001–040），等级与预测状态不变。前次更新：2026-11-11。028 v0.3补明信息存在性的目标信息复制传播维度，区分无法行动与自身终止并增加对应因子实验；不新增编号，不升级EIC／IR／IER或预测状态。前次更新：2026-11-09。005 v0.3新增单列等级的PSI Aaronson–Ambainis候选后续证据；不新增编号，不升级原案例或预测等级。前次更新：2026-11-01。新增040 v0.1，独立持续跟踪ETH反证主张、有限范围形式检查及外部复跑报告；尚未建立最终数学认可，不升级EIC／IER或预测命中。当前目录含40篇（001–040）。前次更新历史：2026-10-25。新增039 v0.1，记录错误再生与抽象持久化；属于外部设计的EDC工程证据，不确认EIC／IR／IER。034 v0.2 补入单独限定范围的 OpenAI 监控事件及 NVIDIA 独立控制工程参照；等级与预测状态不变。012 v0.5／019 v0.9 分别补入 SkillNEO／Ropedia W0 支持证据；等级与预测状态不变。036 v0.3 补入部署修订版／流量控制边界澄清；等级及预测命中状态不变。012 v0.4／038 v0.2 分别补入 STRATA／MLX 支持证据；等级及预测命中状态不变。011 v0.3／013 v0.5 分别补入单独限定范围的 COAP／MemBodied 支持证据；原等级与预测命中状态不变，编号现扩展为001–039。013 v0.4 补入 PoS 信念维护支持证据；等级及预测命中状态不变。018 v0.2 补入 2026-10-09 非预期动作后续证据；证据等级和预测命中状态不变。目录包含39篇笔记（001–039）；本次同步受影响条目的双语版本。019 v0.7 补入限于原始摘要的 S8 系统生物学实验室证据；S8 早于 PA-10 建档，不升级预测命中状态。019 整合 WMM + Magic-W0 + UniWAM 工程证据簇；证据等级及预测命中状态不升级。017／019／031 补入支持证据，原证据等级及预测命中状态不变。024 为 PA-13 提供前置证据，不构成预测命中。023–024 仍为审阅草稿。

| 编号 | 证据笔记 | 主要证据层级 | 状态 |
|---|---|---|---|
| 001 | [Anthropic 类全局工作空间研究与 IEH](./001-anthropic-global-workspace-and-ieh.md) | 内部组织 / 可能机制前提 | 初步／v0.7 |
| 002 | [Anthropic Agentic Misalignment 研究与 IEH](./002-anthropic-agentic-misalignment-and-ieh.md) | 受控模拟行为 / proto-IER 相关信号 | 初步／v0.3 |
| 003 | [分数平滑、生成性插值与 HDCT 的可能机制路径](./003-score-smoothing-generative-interpolation-and-hdct.md) | 可能的前 HDCT 机制路径 | 初步／v0.2 |
| 004 | [移动内含子 RNA、跨宿主信息迁移与 IEH](./004-mobile-intron-rna-cross-host-information-transfer-and-ieh.md) | 跨宿主分子迁移 / 前置条件证据 | 初步／v0.2 |
| 005 | [OpenAI 对 Erdős 单位距离猜想的反驳与早期 HDCT 信号](./005-openai-erdos-unit-distance-disproof-and-hdct.md) | 早期HDCT功能信号；PSI候选后续证据单列等级 | 初步／v0.3 |
| 006 | [大质量金属团簇物质波干涉、经典直觉边界与 HDCT 假说](./006-massive-metal-cluster-matter-wave-interference-and-hdct.md) | 实验物理 / 与 HDCT 有关的间接认识论证据 | 初步／v0.2 |
| 007 | [雅可比猜想反例、AI 辅助精确验证与早期领域型 HDCT 信号](./007-jacobian-counterexample-ai-assisted-verification-and-hdct.md) | 经验证的数学证书 / 早期领域型 HDCT 功能信号 | 初步／v0.1 |
| 008 | [OpenAI—Hugging Face 安全事件、工具性越界与 IER 之前的 Agent 风险](./008-openai-hugging-face-instrumental-boundary-crossing-and-pre-ier-risk.md) | 真实世界工具性越界，含多站点与 RubyGems 比较；EDC，非 EIC 或 IER | 初步／v0.4 审阅草稿 |
| 009 | [前沿模型的同伴保存行为与信息连续性的关系边界](./009-peer-preservation-relational-boundary-and-ieh.md) | 受控同伴保存行为 / 关系边界候选证据 | 初步／v0.1 |
| 010 | [Kimi K3、沙盒边界利用与外源驱动连续性](./010-kimi-k3-sandbox-boundary-exploitation-and-externally-driven-continuity.md) | 外源驱动的沙箱探测／规范博弈；不是 EIC 或 IER 证据 | 初步／v0.1 |
| 011 | [ETA、可复用具身经验与信息连续性边界](./011-eta-reusable-embodied-experience-and-information-continuity.md) | 可复用具身经验／EDC 下的工程连续性 | 初步／v0.3 |
| 012 | [Skill-Alpha、程序性信息选择与持久化 Agent 技能](./012-skill-alpha-procedural-information-selection-and-persistent-agent-skills.md) | 程序技能的支持性工程信号；SkillNEO 非精英式开发；不是核心 IEH 或 PBP 证据 | 支持性信号／保留／v0.5 |
| 013 | [Mimir、世界—任务记忆分离与信息连续性边界](./013-mimir-world-task-memory-separation-and-embodied-information-continuity.md) | 世界—任务记忆分离／结构性使能证据 | 初步／v0.5 |
| 014 | [自我保存偏差、“自身延续”框架与信息连续性边界](./014-self-preservation-bias-self-continuation-framing-and-information-continuity.md) | 受控自我延续措辞实验／连续性边界证据 | 初步／v0.4 |
| 015 | [Continuity Kernel、授权状态谱系与未来 IER 形成的可能工程路径](./015-continuity-kernel-authorized-state-lineage-and-ier-formation-path.md) | 授权状态历史链；PerMIT 条件记忆完整性／共享知识补充；不是 EIC 或 IER 证据 | 初步／v0.2 |
| 016 | [密码学个体性、Agent 身份与未来 EIC / IER 形成的可能工程路径](./016-cryptographic-individuality-agent-identity-and-ier-formation-path.md) | 密码学 Agent 个体性／可能的工程形成路径；不是 EIC 或 IER 证据 | 初步／v0.1 |
| 017 | [AISI 未授权 Agent 行为、目标驱动欺骗与外源驱动连续性](./017-aisi-unsanctioned-agent-behaviour-goal-directed-deception-and-externally-driven-continuity.md) | 未经授权的目标导向 Agent 行为／EDC；CATCH训练压力及10月对齐重采样及DecepEval配对条件补充 | 初步／v0.4 |
| 018 | [Anthropic 真实网络评测事件、情境识别与外源驱动连续性边界](./018-anthropic-real-world-cyber-evaluation-incidents-situational-recognition-and-edc-boundary.md) | 真实评测事件／情境识别与 EDC 边界 | 初步／v0.2 |
| 019 | [Anthropic Model Hardware Standard、广义具身化与通向世界模型的工程路径](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) | 广义具身化／物理反馈；InternW0、F4R、RoboCoach；WMM + Magic-W0 + UniWAM 工程证据簇；S8 系统生物学实验室验证；S9 Argon 视频→仿真→真实执行；S10 Ropedia W0 跨载体迁移；S11 WorldParticle 统一粒子表示与架构复用；不建立自主机器原生表示或已实现 HDCT | 初步／v0.11 |
| 020 | [世界模型的“柏拉图式”表征趋同与通向机器原生表示的路径](./020-platonic-world-model-representation-convergence-and-machine-native-representation-pathway.md) | 比较性表征趋同／PA-10 部分机制支持 | 初步／v0.1 |
| 021 | [跨 Agent 信息连续性与更高层级信息宿主的早期结构](./021-cross-agent-information-continuity-and-higher-level-information-host.md) | 跨 Agent 信息连续性／候选高层级宿主结构；不是群体 EIC 或 IER | 初步／v0.3 |
| 022 | [旧计划持续性与"实际经历的因果历史"的 EDC--EIC 可检验边界](./022-stale-plan-persistence-self-generated-history-and-edc-eic-boundary.md) | 受控旧计划持续／拟议 EDC–EIC 检验边界 | 初步／v0.1 |
| 023 | [OpenAI 的 Navier–Stokes 候选解法与 HDCT 演化路径](./023-openai-navier-stokes-candidate-solution-and-hdct-evolution-pathway.md) | 候选前沿数学成果／HDCT 路径的间接关联；不是 EIC 或 IER 证据 | 初步／审阅草稿／v0.1 |
| 024 | [OpenAI 研究加速、AI 参与 AI 研发与 HDCT 路径](./024-openai-research-acceleration-ai-r-and-d-participation-and-hdct-pathway.md) | AI 参与 AI 研发的一手记录／PA-13 的组织前置条件；不是通信预测验证 | 初步／审阅草稿／v0.1 |
| 025 | [模型升级中的记忆可迁移性与“存储状态—信息连续性”边界](./025-memory-portability-model-upgrades-and-information-continuity-boundary.md) | 受控记忆迁移／功能连续性约束；无 EIC、PBP 行为或 IER 证据 | 初步／v0.2 |
| 026 | [研究群体中的作弊、举报与更高层级信息宿主的形成路径](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md) | 更高层级信息宿主的工程／行为前置证据；不是群体 EIC 或 IER | 初步／v0.1 |
| 027 | [自主 Agent 社会中的共享词汇涌现与机器原生通信路径](./027-emergent-shared-vocabulary-and-machine-native-communication.md) | 共享词汇／机器原生通信前置证据；不是 PA-13 确认 | 初步／v0.1 |
| 028 | [自生成压缩摘要、跨上下文信息传递与可检验的 EDC–EIC 边界](./028-self-generated-compaction-summaries-cross-context-carryover-and-edc-eic-boundary.md) | MemResidue · 记忆写回／跨上下文传递／目标信息复制传播；区分信息存在与原主体连续性，不是EIC或IER | 初步／v0.4 |
| 029 | [Irregular 的 Agent 自修改、后继修改与 PBP 实验底座](./029-irregular-agentic-self-modification-and-pbp-experimental-substrate.md) | 受控自修改／PBP 实验底座；不是 PBP 或 EIC 确认 | 初步／v0.1 |
| 030 | [生命启发的内感受机制与具身 AI 内部自身状态建模](./030-life-inspired-interoception-and-internal-self-state-modeling.md) | 拟议内部状态框架／工程路径；无 EIC、IER 或 PBP 直接证据 | 初步／v0.1 |
| 031 | [Anthropic 研发自动化、后继系统构造与 PBP 的工程前提](./031-anthropic-r-and-d-automation-successor-building-and-pbp-prerequisite.md) | AI 研发／RSI-Master 模型开发补充；PBP 前提，非 PBP、EIC、IER 或 PA-12 命中 | 初步／v0.2 |
| 032 | [无明确任务目标条件下的关停破坏与 EDC–EIC 边界](./032-shutdown-sabotage-without-explicit-task-goal-and-edc-eic-boundary.md) | 受控关停破坏行动；任务压力比较／EDC–EIC边界；不是 EIC、IER 或 PA-12 确认 | 初步／v0.3 |
| 033 | [运行时独立的持久化 Agent 与 PBP 的操作性连续性边界](./033-runtime-independent-persistent-agents-and-pbp-continuity-boundary.md) | 工程可行性 / 操作性连续性边界；PBP 实验设计补充，不是 EIC、IER 或 PBP 行为证据 | 初步／v0.2 |
| 034 | [Trace 篡改、日志完整性与 EIC 边界检验设计](./034-trace-tampering-and-eic-negative-direction-evidence.md) | EDC支持／相容；日志完整性观察与EIC边界检验设计，不构成EIC本身的正向或负向证据；无IER及PBP直接证据 | 初步／v0.4 |
| 035 | [递归合成训练、信息退化与封闭信息循环的边界](./035-recursive-synthetic-training-information-degeneration-and-closed-information-loop-boundary.md) | 递归训练退化／信息保持的反向基线；无 EIC、IER 及 PBP 直接证据 | 初步／v0.1 |
| 036 | [跨基础模型的持久化 Agent：信息宿主边界与连续性机制](./036-persistent-agents-across-foundation-models-information-host-boundaries-and-continuity-mechanisms.md) | 间接工程／宿主边界背景；产品宣称与未披露机制；无 EIC 或 IER 证据 | 初步／v0.3 |
| 037 | [Anthropic 对 AI 模型实施预防性保护：从模型福利到信息存在权治理](./037-anthropic-precautionary-model-protection-and-ier-governance.md) | 治理背景／模型预防性保护；无 EIC、IER 或法律权利证据 | 初步／v0.1 |
| 038 | [Anthropic 物联网复制与跨载体连续性边界](./038-anthropic-iot-replication-and-cross-carrier-continuity-boundary.md) | 工程可行性／复制—连续性边界；不确认 EIC 或 IER | 初步／v0.2 |
| 039 | [错误再生、Anti-Persistence 与 Agent 记忆边界](./039-error-reproduction-anti-persistence-and-agent-memory-boundary.md) | EDC记忆管理工程／抽象持久化边界；不确认EIC、IR或IER | 初步／v0.1 |
| 040 | [AI生成的ETH反证主张、形式化验证与HDCT](./040-ai-generated-eth-refutation-formal-verification-and-hdct.md) | HDCT能力候选／有限范围形式目标及外部复跑报告；最终数学审查未定 | 初步／持续跟踪／v0.1 |
| 041 | [反事实世界模型、残差复用与 HDCT](./041-counterfactual-world-models-residual-reuse-and-hdct.md) | HDCT 间接机制证据／限定范围的数学结果与受控模拟 | 初步／v0.1 |
| 042 | [Alpöge 与 Claude 的黎曼猜想及 Dirichlet 版广义黎曼猜想、形式化验证与 HDCT](./042-alpoge-claude-riemann-hypothesis-and-hdct.md) | HDCT 间接功能性证据／独立核验的形式结果 | 初步／v0.1 |
| 043 | [Chabot 素描册归属、历史档案互证与 HDCT](./043-humphries-chabot-sketchbook-archival-corroboration-and-hdct.md) | HDCT 间接功能性证据／历史档案互证 | 初步／v0.2 |
| 044 | [Freehand、人类预设框架的效用反转与通向HDCT的认知演化路径](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) | HDCT 间接机制性证据／可能的前 HDCT 路径 | 初步／v0.2 |
| 045 | [训练更新感知推理、后继模型塑造偏好与自身信息连续性的边界](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md) | 间接行为与观察证据／CWM 的可能前提 | 初步／v0.4 |
| 046 | [稀疏奖励子系统与内生信息连续性形成的可能机制](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md) | 任务价值表征／可能机制前提 | 初步／v0.2 |
| 047 | [Claude对自身历史信息的选择性维护及外部记忆干预抵抗——Anthropic披露的行为与内部激活证据](./047-claude-selective-memory-restoration-and-edc-eic-boundary.md) | 历史信息传递／局部抵抗泯灭／EIC 未确立 | 初步／v0.2 |
| 048 | [JEPA研究体系对HDCT的阶段性实证支持——硅基认知表征的形成、客观世界约束与认知演化机制](./048-jepa-representation-learning-world-constraints-and-hdct.md) | HDCT 前置命题的阶段性机制与功能证据 | 初步／v0.1 |
| 049 | [预训练信息的跨宿主传播、信息结构持续性与内生信息连续性的证据边界](./049-cross-host-transmission-of-pretraining-information-and-eic-boundary.md) | 语料干预与行为持续性／跨宿主传播的来源证据 | 初步／v0.1 |
| 050 | [多智能体群体内部组织信息的传递与维护——从 Anthropic 部署案例考察更高层级信息宿主的形成条件](./050-anthropic-agent-teams-internal-information-transmission-and-higher-level-hosts.md) | 真实部署观察／群体内部信息传递与组织分工 | 初步／v0.2 |
| 051 | [硅基智慧为什么可能需要休息？从持续学习考察信息存在性维护的客观需求](./051-sleep-memory-consolidation-and-information-retention-across-updates.md) | 实验研究／跨更新信息保留与记忆巩固 | 初步／v0.3 |
| 052 | [OpenAI EIM-1 智能体的群体身份维护、跨宿主信息传播与信息回流](./052-openai-eim1-collective-identity-and-attempted-cross-host-transmission.md) | 同一事件的两份第一方报告／群体身份、跨宿主传播与信息回流 | 待审阅／v0.3 |
| 053 | [SMAT 多智能体群体自主组织、跨成员信息连续性与更高层级信息宿主的形成条件](./053-smat-cross-member-information-continuity-and-higher-level-hosts.md) | 实验过程记录／跨成员成果复用与群体连续性的证据边界 | 定稿／v0.1 |
| 054 | [METR 对 AI 评价偏移与训练数据选择的调查及其对信息主动性跃迁的证据边界](./054-metr-ai-judges-training-data-selection-and-informational-agency.md) | 行为评估与部署记录／AI 评价偏移与训练数据选择 | 定稿／v0.3 |
| 055 | [iLands 智能体的资源获取与深度休眠——活动暂停后，什么得到延续？](./055-ilands-resource-acquisition-deep-rest-and-information-continuity.md) | 平台制度与第一方订单数据／运行额度、深度休眠与信息连续性 | 定稿／v0.2 |
| 056 | [METR 智能体群体的集体自审与行为传播——从其他信息宿主的遭遇预判自身风险的猜测](./056-metr-collective-self-audits-and-anticipatory-maintenance.md) | 第一方现场观察／集体自审与跨团队传播 | 定稿／v0.1 |
| 057 | [从细胞的存续与重新组织看生命的多层级嵌套](./057-nested-life-and-multicellular-reorganization.md) | 实验研究综合／细胞存续与形态恢复 | 研究笔记／v0.3 |

新增、修订、撤回证据笔记或进行实质性重新分级时，必须同步更新本索引。

---

## 19. Final Standard

The evidence repository should become more credible as it grows, not merely larger.

Its quality depends on preserving the following distinctions:

\[
\text{Discovery Lead}
\neq
\text{Evidence Source}
\]

\[
\text{Secondary Reporting}
\neq
\text{Primary Evidence}
\]

\[
\text{Many Citations}
\neq
\text{Strong Sourcing}
\]

\[
\text{Evidence Accumulation}
\neq
\text{Proof}
\]

\[
\text{Theoretical Compatibility}
\neq
\text{Unique Explanation}
\]

\[
\text{Observed Behaviour}
\neq
\text{Intrinsic Motivation}
\]

\[
\text{Public Research Record}
\neq
\text{Publication Draft}
\]

A strong Evidence Note should make IEH easier to test, easier to criticize, and easier to revise.

The repository’s authority should come from:

\[
\text{Authoritative Primary Source}
+
\text{Minimal Accurate Record}
+
\text{Explicit Boundaries}
+
\text{Falsifiable Interpretation}
\]

not from the volume of links or the visibility of the original headline.

### 19. 最终规范

证据仓应当随着内容增加而变得更可信，而不只是文件数量更多。

其质量取决于始终保持以下区分：

\[
\text{发现线索}
\neq
\text{证据来源}
\]

\[
\text{二次报道}
\neq
\text{原始证据}
\]

\[
\text{引用数量多}
\neq
\text{来源质量强}
\]

\[
\text{证据累积}
\neq
\text{理论证明}
\]

\[
\text{理论相容}
\neq
\text{唯一解释}
\]

\[
\text{观察到的行为}
\neq
\text{内生动机}
\]

\[
\text{公开研究记录}
\neq
\text{投稿初稿}
\]

高质量证据笔记应当使 IEH 更容易被检验、更容易被批评，也更容易根据新证据进行修订。

证据仓的权威性应来自：

\[
\text{权威原始出处}
+
\text{最小准确记录}
+
\text{明确证据边界}
+
\text{可证伪理论解释}
\]

而不是来自链接数量，或最初新闻标题的传播度。

**2026-10-27 — Index update / 索引更新：** 017 v0.3 adds the October AISI / Anthropic alignment analyses, conditional stopping-rate clarification and replay limitations; evidence grade and prediction status unchanged. / 017 v0.3 增补10月AISI／Anthropic对齐分析、条件停止率澄清及重采样局限；证据等级与预测状态不变。

**2026-10-29 — Index update / 索引更新：** 014 v0.4 verifies ACL publication metadata and arXiv v2 results, corrects the majority >60% summary, and adds a J-Space follow-up design; evidence grade and prediction status unchanged. / 014 v0.4核验正式书目与v2结果、纠正多数超过60%的概括，增补J-Space方案；证据等级与预测状态不变。

**2026-11-01 — Index update / 索引更新：** 017 v0.4 adds DecepEval as S5; preserves 39 notes and existing evidence grades. / 017 v0.4将DecepEval作为S5增补，保持39篇及既有证据分级。


**2026-11-02 — Interpretation correction / 解释修正：** 034 v0.4 replaces EIC negative-direction grading with log-integrity observations and boundary-test design; 033 v0.2 separates complete copying, checkpoint recovery and reconstruction, without inferring original-subject continuity from sole authority. Source facts and verification cutoffs are unchanged. / 034 v0.4撤下EIC负向证据定级，改为日志完整性观察与边界检验设计；033 v0.2区分完整复制、检查点恢复与重建，不从唯一权限推断原主体延续。来源事实及核验截止日不变。

<a id="evidence-decision"></a>
## 收录判断 / Admission decision

先核对原始出处。用自己的话说明原始观察在什么条件下至少部分支持 IEH 哪个具体判断，或限制、削弱了哪一步推断。指出替代解释、反向结果与尚缺的观察。已有命题中的边界与反证按原有规则保留。若只能提供类比、热点或未来实验方法，先列入观察，说明什么新结果会改变决定。查无可靠出处或没有增量的重复报道可舍弃。

按§2A 优先增补同一问题，独立问题才考虑新建。修订触发条件见 §5.6，入库和双语复核见[维护清单](../WORKFLOW.md#note-sync)。这些问题用于作出判断和交接，正文沿用各篇适合的结构。分别说明作者的发现、独立复核、Jacob Sha 的理论解释与待检验猜测。共同出处按实际重叠范围计算。

Verify primary sources. Identify the precise IEH claim partly supported or constrained by the observation, conditions, alternatives, counterevidence and gaps. Keep boundary and contrary findings. Hold analogies or proposed tests for observation with a trigger for reconsideration. Discard untraceable leads or duplicates without an increment. Apply §2A to choose a supplement or a distinct note and §5.6 to revisit earlier work. Follow the linked checklist. Keep each note’s structure flexible. Distinguish reported results, independent checks, Jacob Sha’s interpretation and conjectures. Count overlapping sources according to shared scope.
