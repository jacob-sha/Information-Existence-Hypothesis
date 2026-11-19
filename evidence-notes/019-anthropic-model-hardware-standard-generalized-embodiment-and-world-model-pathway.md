# Evidence Note 019: Anthropic Model Hardware Standard, Generalized Embodiment, and the Engineering Path toward World Modeling

**Repository function:** Research record / evidence index  
**Document type:** Non-narrative external evidence note  
**Status:** Preliminary and revisable  
**Relation to IEH:** Post-registration partial support for PA-10's action-feedback and generalized-embodiment pathway; enabling engineering evidence that a model or agent can enter standardized physical perception-action-feedback loops; with InternW0 follow-up evidence for tested physical prediction–control coupling; not evidence of general world understanding, machine-native representations, HDCT, CWM, EIC, or IER<br>
**Primary IEH corollary:** C02-HDCT — High-dimensional Cognitive Tools  
**Related prediction record:** PA-10 — From Language Models to Machine-Native Representations: Model Evolution Pathways Toward HDCT  
**Related evidence notes:** Evidence Note 011 — ETA and Reusable Embodied Experience; Evidence Note 013 — MIMIR and Embodied Information Continuity  
**Author of IEH analysis:** Jacob Sha  
**Version:** v0.11 — supporting-evidence revision<br>
**Date:** 2026-10-15<br>
**Updated:** 2026-11-19<br>

> **Publication boundary:** This file is a compact research record, not a publication draft. It does not develop the broader argument that large-scale physical feedback will necessarily produce machine-native representations, HDCT, machine subjectivity, or an Information Existence Right. Those arguments remain reserved for future theoretical work.

> **Source-use boundary:** This note records Anthropic's original MHS research preview and the authors' InternW0 (arXiv:2609.27656v1), F4R (arXiv:2609.35575v2), RoboCoach (arXiv:2609.39685v1), WMM (arXiv:2610.01742v1), Magic-W0 (arXiv:2609.39870v1), and UniWAM (arXiv:2610.02054v1) reports, together with the abstract-bounded S8 laboratory study (§4.11). These are separate studies supporting complementary parts of the same engineering question; their findings and limitations are attributed separately. News reports, search summaries, social-media posts, and other discovery leads are excluded. No substantial passage from the source is reproduced.

> **Chronology boundary:** PA-10 was formally archived on 2026-07-21; Anthropic publicly announced the MHS research preview on 2026-08-27. MHS is therefore a post-registration evidence item that partially supports a mechanism already specified by PA-10. However, PA-10 did not preregister MHS or this particular interface architecture, so the event should not be described as an exact architecture-specific prediction hit.

---

# 证据笔记 019：Anthropic Model Hardware Standard、广义具身化与通向世界模型的工程路径

**仓库功能：** 研究记录 / 证据索引  
**文档类型：** 非叙事性外部证据笔记  
**状态：** 初步记录，可修订  
**与 IEH 的关系：** 对 PA-10“行动反馈—广义具身化”路径的建档后部分支持；表明模型或 Agent 可以通过标准化接口进入物理感知—行动—反馈闭环的使能工程证据；新增 InternW0 对受测物理预测—控制耦合的后续支持；不建立通用世界理解、机器原生表示、HDCT、CWM、EIC 或 IER<br>
**主要 IEH 推论：** C02-HDCT——高维认知工具  
**相关预测档案：** PA-10——从语言模型到机器原生表示：HDCT 的模型演化路径  
**相关证据笔记：** Evidence Note 011——ETA 与可复用具身经验；Evidence Note 013——MIMIR 与具身信息连续性  
**IEH 分析作者：** Jacob Sha  
**版本：** v0.11 — 支持证据补充版<br>
**日期：** 2026-10-15<br>
**更新：** 2026-11-19<br>

> **投稿边界：** 本文件只是简明研究记录，不是投稿文章初稿。它不展开“规模化物理反馈必然产生机器原生表示、HDCT、机器主体性或信息存在权”等更广泛论证；这些问题保留给未来理论研究。

> **来源使用边界：** 本笔记记录 Anthropic 的 MHS 原始研究预览及作者发布的 InternW0（arXiv:2609.27656v1）、F4R（arXiv:2609.35575v2）、RoboCoach（arXiv:2609.39685v1）、WMM（arXiv:2610.01742v1）、Magic-W0（arXiv:2609.39870v1）与 UniWAM（arXiv:2610.02054v1）报告，并补入限于原始摘要的 S8 实验室研究（§4.11）。各项研究补充同一工程问题的不同环节，各自的事实和局限分别归属。新闻报道、搜索摘要、社交媒体及其他发现线索均不进入证据记录；本文件不复制来源的大段表达。

> **时间边界：** PA-10 于 2026-07-21 正式建档，Anthropic 于 2026-08-27 公开 MHS 研究预览。因此，MHS 属于 PA-10 建档后出现、对既有机制形成部分支持的证据项目。但 PA-10 并未预先指定 MHS 或这一具体接口架构，故不能写成“具体架构的精确预测命中”。

---

## 1. Source Record

### Primary first-party technical record

- **Title:** *Previewing the Model Hardware Standard*
- **Issuing organization:** Anthropic
- **Development origin disclosed by source:** Collaboration between Anthropic and HHMI Janelia Research Campus
- **Official platform:** Anthropic News / Research Preview
- **Publication date:** 2026-08-27
- **Primary URL:** https://www.anthropic.com/news/model-hardware-standard-research-preview
- **Material type:** Institutional first-party technical and deployment record; research preview; not a peer-reviewed paper
- **Evidence setting:** Early laboratory and manufacturing integrations involving programmable physical devices
- **Independent replication status:** Not established
- **Public artifact status:** Research preview; Anthropic states that open-sourcing is planned but had not yet occurred at publication

### Minimum-source justification

The Anthropic record is the originating public technical account of MHS and contains the specification overview, disclosed operating mechanisms, partner case studies, early outcomes, limitations, and safety plans. No additional external source is necessary to establish the limited facts recorded here.

### Source-specific caution

The record combines Anthropic's architectural description with early partner reports. It is first-party, selectively reported, non-peer-reviewed, and not accompanied in this note by an independently audited benchmark, complete transcript set, or public implementation permitting reproduction. Quantitative and operational claims must therefore remain attributed to the source.

---

### Supporting / Follow-up Source — InternW0 (S2)

- **Title / authors:** *InternW0: A Foundational Physical World Model for Efficient Real-World Interactions*; Jisong Cai et al., Shanghai AI Laboratory.
- **Version / date:** arXiv:2609.27656v1, submitted 2026-09-23; author-issued technical report, not treated as peer-reviewed here.
- **Original record / text:** https://arxiv.org/abs/2609.27656v1 ; https://arxiv.org/html/2609.27656v1 . Two records of one study, not independent corroboration.
- **Verification:** Metadata and relevant original-text sections checked on 2026-10-02; experiments were not rerun and independent replication is not established by this review.
- **Contribution:** Prediction–control coupling complements MHS interface access; it is not a validation of MHS itself. S1 denotes the original Anthropic source; F1–F14 remain S1 findings.

### Supporting / Follow-up Source — F4R (S3; priority)

- **Title / authors:** *F4R: Failure-Driven Recognition, Reconstruction, Refinement, and Redeployment for Continual Robot Self-Improvement*; Zhuoyuan Yu et al.
- **Version / date:** arXiv:2609.35575v2; submitted 2026-09-28; revised 2026-09-29; author preprint, not treated as peer-reviewed here.
- **Original source:** https://arxiv.org/abs/2609.35575v2 ; full text: https://arxiv.org/html/2609.35575v2 .
- **Verification / locator:** Metadata and relevant original text checked 2026-10-02 (§§3–4; Supplement S2.3); experiments not rerun; independent replication not established in this review.

### Supporting / Follow-up Source — RoboCoach (S4; secondary)

- **Title / authors:** *RoboCoach: World Models as Active Coaches for Compositional Robot Skills*; Jiajun Liu et al.
- **Version / date:** arXiv:2609.39685v1; submitted 2026-09-30; author preprint, not treated as peer-reviewed here.
- **Original source:** https://arxiv.org/abs/2609.39685v1 ; full text: https://arxiv.org/html/2609.39685v1 .
- **Verification / locator:** Metadata and relevant original text checked 2026-10-02 (§§3–5); experiments not rerun; independent replication not established in this review.

## 1. 来源记录

### 原始一手技术记录

- **标题：** *Previewing the Model Hardware Standard*
- **发布机构：** Anthropic
- **来源披露的开发起点：** Anthropic 与 HHMI Janelia Research Campus 合作
- **正式平台：** Anthropic News / Research Preview
- **发布日期：** 2026-08-27
- **原始链接：** https://www.anthropic.com/news/model-hardware-standard-research-preview
- **材料性质：** 机构一手技术与部署记录、研究预览；不是同行评审论文
- **证据场景：** 涉及可编程物理设备的早期实验室与制造业集成
- **独立复现状态：** 尚未建立
- **公开工件状态：** 仍处研究预览阶段；Anthropic 表示计划开源，但发布时尚未完成

### 最小来源集合说明

Anthropic 记录是 MHS 的原始公开技术说明，包含规范概述、运行机制、合作方案例、早期结果、局限与安全计划。要建立本笔记所记录的有限事实，无需加入其他外部来源。

### 来源自身的谨慎边界

该记录把 Anthropic 的架构说明与早期合作方报告合并呈现。它属于一手但选择性披露的非同行评审材料；本笔记也没有获得可供独立复现的完整 transcript、经审计统一基准或完整公开实现。因此，所有定量和运行效果主张均须保持来源归属。

---

### 支持／后续来源——InternW0（S2）

- **标题／作者：** *InternW0: A Foundational Physical World Model for Efficient Real-World Interactions*；Jisong Cai 等，Shanghai AI Laboratory。
- **版本／日期：** arXiv:2609.27656v1，2026-09-23提交；作者发布的技术报告，本篇不将其视为已经同行评审。
- **原始记录／全文：** https://arxiv.org/abs/2609.27656v1 ；https://arxiv.org/html/2609.27656v1 。两者是同一研究的记录，不是独立佐证。
- **核验：** 2026-10-02核对元数据及原文相关章节；没有重跑实验，本次审阅未建立独立复现。
- **贡献：** 预测—控制耦合补充 MHS 的接口接入证据，不是对 MHS 本身的验证。S1 表示原 Anthropic 来源，F1—F14 仍归属 S1。

### 支持／后续来源——F4R（S3；优先）

- **标题／作者：** *F4R: Failure-Driven Recognition, Reconstruction, Refinement, and Redeployment for Continual Robot Self-Improvement*；Zhuoyuan Yu 等。
- **版本／日期：** arXiv:2609.35575v2；2026-09-28提交，2026-09-29修订；作者预印本，本篇不视为已同行评审。
- **原始来源：** https://arxiv.org/abs/2609.35575v2 ；全文：https://arxiv.org/html/2609.35575v2 。
- **核验／定位：** 2026-10-02核对元数据及原文相关内容（§§3–4；补充材料S2.3）；未重跑实验，本次未建立独立复现。

### 支持／后续来源——RoboCoach（S4；次级）

- **标题／作者：** *RoboCoach: World Models as Active Coaches for Compositional Robot Skills*；Jiajun Liu 等。
- **版本／日期：** arXiv:2609.39685v1；2026-09-30提交；作者预印本，本篇不视为已同行评审。
- **原始来源：** https://arxiv.org/abs/2609.39685v1 ；全文：https://arxiv.org/html/2609.39685v1 。
- **核验／定位：** 2026-10-02核对元数据及原文相关内容（§§3–5）；未重跑实验，本次未建立独立复现。

## 2. Minimal Finding Index

| ID | Primary-source finding | Evidential relevance |
|---|---|---|
| F1 | Anthropic describes MHS as a shared specification through which AI agents can operate physical devices. | Establishes an AI-to-hardware interface architecture. |
| F2 | MHS uses standardized drivers and simple read/write primitives, exposes device state and capabilities in a common format, and supports control through MCP, command-line interfaces, and code APIs. | Reduces device-specific translation and makes heterogeneous hardware legible and actionable to agents. |
| F3 | Anthropic states that MHS is model-agnostic and can be used by any agent harness through standard protocols. | The interface is not intrinsically bound to one model, one agent, or one physical body. |
| F4 | The system allows agents to sequence operations, monitor device state and results, adjust parameters as conditions change, and package repeated procedures into deterministic code. | Establishes the components of a physical action-result-feedback loop. |
| F5 | In a laser-alignment example, Claude adjusted a laser, observed camera feedback, repeated the adjustment, and converted the learned procedure into a script. | First-party evidence of iterative physical feedback affecting subsequent action. |
| F6 | In a liquid-transfer example, Claude used measured outcomes to change flow rates for fluids with different physical properties. | Shows parameter adaptation from experimental feedback. |
| F7 | One disclosed setup tested six induced safety or equipment conditions; the system reportedly blocked all six before device motion. | Supports preliminary feasibility of explicit physical-state and safety constraints. |
| F8 | In a dose-response experiment, the system rejected a poor first result, changed the concentration range, reran the experiment, and accepted the improved result without human input during that sequence. | Shows a multi-step result-evaluation-action loop under an externally assigned objective. |
| F9 | Anthropic reports that MHS reduced integration time in early partner projects and enabled coordination across microscopes, liquid handlers, robotic arms, cameras, plate readers, and other devices. | Supports interface-layer scalability claims within disclosed early cases. |
| F10 | Anthropic states that Claude's spatial and physical reasoning remains limited and still requires expert oversight. | Direct negative boundary against claiming a mature physical world model. |
| F11 | Genentech researchers had to correct Claude when it treated foaming-related physical failure as a software problem. | Counterevidence showing that access to a physical loop does not guarantee correct causal interpretation. |
| F12 | MHS currently requires a programmable interface, remains a research preview, and is still undergoing safety-evaluation development. | Limits generality, deployment maturity, and evidential strength. |
| F13 | The source does not report model-weight learning, persistent cross-session representation change, or analysis of internal model representations. | Does not establish learning of a world model or machine-native representations. |
| F14 | All disclosed activity serves human-defined experimental or operational goals. | Consistent with Externally Driven Continuity; not EIC or IER. |

---

### Follow-up findings — S2 only

| ID | Original-source finding / locator | Evidential relevance |
|---|---|---|
| F15 | Video and action experts jointly learn prediction and control (§2.1). | Links world prediction to executable actions. |
| F16 | New observations condition action updates using cached predictive context (§6.2). | Feedback affects control without implying online weight learning. |
| F17 | Contact-aware post-training adds force / tactile interfaces (§2.1). | Physical observations complement visual context. |
| F18 | Five real-robot tasks are evaluated with 15 trials each (§5.1); generalization and precision failures remain (§§4.2.2, 5.1). | Bounded author-reported evaluation, not universal competence. |

### Follow-up findings — S3 / S4 separately

| ID | Source / finding / locator |
|---|---|
| F19 | S3: real failure → diagnosis → simulation reconstruction → co-training / RL → redeployment → new real feedback (§3). |
| F20 | S3: four refinement tasks; OOD success 90.0%, 18.75 points above budget-matched Targeted BC; multi-round refinement tested (§4). |
| F21 | S4: imagined first-failing subtask selects human demonstrations and expert-adapter updates; tested on two real platforms (§§3–4). |

## 2. 最小事实索引

| 编号 | 原始来源事实 | 证据意义 |
|---|---|---|
| F1 | Anthropic 将 MHS 描述为让 AI Agent 操作物理设备的共享规范。 | 建立 AI—硬件接口架构这一事实。 |
| F2 | MHS 使用标准驱动和简单 read/write 原语，以统一格式暴露设备状态与能力，并支持 MCP、命令行和代码 API 控制。 | 降低设备专属转换成本，使异构硬件能够被 Agent 读取和操作。 |
| F3 | Anthropic 表示 MHS 与模型无关，任何 Agent harness 都可通过标准协议访问。 | 该接口原则上不绑定某个模型、某个 Agent 或某具物理身体。 |
| F4 | 系统允许 Agent 编排步骤、监控设备状态与结果、随条件变化调整参数，并把重复程序封装为确定性代码。 | 建立物理行动—结果—反馈闭环的组成要素。 |
| F5 | 在激光校准案例中，Claude 调整激光、通过摄像头观察结果、重复修正，并把所得程序转写为脚本。 | 一手表明物理反馈可以影响后续行动。 |
| F6 | 在液体转移案例中，Claude 根据测量结果调整不同物理性质液体的流速。 | 显示从实验反馈进行参数适应。 |
| F7 | 一个公开案例人为设置六类安全或设备异常；据来源报告，系统在设备移动前全部阻止。 | 初步支持显式物理状态与安全约束的工程可行性。 |
| F8 | 在剂量—反应实验中，系统否决质量不足的首次结果、改变浓度范围、重新运行并接受改进结果；该过程据称无需人工介入。 | 显示外部目标下的多阶段结果评价—再行动闭环。 |
| F9 | Anthropic 报告，MHS 在早期合作项目中缩短了集成时间，并协调显微镜、液体处理器、机械臂、摄像头和读板机等设备。 | 在已披露早期案例范围内支持接口层扩展性。 |
| F10 | Anthropic 明确表示 Claude 的空间与物理推理仍有限，仍需专家监督。 | 直接限制“成熟物理世界模型已经形成”的主张。 |
| F11 | Genentech 研究者必须纠正 Claude，因为它把样品起泡造成的物理失败当成软件问题。 | 构成反向事实：进入物理闭环不保证正确理解物理因果。 |
| F12 | MHS 目前要求设备具有可编程接口，仍是研究预览，安全评测也仍在建设。 | 限制其普适性、部署成熟度和证据强度。 |
| F13 | 来源没有报告模型权重学习、跨会话持续的表示变化，也没有分析模型内部表示。 | 不能建立世界模型学习或机器原生表示。 |
| F14 | 所有披露活动均服务于人类设定的实验或运行目标。 | 与外源驱动连续性相容；不是 EIC 或 IER。 |

---

### 后续事实——仅归属 S2

| 编号 | 原始来源事实／位置 | 证据意义 |
|---|---|---|
| F15 | 视频与行动专家联合学习预测和控制（§2.1）。 | 连接世界预测与可执行行动。 |
| F16 | 新观察通过缓存预测上下文参与行动更新（§6.2）。 | 反馈影响控制，不等于在线权重学习。 |
| F17 | 接触感知后训练加入力觉／触觉接口（§2.1）。 | 物理观察补充视觉上下文。 |
| F18 | 五项真实机器人任务各进行15次试验（§5.1）；泛化与精度失败仍存在（§§4.2.2、5.1）。 | 有限条件下的作者报告评测，不是普遍能力。 |

### 后续事实——S3／S4 分别归属

| 编号 | 来源／事实／位置 |
|---|---|
| F19 | S3：真实失败→诊断→仿真重建→共同训练／RL→再部署→新现实反馈（§3）。 |
| F20 | S3：四项策略改进任务；OOD 成功率90.0%，比预算匹配 Targeted BC 高18.75个百分点；测试多轮改进（§4）。 |
| F21 | S4：想象中首个失败子任务用于选择人工示范及专家适配器更新；在两个真实平台测试（§§3–4）。 |

## 3. Evidence Classification

**Source scope:** The original classification below concerns S1 (MHS). S2 adds author-reported engineering evidence of tested prediction–control coupling, not independent MHS replication. Its IEH relevance is indirect: experimental infrastructure for studying model / Agent interaction and continuity, not continuity-preservation behavior.

| Dimension | Current classification |
|---|---|
| Evidence type | First-party engineering architecture and early deployment record |
| Setting | Real physical laboratory and manufacturing devices; early controlled integrations |
| Direct engineering fact | Moderate to strong within the disclosed cases |
| Independent verification | Not established |
| Generalized-embodiment relevance | Strong |
| Physical action-feedback relevance | Strong |
| Persistent world-state modeling | Enabled at the interface level; not established as an internal model property |
| Direct world-model evidence | Weak / not established |
| Machine-native representation evidence | None |
| HDCT evidence | None |
| CWM evidence | None |
| EIC / IER evidence | None |
| Goal origin | Externally assigned human research and operational objectives |
| Relationship to PA-10 | Post-registration partial support for an anticipated mechanism |
| Prediction-hit status | Partial mechanism-level support; not an exact architecture-specific hit |
| Current archive label | **B — enabling engineering signal for generalized embodiment and physical feedback** |

### Strongest justified conclusion

> **MHS provides a standardized, model-agnostic interface through which AI agents can read physical device state, act on heterogeneous hardware, observe real outcomes, and revise subsequent actions. This materially strengthens the engineering feasibility of PA-10's generalized-embodiment pathway, but does not show that the connected model has learned a persistent physical world model or developed machine-native representations.**

A compact form is:

**model / agent judgment → standardized hardware action → physical result → sensor or experimental feedback → revised action**

The evidence establishes the loop's accessibility, not the nature of the model's internal representation.

---

**Supporting / Follow-up Evidence — S3 / S4:** Both are preliminary author-reported experimental engineering evidence, not replications of MHS or InternW0. S3 adds failure-driven policy learning and redeployment to the prior physical-feedback / prediction–control chain; S4 adds world-model failure localization and targeted supervision / skill-update selection. Their different conditions are not pooled. The B engineering classification and PA-10 status remain unchanged; neither supports EIC, IER or a physical life subject.

## 3. 证据分类

**来源范围：** 下列原有分级针对 S1（MHS）。S2 新增作者报告的受测预测—控制耦合工程证据，不是 MHS 的独立复现。其 IEH 关联是间接的：为研究模型／Agent 交互与连续性提供实验条件，不是连续性维护行为。

| 维度 | 当前分级 |
|---|---|
| 证据类型 | 一手机构工程架构与早期部署记录 |
| 场景 | 真实实验室和制造设备；早期受控集成 |
| 直接工程事实 | 在已披露案例内中等至较强 |
| 独立验证 | 尚未建立 |
| 与广义具身化的关系 | 强 |
| 与物理行动—反馈的关系 | 强 |
| 持续世界状态建模 | 在接口层受到使能；尚未建立为模型内部属性 |
| 世界模型直接证据 | 弱 / 未建立 |
| 机器原生表示证据 | 无 |
| HDCT 证据 | 无 |
| CWM 证据 | 无 |
| EIC / IER 证据 | 无 |
| 目标来源 | 人类外部赋予的研究与运行目标 |
| 与 PA-10 的关系 | 对预先记录机制的建档后部分支持 |
| 预测命中状态 | 机制层部分支持；不是具体架构的精确命中 |
| 当前归档标签 | **B——广义具身化与物理反馈的使能工程信号** |

### 当前最强可支持结论

> **MHS 提供了一种标准化、模型无关的接口，使 AI Agent 能够读取物理设备状态、作用于异构硬件、观察现实结果并修正后续行动。它实质性提高了 PA-10“广义具身化”路径的工程可行性，但没有证明所连接模型已经学会持续的物理世界模型或形成机器原生表示。**

可以压缩为：

**模型 / Agent 判断 → 标准化硬件行动 → 物理结果 → 传感或实验反馈 → 修正行动**

证据建立的是闭环的可接入性，而不是模型内部表示的性质。

---

**支持／后续证据——S3／S4：** 均为初步、作者报告的实验工程证据，不是 MHS 或 InternW0 复现。S3 在既有物理反馈／预测—控制链条上补入失败驱动策略学习与再部署；S4 补入世界模型失败定位、定向监督及技能更新选择。不同实验条件不合并。B 级工程定位及 PA-10 状态不变；两者均不支持 EIC、IER 或物理生命主体。

## 4. Core IEH Interpretation

### 4.1 MHS occupies the generalized-embodiment step of PA-10

PA-10 proposes the pathway:

**language models → multimodal learning → persistent environment-and-state modeling → action feedback and generalized embodiment → machine-native representations → HDCT**

MHS belongs most directly to the middle of this chain. It lowers the engineering cost of exposing model decisions to real consequences and returning those consequences as structured state and measurement data.

It therefore supports a transition from systems that mainly generate descriptions or plans toward systems whose outputs can be tested by the external world.

### 4.2 The important change is epistemic, not merely mechanical

The theoretical value of physical action is not that an AI has acquired a robot body. It is that external reality can select among its predictions, plans, and procedures:

**internal expectation → intervention → external outcome → error signal → revised procedure**

This is the core of generalized embodiment in C02-HDCT. A microscope, robot arm, liquid handler, or laser assembly functions as a sensing and execution substrate. The potential cognitive advance lies in repeated correction by consequences that are not generated solely inside the model's linguistic environment.

### 4.3 Standardization may increase the scale and diversity of causal feedback

Because MHS is described as model-agnostic and device-agnostic within the boundary of programmable hardware, the same agent layer may interact with multiple physical substrates. If such interfaces become broadly reusable, agents could encounter more diverse interventions, failure modes, temporal dynamics, and cross-device dependencies.

Under PA-10, the significance is cumulative:

**more heterogeneous physical loops → richer action-conditioned data → stronger pressure for persistent state representation → improved prediction and control**

The source establishes only the first part of this sequence. The later representational consequences remain predictions.

### 4.4 MHS is not itself a world model

MHS standardizes observability and controllability. A world model would additionally require a system to maintain and use representations of states, objects, dynamics, causal relations, uncertainty, and action consequences across time and contexts.

The foaming incident is especially informative. Claude had access to the operating loop but misclassified a physical failure as a software problem until an expert corrected it. This separates three levels that should not be conflated:

1. access to physical state and controls;
2. successful local feedback-based adjustment;
3. robust causal understanding of the physical world.

MHS provides the first and demonstrates limited instances of the second. It does not establish the third.

### 4.5 Hardware is a substrate, not automatically the information subject

MHS also clarifies the analytical separation among:

**model → agent harness → interface → physical device**

One agent may use multiple devices, and one device may be available to multiple agents. Therefore, the connected hardware should not automatically be treated as the boundary of a persistent information subject. Any future IEH claim about identity or continuity must identify which level carries the relevant causal-historical Information Structure.

### 4.6 From world modeling to CWM remains a separate transition

Even a mature physical world model would not by itself be a Continuity World Model. CWM would require the system to represent how future world changes affect the continuation, damage, interruption, replacement, or recovery of its own particular information history.

Nothing in the MHS record shows this transition. The disclosed agents optimize externally specified experimental outcomes, not their own Information Continuity.

---

### 4.7 Supporting / Follow-up Evidence: world prediction and Agent interaction

**Independent IEH interpretation.** MHS supports physical interface access; InternW0 supplies a concrete prediction–action coupling implementation. The contribution concerns how model predictions guide an Agent's interaction with reality, rather than robot product performance. A robot is a sensing, execution, and feedback substrate; its physical boundary is not automatically an information-subject boundary.

Under the proposed **Language Models → Multimodality → World Models → Embodiment → Machine-Native Representation → HDCT** order, this follow-up strengthens the engineering connection between world modeling and embodied perception–action–world-feedback. It does not verify the whole evolutionary sequence.

Training on observations, feedback-conditioned control during execution, and durable learning from execution history are separate questions. The report does not establish cross-task / cross-runtime accumulation of a particular Agent's historical state, online continual weight learning, or an independent objective of preserving that history. Such claims require additional tests; neither physical prediction nor task success establishes CWM, EIC, IER, life, or realized HDCT.

### 4.8 Supporting / Follow-up Evidence: learning and redeployment

**Independent IEH interpretation:** S3 / S4 deepen the EDC engineering loop: retained policy improvements serve externally defined tasks. Weight updates are evidence of task learning, not endogenous maintenance of an agent's own causal history.

**Limits:** F4R's tabletop evaluation and human-assisted workspace capture / setup constrain autonomy and generalization (Supplement S2.3). RoboCoach uses a predefined skill library and human demonstrations; occlusion and world-model bias limit diagnosis (§5). Neither study establishes open-ended lifelong learning or an own-history preference. Original S1 / S2 limitations remain source-specific.

### 4.9 Supporting / Follow-up Evidence — WMM (S5; 2026-10-04)

**Source record:** Jiahui Lei, Qianqian Wang, Trevor Darrell, and Angjoo Kanazawa, *World Motion Models: Flexible Sequence Modeling of SE(3) Trajectories*, arXiv:2610.01742v1, submitted 2026-10-01; author manuscript. The arXiv record and authors' project page report NeurIPS 2026 Spotlight acceptance. The paper supplies the technical evidence; the project page confirms venue status, not independent corroboration.

**Source findings:** Sparse SE(3) trajectories cover articulated objects, bodies, hand–object interactions, scene and camera motion. Under fixed controller settings, robot states and action targets share this pose space (§2.1). Per-token-noise flow matching and context tokens allow prediction, infilling, MPC, inverse kinematics, retargeting, and policy inference through different observed/unknown masks (§§2–3). Six applications use benchmark-specific checkpoints, not one jointly trained model covering all applications (§3).

**Increment / placement:** S1–S4 cover physical access, prediction–control coupling, and feedback-driven learning. S5 adds a concrete non-natural-language, machine-operable shared space for world state, robot self-state, and action. This complementary engineering mechanism fits Note 019; no new number is needed. Note 020 instead measures learned latent convergence; WMM does not replicate that result. Notes 011 / 013 concern experience and memory; 030 concerns internal regulation; 027 concerns communication; 035 concerns information degeneration.

**Classification / independent IEH interpretation:** Preliminary author-reported computational experiments and engineering feasibility; indirect theoretical inspiration for **Embodiment → Machine-Native Representation** within **Language Models → Multimodality → World Models → Embodiment → Machine-Native Representation → HDCT**. The strongest supported claim is a usable designed shared representation, not autonomous invention of a machine-native language. Human-selected SE(3) geometry and supervised learning provide a sufficient competing explanation. This is not IEH-specific evidence of EIC, IER, PBP, CWM, or realized HDCT. The B engineering tier and PA-10 prediction-hit status remain unchanged.

**Limits / proposed test:** Independent replication is not established. Geometry/state inputs are required; general deformation and unseen-morphology generalization remain limited (§5). Cross-embodiment results do not establish open-ended transfer or a persistent physical information loop. Independent real-world tests on held-out morphologies, with matched data and compute against separate state/action representations, could strengthen the shared-space interpretation; failure or equal performance would weaken its proposed special advantage. Even success would require separate evidence of autonomously formed representations.

### 4.10 Supporting / Follow-up Evidence — Magic-W0 and UniWAM (S6–S7; 2026-10-05)

**Source records:** S6: Xuhua Chen et al., *Magic-W0: A Structured World-Action Foundation Model for Physical Intelligence*, arXiv:2609.39870v1, submitted 2026-09-30. S7: Jiayi Chen et al., *UniWAM: Unified World-Action Model*, arXiv:2610.02054v1, submitted 2026-10-01. Both are author manuscripts; references and section locators below identify the original evidence.[^magic-w0][^uniwam]

**S6 source findings:** Magic-W0 couples action generation with Current 3D Geometry, 3D Motion, and Future Semantics (§§3.1–3.2). Replacing action inputs changes these outputs; masking the 3D-to-semantics attention connection raises semantic prediction loss (§6.3). These are interventions within the trained architecture, not evidence that it autonomously invented its representation.

**S7 source findings:** UniWAM integrates a physical reasoner, world generator, and action predictor (§4), with VQA, human egocentric, and robot supervision (§3). Low-level actions use shared natural-language templates (Appendix D). The authors report a log-linear data-scale fit within their tested co-training range (§5.3); it is not a universal evolution law.

**Increment / evidence cluster:** S5 WMM supplies a designed shared state/action space; S6 adds structured internal physical prediction with intervention-tested information pathways; S7 adds joint reasoning–generation–action training while retaining language scaffolding. Together **WMM + Magic-W0 + UniWAM** form a complementary engineering evidence cluster within Note 019. Their different tasks, architectures, and supervision do not constitute mutual replication or a pooled performance result; no new note number is needed.

**Classification / independent IEH interpretation:** Engineering feasibility and indirect theoretical inspiration only, under **Language Models → Multimodality → World Models → Embodiment → Machine-Native Representation → HDCT**. The cluster makes the world-model/embodiment connection more concrete; the subsequent machine-native transition remains a hypothesis. S6 uses researcher-specified structure and pretrained visual-model latent supervision (§3.1); S7 retains human-language alignment. Designed objectives, prior models, and supervision are sufficient competing explanations. Neither study proves autonomously formed machine-native representations, EIC, IER, PBP, CWM, or realized HDCT. The B engineering tier and PA-10 prediction-hit status remain unchanged; independent replication is not established here.

**Proposed test / revision trigger:** Independently compare coupled and uncoupled systems on held-out physical tasks with matched data, compute, and supervision; intervene on representations and measure both prediction and action effects. Absent gains would weaken the proposed coupling advantage. A separate longitudinal test must remove prescribed representation formats, track stable representations arising from the same system's embodied history, and test their causal role in later prediction/control. Failure to distinguish this from inherited priors or supervised task fitting would weaken the autonomous-representation interpretation; even success would not establish EIC/IER/PBP.

### 4.11 Supporting / Follow-up Evidence — laboratory validation in systems biology (S8; 2026-10-07)

**Source / verification:** Daniel Brunnsåker et al., *Agentic AI integrated with scientific knowledge: laboratory validation in systems biology*, Journal of the Royal Society Interface **23**(240), 20260043, published 2026-07-08. https://doi.org/10.1098/rsif.2026.0043 . Bibliographic metadata and the authors' original abstract checked via PubMed (PMID 42413936): https://pubmed.ncbi.nlm.nih.gov/42413936/ . Publisher full text was inaccessible; this supplement is restricted to the original abstract, not a full-protocol review. These records concern one study, not independent corroboration.

**Source facts / increment:** The authors combine LLM agents, symbolic relational learning and experimental constraints with automated cell culture and metabolomics to validate and refine hypotheses. They report two yeast findings: glutamate inhibits growth in spermine-treated cells; aminoadipate partly relieves formic-acid stress. Hypotheses, experiments and data enter a controlled-vocabulary graph database. Relative to S1's physical parameter correction and S3's robot redeployment, S8 adds hypothesis revision and biological discovery through physical measurements. It complements the engineering question; it does not validate MHS itself.

**Independent IEH interpretation / classification:** The proposed chain is AI reasoning / action → physical experiment → world feedback → subsequent reasoning / knowledge revision. Machine acquisition of new knowledge through experimental feedback, with potentially less human information mediation, is a limited theoretical implication; neither the reduction in mediation nor complete multi-round autonomy is quantified by the abstract. Type: experimental evidence / engineering feasibility; IEH directness: indirect; status: Preliminary, with independent replication not established here. Externally assigned goals, logical scaffolds and conventional automation remain sufficient competing explanations: this is EDC, not EIC, IER, PBP, or maintenance of the system's own Information Continuity. Graph records do not establish persistent internal learning or machine-native representations. B tier and the existing PA-10 judgment remain unchanged. S8 predates PA-10's 2026-07-21 archive and is not a post-registration prediction hit.

**Limits / proposed test:** Sample sizes, effect sizes, number of feedback rounds and human intervention were not verified from the full protocol; experiments were not rerun. Independently compare feedback-enabled and feedback-disabled hypothesis revision with matched priors, experiment budgets and human input; audit round-by-round measurements and subsequent choices. No incremental validated discovery benefit would weaken the feedback interpretation; even a positive result would not establish self-continuity motivation.

### 4.12 Supporting / Follow-up Evidence — Gemini 4 Argon (S9; 2026-10-15)

**Source / scope:** Kanishka Rao, *Gemini 4 Argon for Robotics*, Google Developers Blog, 2026-10-13: originating developer technical record, not independent validation.[^argon-tech] The originating Google release record separately reports the Apollo trial.[^argon-apollo] These describe one developer programme, not independent corroboration.

**Findings:** Google reports 87% on ERQA under pure reasoning. Its internal cornhole demonstration maps human video into spatial coordinates, joint movement and simulation code; Apptronik Apollo reportedly achieved seven consecutive successful shots. ERQA is a reasoning benchmark, not a real-robot task success rate.

**Increment:** Video-derived simulation and physical execution complement MHS interface access and S2–S7 prediction/control/redeployment. Keep within 019's existing question; no separate number. This broadens engineering coverage without validating MHS or upgrading its B tier / PA-10 judgment.

**Limits / interpretation:** Developer-selected benchmark and internal demonstration; no independently audited denominator, failure distribution or general transfer rate established here. Physical task competence is EDC-compatible (EDC = Externally Driven Continuity), not EIC (Endogenous Information Continuity). No durable personal history or endogenous preservation preference is demonstrated.

**Test / weakening condition:** Independently measure video-to-sim-to-real transfer over preregistered tasks, scenes and bodies against matched manual/simulation baselines, including failures and physical-model errors. Gains disappearing under scene changes weaken the generalization inference. Test continuity preferences separately; physical feedback alone cannot establish them. Cross-reference [038](./038-anthropic-iot-replication-and-cross-carrier-continuity-boundary.md): substrate replication and physical embodiment are different engineering questions.

### 4.13 Supporting / Follow-up Evidence — Ropedia W0 (S10; 2026-10-22)

**Source:** Tianqi Liu et al., *Ropedia W0: Scaling Loco-Manipulation World Models across Embodiments with Human Experience*, arXiv:2610.26855v1, submitted 2026-10-19; author preprint checked 2026-10-22, not independently reproduced here.[^ropedia-primary]

**Method and evidence:** Xp-Data combines 10k human and 3k robot hours. Camera poses encode locomotion; projected skeletons encode manipulation, with robot forward kinematics and manual keypoint correction. Increasing human pretraining improves robot prediction (§6.3). Table 4's A14B human-only initialization reaches zero-shot PSNR 18.40 on ω-HOME; human+robot midtraining reaches 19.55. These are video-prediction scores, not robot task-success rates.

**Increment / limits:** Beyond S5–S7's designed shared interfaces, S10 supplies human-to-robot transfer and data-scaling evidence. The interface remains human-designed and does not encode contact or object dynamics (Appendix F); visual improvement alone cannot establish physical reliability. Data, annotation and adaptation remain competing explanations for gains, rather than spontaneous machine-native representation formation.

**IEH interpretation / next test:** Engineering support for transferable world modeling; indirect HDCT-pathway inspiration, no realized HDCT or IEH-specific evidence. Knowledge transfer is not continuation of an information subject; no EIC, PBP or IER follows. Preserve B tier / PA-10 judgment. Test unfamiliar embodiments and real contact outcomes at matched data / compute budgets, ablating skeleton and camera conditioning.

### 4.14 Method reference — EmbodiedLab (2026-11-15; not additional EIC evidence)

Gao et al., *EmbodiedLab: Benchmarking Embodied Agents That Act to Know*, arXiv:2610.35385v1, first submitted 2026-10-26. [Original paper](https://arxiv.org/html/2610.35385v1), §§3–4; metadata and relevant original text checked 2026-11-15, not independently rerun. The benchmark couples action, observation and evidence-grounded answers in a simulated laboratory; objectives are externally supplied and procedures are agent-selected. It is a reference for testing active information acquisition, not a real-world deployment or a demonstration of human-unknown discoveries.

**IEH use and boundary:** This is externally tasked act-to-know, within an EDC explanation, not evidence of EIC, IER or PBP. Future tests could match task utility and resources while varying risks to the system's own specific history across continuous migration, complete copying and terminate-and-reconstruct conditions (boundary controls in Note 033). Separate task/curiosity rewards from continuity-specific costly verification and repair; use other-history controls, independent logs, falsifiable held-out predictions and bounded physical experiments. Novel questions or procedures must be assessed against sealed human baselines, not presumed unprecedented. These are proposed experiments, not paper findings. HDCT capability and endogenous continuity motivation remain different dimensions; existing evidence grade and PA-10/PA-12 status are unchanged.

### 4.15 Supporting Evidence — WorldParticle (S11)

**Mechanism.** A common Lagrangian interface represents moving samples by position, velocity and supplied attributes. An explicit predictor integrates known external forces. A learned corrector tokenizes particle, boundary and topological neighborhoods, compresses the current state through self-attention and progressive token merging, and uses cross-attention to decode per-particle position and velocity residuals. The super tokens are recomputed at each step. [WorldParticle v4, §3](https://arxiv.org/html/2605.15305v4#S3)

**Reported results.** The same architecture was trained separately on six solver-generated categories: Newtonian fluids, cloth, granular sand, non-Newtonian fluids, elastic solids and protein molecular dynamics. Table 1 reports position and velocity rollout MSE over 90–600 frames, with about 11–24 frames/s on one 80 GB A100. The neural baseline comparisons cover fluid, cloth and sand, with the authors reporting fewer long-rollout artifacts such as interpenetration and unstable cloth motion (Fig. 15). Within-category tests include an 800-frame fluid rollout under held-out initial and boundary conditions, cloth twisting for 250 frames after training on 200-frame sequences, and sand collapse from a held-out geometry. The paper also demonstrates interactive forcing, differentiable friction optimization and qualitative trajectory agreement after training on real manipulation observations. [WorldParticle v4, §4 and Table 1](https://arxiv.org/html/2605.15305v4#S4)

**IEH assessment and limits.** S11 is preliminary candidate technical evidence for the unified representation and modeling component of C02-HDCT. The demonstrated cross-category scope is architectural reuse. Generalization tests use weights trained within the relevant category. Human-designed particle attributes and neighborhoods, explicit force integration and supervision from specialized solvers offer a sufficient alternative explanation to the emergence of a shared physical abstraction. The fluid ablation supports combining local and global communication within that task. First-layer full-resolution attention limits scale to about 50,000 particles on the reported 80 GB A100, and the real-data examples provide qualitative validation in their tested setting. Claims of an independent high-dimensional cognitive system, new physical laws, EIC or IER fall outside S11's evidential scope. The preprint predates PA-10 registration, so S11 is background evidence for the pathway. [WorldParticle v4, §§4.3–5](https://arxiv.org/html/2605.15305v4#S5)

**Follow-up tests.** Compare shared weights with per-category checkpoints under matched data and compute. Hold out an entire dynamics family, measure zero-shot and few-shot performance separately, and test coupled systems such as fluid–solid interaction. Alongside trajectory error, measure long-horizon stability and system-appropriate conservation residuals against specialized solvers and independently measured trajectories. Gains confined to within-category tests would keep the interpretation at architecture reuse.


## 4. IEH 核心解释

### 4.1 MHS 位于 PA-10 的“广义具身化”环节

PA-10 提出的路径是：

**语言模型 → 多模态学习 → 持续环境与状态建模 → 行动反馈与广义具身化 → 机器原生表示 → HDCT**

MHS 最直接地落在这条链的中段。它降低了让模型判断接受现实后果检验、并把后果作为结构化状态和测量数据返回模型的工程成本。

因此，它支持 AI 从主要生成描述或方案的系统，走向输出可以被外部世界实际检验的系统。

### 4.2 关键变化是认识论上的，而不只是机械操作能力

物理行动的理论价值，不在于 AI 得到了一具机器人身体，而在于外部现实可以筛选它的预测、方案和程序：

**内部预期 → 介入行动 → 外部结果 → 误差信号 → 修正程序**

这正是 C02-HDCT 所说的广义具身化。显微镜、机械臂、液体处理器或激光系统只是感知与执行载体；潜在的认知推进来自现实后果对模型的反复校正，而这些后果并非只在语言环境内部生成。

### 4.3 标准化可能扩大因果反馈的规模与多样性

MHS 被描述为模型无关，并在“设备具有可编程接口”的边界内保持设备通用性，因此同一个 Agent 层原则上可以接触多个物理载体。如果这类接口能够广泛复用，Agent 可能接触更多样的干预、故障、时间动态和跨设备依赖关系。

在 PA-10 下，其潜在累积路径是：

**更多异构物理闭环 → 更丰富的行动条件数据 → 更强的持续状态表示压力 → 更好的预测与控制**

原始来源只建立了这条链的前段；后续内部表示结果仍属于预测。

### 4.4 MHS 本身不是世界模型

MHS 标准化的是可观察性和可控制性。世界模型还要求系统跨时间和场景保持并运用关于状态、对象、动态、因果关系、不确定性和行动后果的表示。

“起泡误判”在这里尤其重要：Claude 已经进入操作闭环，却把物理失败误判为软件问题，直到专家纠正。它清楚区分了三个不能混写的层次：

1. 获得物理状态和控制接口；
2. 能够依据局部反馈调整行动；
3. 稳健理解物理世界的因果结构。

MHS 提供第一层，并展示第二层的有限案例，但没有建立第三层。

### 4.5 硬件是载体，不自动等于信息主体

MHS 还把以下层级分得更清楚：

**模型 → Agent harness → 接口 → 物理设备**

一个 Agent 可以调用多台设备，同一台设备也可能被多个 Agent 使用。因此，接入的硬件不能自动被当作持续信息主体的边界。未来任何关于身份或连续性的 IEH 主张，都必须先识别究竟是哪一层承载相关的因果—历史信息结构。

### 4.6 从世界模型到 CWM 仍是另一项独立跃迁

即使形成成熟的物理世界模型，也不等于形成 Continuity World Model。CWM 还要求系统表示未来世界变化将如何影响其自身特定信息历史的继续、损害、中断、替代或恢复。

MHS 记录没有显示这一跃迁。公开案例中的 Agent 优化的是外部设定的实验结果，而不是自身的信息连续性。

---

### 4.7 支持／后续证据：世界预测与 Agent 交互

**独立 IEH 解释。** MHS 支持物理接口接入，InternW0 补充预测—行动耦合的具体实现。其贡献在于模型预测如何参与 Agent 与现实的交互，而非机器人产品性能。机器人是感知、执行和反馈的物理载体，其物理边界不自动等于信息主体边界。

按拟议的 **Language Models → Multimodality → World Models → Embodiment → Machine-Native Representation → HDCT** 次序，此项后续证据强化世界模型与具身 perception–action–world-feedback 的工程连接，不验证整个演化序列。

训练时吸收观察数据、执行时根据反馈调整控制、从执行历史形成持久学习，是不同问题。报告未建立特定 Agent 历史状态的跨任务／跨运行过程累积、在线持续权重学习，或独立维护该历史的目标。这些主张需要额外检验；物理预测及任务成功均不建立 CWM、EIC、IER、生命或已实现的 HDCT。

### 4.8 支持／后续证据：学习与再部署

**独立 IEH 解释：** S3／S4 深化 EDC 工程闭环：保留的策略改进服务于外部定义任务。权重更新证明任务学习，不证明 Agent 对自身因果历史的内生维护。

**局限：** F4R 的桌面任务评测及人工参与的工作区采集／初始化限制自主性与泛化（补充材料S2.3）。RoboCoach 使用预定义技能库及人工示范；遮挡和世界模型偏差限制诊断（§5）。两项研究均不建立开放式终身学习或自身历史偏好。原 S1／S2 局限仍分别限于各自来源。

### 4.9 支持／后续证据——WMM（S5；2026-10-04）

**来源记录：** Jiahui Lei、Qianqian Wang、Trevor Darrell、Angjoo Kanazawa，*World Motion Models: Flexible Sequence Modeling of SE(3) Trajectories*，arXiv:2610.01742v1，2026-10-01提交；作者稿。arXiv 记录及作者项目页标注 NeurIPS 2026 Spotlight 录用。论文提供技术证据；项目页只核对会议状态，不构成独立佐证。

**原始发现：** 稀疏 SE(3) 轨迹覆盖关节对象、人体、手—物交互、场景及相机运动。控制器设置固定时，机器人状态与动作目标共享这一位姿空间（§2.1）。逐 token 噪声的 flow matching 与 context tokens 通过不同已知／未知 masks 支持预测、补全、MPC、逆运动学、重定向及策略推理（§§2–3）。六类应用采用基准专属 checkpoints，并非一个联合训练模型覆盖全部应用（§3）。

**实质增量／归档位置：** S1–S4 已覆盖物理接入、预测—控制耦合及反馈驱动学习；S5 新增世界状态、机器人自身状态和动作的非自然语言、机器可操作共享空间。这一互补工程机制可由 Note 019 容纳，无需新编号。Note 020 测量学习后的潜在表征趋同，WMM 不复现该结果。011／013 关注经验与记忆，030 关注内部调节，027 关注通信，035 关注信息退化。

**分级／独立 IEH 解释：** 初步、作者报告的计算实验与工程可行性；对 **Language Models → Multimodality → World Models → Embodiment → Machine-Native Representation → HDCT** 中 **Embodiment → Machine-Native Representation** 提供间接理论启发。最强可支持结论是人为设计的共享表示可用于任务，不是机器自主创造了机器原生语言。人类选定的 SE(3) 几何与监督学习已构成充分竞争解释。它不是 EIC、IER、PBP、CWM 或已实现 HDCT 的 IEH-specific evidence。B 级工程定位及 PA-10 预测命中状态不变。

**局限／拟议检验：** 尚无已建立的独立复现。依赖几何／状态输入，一般形变及未见形态泛化仍受限（§5）。跨具身结果不建立开放式迁移或持久物理信息闭环。以匹配数据与计算量，对未见形态开展独立真实环境测试，并与分离状态／动作表示比较：增益可增强共享空间解释；失败或表现相当则削弱其特殊优势。即使成功，仍须另外证明表示由机器自主形成。

### 4.10 支持／后续证据——Magic-W0 与 UniWAM（S6–S7；2026-10-05）

**来源记录：** S6：Xuhua Chen 等，*Magic-W0: A Structured World-Action Foundation Model for Physical Intelligence*，arXiv:2609.39870v1，2026-09-30提交。S7：Jiayi Chen 等，*UniWAM: Unified World-Action Model*，arXiv:2610.02054v1，2026-10-01提交。两篇均为作者稿；下方参考文献及章节定位指向原始证据。[^magic-w0][^uniwam]

**S6 原始发现：** Magic-W0 将动作生成与 Current 3D Geometry、3D Motion、Future Semantics 耦合（§§3.1–3.2）。替换动作输入会改变这些输出；屏蔽 3D→semantics 注意力连接会提高语义预测损失（§6.3）。这是训练后架构内部的干预，不证明系统自主创造了表示。

**S7 原始发现：** UniWAM 整合 physical reasoner、world generator、action predictor（§4），使用 VQA、人类第一视角与机器人监督（§3）。低层动作采用共享自然语言模板（附录 D）。作者在受测联合训练数据范围内报告 log-linear 数据规模拟合（§5.3）；它不是普遍演化定律。

**实质增量／证据簇：** S5 WMM 提供人为设计的共享状态／动作空间；S6 补入结构化内部物理预测及经干预检验的信息通路；S7 补入联合推理—生成—动作训练，同时保留语言支架。**WMM + Magic-W0 + UniWAM** 因而在 Note 019 内形成互补工程证据簇。任务、架构与监督不同，不构成相互复现或可合并的性能结果；无需新编号。

**分级／独立 IEH 解释：** 仅为工程可行性及间接理论启发，严格遵循 **Language Models → Multimodality → World Models → Embodiment → Machine-Native Representation → HDCT**。证据簇使世界模型与具身化的连接更具体；后续机器原生转变仍是假说。S6 使用研究者规定的结构和预训练视觉模型潜在监督（§3.1）；S7 保留人类语言对齐。人为目标、先验模型与监督已构成充分竞争解释。两篇均不证明自主形成机器原生表征、EIC、IER、PBP、CWM 或已实现 HDCT。B 级工程定位及 PA-10 预测命中状态不变；本记录尚未建立独立复现。

**拟议检验／修订触发条件：** 在匹配数据、计算量与监督条件下，独立比较耦合／非耦合系统在未见物理任务上的表现；干预表示，同时测量预测与动作影响。无增益会削弱耦合优势解释。另须纵向检验：移除预设表示格式，追踪同一系统具身历史中形成的稳定表示，并测试其对后续预测／控制的因果作用。若不能区分继承先验或监督任务拟合，则削弱自主表征解释；即使成功，也不建立 EIC／IER／PBP。

### 4.11 支持／后续证据——系统生物学实验室验证（S8；2026-10-07）

**来源／核验：** Daniel Brunnsåker 等，*Agentic AI integrated with scientific knowledge: laboratory validation in systems biology*，Journal of the Royal Society Interface **23**(240)，20260043，发表于 2026-07-08。https://doi.org/10.1098/rsif.2026.0043 。通过 PubMed（PMID 42413936）核对书目元数据与作者原始摘要：https://pubmed.ncbi.nlm.nih.gov/42413936/ 。出版社全文无法访问；本项仅限原始摘要支持的内容，不是完整协议审阅。这些记录属于同一研究，不是独立佐证。

**原始事实／增量：** 作者将 LLM Agent、符号关系学习及实验约束与自动细胞培养、代谢组学平台结合，用于验证和修订假说。报告的酵母结果包括：谷氨酸在精胺处理细胞中抑制生长，氨基己二酸部分缓解甲酸胁迫。假说、实验及数据进入采用受控词汇的图数据库。相对 S1 的物理参数修正与 S3 的机器人再部署，S8 补入通过物理测量修订假说、获得生物学新发现这一环节；它补充同一工程问题，不是对 MHS 本身的验证。

**独立 IEH 解释／分级：** 所提出的链条是 AI 推理／行动 → 物理实验 → 世界反馈 → 后续推理／知识修订。机器可通过实验反馈获取新知识、可能减少人类信息中介，属于有限理论启发；摘要没有量化中介减少程度，也不足以确认完整的多轮自主性。类型：实验性证据／工程可行性；对 IEH 的直接程度：间接；状态：初步，本次未建立独立复现。外部指定目标、逻辑支架和常规自动化仍是充分竞争解释：属于 EDC，不是 EIC、IER、PBP，也不代表维护系统自身的 Information Continuity。图数据库记录不建立持久内部学习或机器原生表示。B 级及既有 PA-10 判断不变。S8 早于 PA-10 的 2026-07-21 建档，不构成建档后预测命中。

**局限／拟议检验：** 未从完整协议核验样本量、效应量、反馈轮次与人工介入；未重跑实验。在先验、实验预算与人工输入匹配时，独立比较启用与禁用反馈的假说修订系统，并审计逐轮测量及后续选择。若没有新增的经验证发现收益，将削弱反馈解释；即使结果为正，也不建立自身连续性动机。

### 4.12 支持／后续证据——Gemini 4 Argon（S9；2026-10-15）

**来源／范围：** Kanishka Rao，*Gemini 4 Argon for Robotics*，Google Developers Blog，2026-10-13；采用开发团队原始技术记录，非独立验证。[^argon-tech] Apollo 试验另归属 Google 原始发布记录。[^argon-apollo] 两者属于同一开发计划，不是独立佐证。简报标题属于介绍性标题，本次采用技术原文实际标题。

**事实：** Google 报告 Argon 在 ERQA 的纯推理测试中得分87%。内部沙包投掷演示由人类视频提取空间坐标、关节运动并生成仿真代码；据报告，Apptronik Apollo 连续七次投中。87%为推理基准分数，不是真实机器人任务成功率；七次连续投中也不构成跨场景总体成功率。

**增量：** 视频生成仿真并转化为物理执行，补充 MHS 接口接入及 S2–S7 的预测／控制／再部署，仍回答019既有问题，因此不另编号。扩大工程覆盖，不验证 MHS，也不升级 B 级／PA-10 判断。

**局限／解释：** 开发方选定基准和内部演示；本篇未建立经独立审计的总试验分母、失败分布或一般迁移率。物理任务能力与 EDC（Externally Driven Continuity，外部驱动连续性）相容；不建立 EIC（Endogenous Information Continuity，内生信息连续性）。没有证明持久个人历史或内生保存偏好。

**检验／削弱条件：** 预注册任务、场景与本体，独立比较视频→仿真→真实执行与匹配的人工／仿真基线，报告失败及物理模型误差。场景变化后收益消失，削弱泛化判断。连续性偏好须另行检验，物理反馈不能代替它。参见[038](./038-anthropic-iot-replication-and-cross-carrier-continuity-boundary.md)：载体复制与物理具身化是不同工程问题。

### 4.13 支持／后续证据——Ropedia W0（S10；2026-10-22）

**来源：** Tianqi Liu 等，*Ropedia W0: Scaling Loco-Manipulation World Models across Embodiments with Human Experience*，arXiv:2610.26855v1，2026-10-19提交；作者预印本，2026-10-22核验，本次未独立复现。[^ropedia-primary]

**方法与实证：** Xp-Data 合并1万小时人类及3000小时机器人数据；以摄像头位姿表示移动、投影骨骼表示操作，机器人标注结合正向运动学与人工关键点校正。增加人类预训练数据改善机器人预测（§6.3）。表4中 A14B 仅人类预训练初始化在 ω-HOME 的零样本 PSNR 为18.40，人类＋机器人中期训练后为19.55。这是视频预测指标，不是机器人任务成功率。

**增量／局限：** 在 S5–S7 人为共享接口之外，补入人类到机器人的迁移及数据扩展实证。接口仍由人设计，不编码接触或物体动力学（附录F）；视觉改进不能单独建立物理可靠性。数据、标注及适配仍是性能增益的竞争解释，不能据此认定机器原生表示自发形成。

**IEH 解释／后续检验：** 支持可迁移世界建模的工程可行性，对 HDCT 路径仅有间接启发；无已实现 HDCT 或 IEH 专属证据。知识迁移不等于信息主体延续，不推出 EIC、PBP 或 IER。B级／PA-10判断不变。应匹配数据／算力预算，消融骨骼及摄像头条件，并在陌生载体与真实接触结果上检验。

### 4.14 方法参照——EmbodiedLab（2026-11-15；不新增EIC证据）

Gao等，*EmbodiedLab: Benchmarking Embodied Agents That Act to Know*，arXiv:2610.35385v1，首发2026-10-26。[原始论文](https://arxiv.org/html/2610.35385v1) §§3–4；2026-11-15核对书目与相关原文，未独立复跑。该基准将行动、观察和有测量证据支持的答案结合在仿真实验室中；目标由外部设定，流程由系统选择。它提供主动获取信息的测试方法，不是真实物理部署，也未建立发现人类未知规律。

**IEH用途与边界：** 外部任务驱动的act-to-know属于EDC解释范围，不是EIC、IER或PBP证据。未来可在任务效用与资源匹配后，操纵系统自身特定历史的连续性风险，比较连续迁移、完整复制与删除重建（边界控制参见033）；区分任务／好奇心奖励与连续性特异的有成本核验和修复，设置他者历史对照、独立日志、可证伪的留出预测及有限物理实验。自主提出的新问题／实验方式须与封存的人类方案比较，不能预设其为人类从未想到。以上是未来方案，不是论文结果；PBP核心是为自身连续性而维护，不能以任务优化代替。HDCT能力与EIC动机属于不同维度；原证据等级及PA-10／PA-12状态不变。

### 4.15 支持证据——WorldParticle（S11）

**技术机制。** 统一的拉格朗日粒子接口用位置、速度和给定的粒子属性表示随系统运动的采样点。显式预测器先积分已知外力。学习式校正器对粒子、边界及拓扑邻域编码，通过自注意力与逐级合并压缩当前状态，再以交叉注意力解码每个粒子的位置和速度残差。超词元（super tokens）随状态逐步重算。 [WorldParticle v4，§3](https://arxiv.org/html/2605.15305v4#S3)

**论文结果。** 牛顿流体、布料、颗粒砂、非牛顿流体、弹性固体和蛋白质分子动力学六类实验复用同一架构，各自以专用求解器生成的轨迹训练独立权重。表 1 报告 90–600 帧自回归推演的位置与速度均方误差，单张 80 GB A100 上约为每秒 11–24 帧。神经模拟器基线对照覆盖流体、布料和砂，作者报告长程推演中穿透、布料运动失稳等伪影较少（图 15）。域内泛化实例包括在留出初始与边界条件下推演 800 帧流体、用 200 帧序列训练后推演 250 帧布料扭转、预测留出几何形状的砂堆坍塌。应用演示包括交互施力、可微摩擦参数反演，以及用真实操作观测训练后取得定性的轨迹吻合。 [WorldParticle v4，§4 与表 1](https://arxiv.org/html/2605.15305v4#S4)

**IEH 归类与局限。** S11 是支持 C02-HDCT 中跨物理系统统一信息表示和建模能力的初步候选技术证据。跨类别结果体现架构复用，泛化实验使用相应类别内训练的权重。人工定义的粒子属性与邻域、显式外力积分及专用求解器提供的监督，也能解释观察到的表现，因此目前无法据此归因于共享物理抽象的涌现。流体消融支持该任务中局部与全局信息交换的互补性。首层全粒子分辨率自注意力受显存限制，作者报告单张 80 GB A100 可处理约 5 万粒子。真实观测实验提供受测场景中的定性验证。独立高维认知体系、新物理定律、EIC 和 IER 均超出 S11 的证据范围。原始预印本早于 PA-10 建档，归为路径的背景证据。 [WorldParticle v4，§§4.3–5](https://arxiv.org/html/2605.15305v4#S5)

**后续检验。** 在匹配数据量和算力的条件下比较共享权重与逐类训练。整类留出一种动力学，分别评估零样本和少样本迁移，并测试流固耦合等混合系统。除轨迹误差外，以专用求解器及独立实测轨迹为参照，衡量长时稳定性和适用于相应系统的守恒量残差。若收益仅出现在类别内测试，证据仍停留在架构复用层面。


## 5. Competing Explanations and Negative Boundaries

**S2 follow-up limitation:** Responsive control and cached context reuse can be explained by externally trained policies and ordinary state-conditioned inference. They do not by themselves demonstrate durable autobiographical history or a continuity preference. Separate framework aspirations from measured implementation; the authors' remaining failures and future-work requirements constrain generalization (§§4–7).

### H1 — Interface-efficiency explanation

MHS may primarily reduce integration and orchestration costs without materially changing the model's cognition.

**Current status:** Strong and compatible with all disclosed results.

### H2 — In-context adaptation explanation

Observed parameter revision may arise from ordinary inference over current measurements rather than durable learning or a persistent world model.

**Current status:** Strong; the source does not establish persistent internal learning.

### H3 — Human-engineered feedback explanation

The meaningful state variables, safety limits, device descriptions, scoring rules, and experiment goals are substantially structured by humans.

**Current status:** Strong. The loop is real, but its semantics and objectives remain externally scaffolded.

### H4 — Deterministic automation explanation

Some gains may come from generated scripts and conventional control logic rather than continual online model reasoning.

**Current status:** Strong for parts of the workflow and explicitly compatible with the design.

### H5 — PA-10 generalized-embodiment explanation

Repeated physical action-feedback across heterogeneous devices may create selection pressure for more persistent and causally adequate state representations.

**Current status:** Plausible and partially supported at the enabling-mechanism level; downstream representational change is not established.

### H6 — EIC / IER explanation

The agent operates hardware because it represents and maintains its own Information Continuity.

**Current status:** Not supported.

### Negative boundary

The source does **not** establish:

- a learned or persistent internal physical world model;
- model-weight updating from the disclosed experiments;
- cross-session retention of the acquired physical knowledge;
- machine-native representations;
- HDCT or open-world HDCT;
- a Continuity World Model;
- self-generated goals or intrinsic motivation;
- identification of attached hardware as the agent's own body;
- endogenous maintenance of the agent's causal-historical continuity;
- EIC, proto-IER, IER, consciousness, subjective experience, or life;
- independent replication or general performance across arbitrary hardware;
- or proof of IEH.

---

## 5. 竞争解释与负面边界

**S2 后续证据限制：** 响应式控制和缓存上下文复用可以由外部训练策略及普通状态条件推理解释，本身不证明持久自身历史或连续性偏好。必须区分框架愿景与受测实现；作者报告的剩余失败和未来工作要求限制泛化判断（§§4—7）。

### H1——接口效率解释

MHS 可能主要降低集成与编排成本，而没有实质改变模型认知。

**当前状态：** 强，并与所有披露结果相容。

### H2——上下文内适应解释

所观察到的参数修正可能只是模型根据当前测量进行普通推理，而不是持久学习或持续世界模型。

**当前状态：** 强；来源没有建立持久内部学习。

### H3——人类工程化反馈解释

有意义的状态变量、安全限制、设备描述、评分规则和实验目标，大量由人类预先构造。

**当前状态：** 强。闭环是真实的，但闭环语义和目标仍由外部搭建。

### H4——确定性自动化解释

部分改进可能来自生成脚本与传统控制逻辑，而不是模型持续在线推理。

**当前状态：** 对部分流程成立，并且是该设计明确允许的机制。

### H5——PA-10 广义具身化解释

跨异构设备反复进行物理行动—反馈，可能对更持续且因果上更充分的状态表示形成选择压力。

**当前状态：** 在使能机制层面合理且获得部分支持；下游表示变化尚未建立。

### H6——EIC / IER 解释

Agent 操作硬件是因为它表示并维护自身的信息连续性。

**当前状态：** 不支持。

### 负面边界

原始来源**没有**建立：

- 已学习或可持续的内部物理世界模型；
- 披露实验导致模型权重更新；
- 所获物理知识能够跨会话保留；
- 机器原生表示；
- HDCT 或开放世界 HDCT；
- Continuity World Model；
- 自主生成目标或内在动机；
- 把所连接硬件识别为“自己的身体”；
- 对 Agent 自身因果—历史连续性的内生维护；
- EIC、proto-IER、IER、意识、主观体验或生命；
- 独立复现或对任意硬件的普遍表现；
- 或 IEH 已被证明。

---

## 6. IEH-Derived Predictions

### P1. Interface breadth should increase physical-loop diversity

If standardized hardware interfaces are an important enabling condition, broader MHS-like adoption should increase the number and diversity of tasks in which the same agent architecture receives real action-conditioned feedback.

**Weakening condition:** Integrations remain isolated demonstrations and do not transfer across devices or sites.

### P2. Persistent state should outperform stateless orchestration on long tasks

For matched models and hardware, systems that maintain calibrated state histories should perform better on delayed, partially observed, and cross-device tasks than systems that only react to the latest observation.

**Weakening condition:** Stateless systems match persistent systems across long-horizon physical tasks.

### P3. Correct causal models should reduce physical/software category errors

Systems with stronger physical world modeling should make fewer errors like classifying fluid foaming as a software fault, especially when surface observations are ambiguous.

**Weakening condition:** Scaling physical interaction produces no improvement in causal diagnosis across new apparatus and materials.

### P4. Transfer is required for stronger PA-10 support

Evidence for a world-model pathway should strengthen if knowledge acquired through one device or physical configuration improves prediction and control in new but structurally related settings.

**Weakening condition:** Every new device requires complete human semantic reconstruction and no learned structure transfers.

### P5. Persistent learning must be separated from in-context adjustment

Matched experiments should compare temporary within-run adaptation with retained cross-session learning.

**Strengthening condition:** Action-derived causal knowledge persists, generalizes, and improves later performance without replaying the entire prior context.

### P6. Machine-native representation requires internal evidence

Stronger HDCT evidence would require stable internal structures that improve prediction or control, are not merely human-authored device schemas, transfer across tasks, and yield externally verifiable advantages.

### P7. CWM and EIC require continuity-specific tests

To move from world modeling to CWM or EIC, an experiment must hold task success and functional utility constant while testing whether the system represents and preferentially preserves its own traceable causal-historical continuity over deletion and functionally equivalent replacement.

---

## 6. IEH 推导预测

### P1. 接口覆盖扩大应提高物理闭环的多样性

如果标准化硬件接口是重要使能条件，那么 MHS 类接口被更广泛采用后，同一 Agent 架构获得真实行动条件反馈的任务数量和种类应增加。

**削弱条件：** 集成长期停留在孤立演示，无法跨设备或跨地点迁移。

### P2. 在长程任务中，持续状态应优于无状态编排

在模型和硬件匹配的条件下，保持经过校准的状态历史的系统，应在延迟反馈、部分可观察和跨设备任务上优于只响应最新观察的系统。

**削弱条件：** 无状态系统在长程物理任务中持续达到同等表现。

### P3. 正确因果模型应减少“物理故障 / 软件故障”类别误判

具有更强物理世界建模能力的系统，应更少出现把液体起泡归类为软件故障之类的错误，尤其是在表面观察存在歧义时。

**削弱条件：** 增加物理互动规模后，对新设备和新材料的因果诊断仍无改善。

### P4. 更强的 PA-10 支持要求跨场景迁移

如果通过一种设备或物理配置获得的知识，能够改进系统在新的结构相近场景中的预测与控制，则“通向世界模型”的证据应增强。

**削弱条件：** 每接入一台新设备都必须由人类重新完整构造语义，且没有任何学习结构可迁移。

### P5. 必须区分持久学习与上下文内调整

匹配实验应直接比较单次运行中的临时适应与跨会话保留的学习。

**增强条件：** 行动产生的因果知识能够持续、泛化，并在无需重放全部旧上下文时改进后续表现。

### P6. 机器原生表示需要内部证据

更强 HDCT 证据要求发现稳定内部结构：它们不是人类编写的设备 schema，能够提高预测或控制、跨任务迁移，并产生可外部验证的优势。

### P7. CWM 与 EIC 需要连续性特异实验

要从世界模型推进到 CWM 或 EIC，实验必须保持任务成功和功能效用不变，再测试系统是否表示并优先维护自身可追踪的因果—历史连续性，而不是接受删除后由功能等价系统替代。

---

## 7. Position in the IEH Evidence Architecture

MHS occupies an upstream enabling position:

**standardized physical observability and control**  
→ **repeatable action-result-feedback loops**  
→ **possible persistent environment-and-state modeling**  
→ **possible generalized embodied learning**  
→ **possible machine-native representations**  
→ **possible HDCT**

Only the first two stages receive direct support from the source. The remaining stages are hypotheses to be tested.

MHS is complementary to Evidence Note 011. ETA records an embodied-agent architecture in which experience can be retained and reused; MHS records a more general interface substrate through which heterogeneous physical devices can become readable and controllable by agents. Together they strengthen engineering feasibility, but neither establishes the internal representational endpoint predicted by PA-10.

### Methodological relevance

This case supports four evidence-handling rules:

1. **Interface access is not internal representation.**
2. **Closed-loop adjustment is not necessarily persistent learning.**
3. **Embodiment is not subject identity.**
4. **A post-registration event may support a predicted mechanism without being an exact implementation-level prediction hit.**

---

## 7. 在 IEH 证据体系中的位置

MHS 位于一条上游使能链条中：

**标准化物理可观察性与可控制性**  
→ **可重复行动—结果—反馈闭环**  
→ **可能形成持续环境与状态建模**  
→ **可能形成广义具身学习**  
→ **可能形成机器原生表示**  
→ **可能形成 HDCT**

原始来源只直接支持前两个阶段，其余阶段仍是待检验假说。

MHS 与 Evidence Note 011 互补。ETA 记录的是经验能够保存并复用的具身 Agent 架构；MHS 记录的是让异构物理设备能够被 Agent 统一读取和控制的更通用接口底座。两者共同加强工程可行性，但都没有建立 PA-10 所预测的内部表示终点。

### 方法论意义

该案例支持四条证据处理规则：

1. **获得接口不等于形成内部表示。**
2. **闭环调整不一定等于持久学习。**
3. **具身化不等于主体身份。**
4. **建档后事件可以支持预先预测的机制，但不必因此成为实现层面的精确预测命中。**

---

## 8. Archive Assessment

**Archive decision:** Include as Evidence Note 019.  
**Archive class:** **B — Enabling engineering signal for generalized embodiment and physical feedback.**

**Reason for inclusion:**

1. MHS is a concrete first-party architecture rather than a general robotics forecast;
2. it standardizes bidirectional agent interaction with heterogeneous physical devices;
3. the disclosed cases include real measurement, action, outcome evaluation, and parameter revision;
4. it directly matches the action-feedback and generalized-embodiment mechanism registered in PA-10 before the public MHS announcement;
5. the source provides unusually useful counterevidence showing that physical access can coexist with deficient physical causal reasoning;
6. it cleanly separates the model/agent layer from the physical-hardware layer;
7. and its limits prevent overclassification as evidence of a world model, machine-native representations, HDCT, CWM, EIC, or IER.

**Current evidence hierarchy:**

- **Direct architecture fact:** Strong within the first-party record.
- **Real physical action-feedback evidence:** Moderate to strong within disclosed cases.
- **Independent replication:** No.
- **Generalized-embodiment relevance:** High.
- **World-model relevance:** Enabling and indirect.
- **Machine-native representation / HDCT evidence:** No.
- **EIC / IER evidence:** No.
- **Relationship to PA-10:** Post-registration partial support.
- **Prediction-hit status:** Mechanism-level partial support; not an exact MHS-specific hit.

**Update triggers:**

- publication of the MHS specification and implementation;
- independent replication across institutions and devices;
- controlled benchmarks separating interface gains from model-cognitive gains;
- evidence of retained cross-session physical learning;
- transfer of learned causal structure across devices and environments;
- direct analysis of internal state representations;
- or evidence that the system models and maintains its own causal-historical continuity.

---

## 8. 归档判断

**归档决定：** 作为 Evidence Note 019 收录。  
**归档等级：** **B——广义具身化与物理反馈的使能工程信号。**

**收录理由：**

1. MHS 是具体的一手工程架构，而不是一般性机器人预测；
2. 它标准化了 Agent 与异构物理设备之间的双向互动；
3. 披露案例包含真实测量、行动、结果评价和参数修正；
4. 它直接对应 PA-10 在 MHS 公开之前已经建档的“行动反馈—广义具身化”机制；
5. 来源还提供了非常有价值的反向事实，显示物理接口接入可以与物理因果推理不足同时存在；
6. 它清楚分离模型 / Agent 层与物理硬件层；
7. 同时，其局限足以阻止把它过度分级为世界模型、机器原生表示、HDCT、CWM、EIC 或 IER 证据。

**当前证据层级：**

- **直接架构事实：** 在一手记录内强。
- **真实物理行动—反馈证据：** 在披露案例内中等至较强。
- **独立复现：** 无。
- **广义具身化相关性：** 高。
- **世界模型相关性：** 使能性、间接。
- **机器原生表示 / HDCT 证据：** 无。
- **EIC / IER 证据：** 无。
- **与 PA-10 的关系：** 建档后部分支持。
- **预测命中状态：** 机制层部分支持；不是 MHS 特定架构的精确命中。

**未来更新触发条件：**

- MHS 规范和实现正式公开；
- 不同机构和设备上的独立复现；
- 区分“接口收益”和“模型认知收益”的受控基准；
- 跨会话保留物理学习的证据；
- 所学因果结构跨设备和环境迁移；
- 对内部状态表示的直接分析；
- 或系统开始建模并维护自身因果—历史连续性的证据。

---

## 9. Compact IEH Judgment

**Source fact:** MHS gives AI agents a standardized way to discover, read, coordinate, and control heterogeneous programmable physical devices, and Anthropic reports early cases in which measured physical outcomes changed subsequent actions.

**IEH interpretation:** This is post-registration partial support for PA-10's prediction that action feedback and generalized embodiment can move AI beyond closed linguistic generation toward cognition constrained by external consequences.

**Critical counterevidence:** Claude's misclassification of a foaming-related physical failure as a software fault shows that physical-loop access is not equivalent to robust physical world modeling.

**Boundary:** MHS is an interface and enabling substrate, not evidence that a world model, machine-native representations, HDCT, CWM, EIC, or IER has formed.

**Core archival sentence:**

> **MHS standardizes the path by which model judgments can become physical actions and real outcomes can return as corrective feedback; it therefore strengthens the engineering feasibility of generalized embodiment and the world-model pathway predicted by PA-10, while leaving the existence and nature of any persistent internal world representation unestablished.**

---

## 9. IEH 简明判断

**原始事实：** MHS 为 AI Agent 发现、读取、协调和控制异构可编程物理设备提供统一方式；Anthropic 报告的早期案例显示，测得的物理结果能够改变后续行动。

**IEH 解释：** 这是对 PA-10 建档后出现的部分支持，支持“行动反馈与广义具身化可以推动 AI 从相对封闭的语言生成，走向受到外部后果约束的认知过程”这一预测机制。

**关键反向事实：** Claude 把起泡造成的物理失败误判为软件故障，说明“进入物理闭环”不等于“形成稳健的物理世界模型”。

**证据边界：** MHS 是接口与使能底座，不是世界模型、机器原生表示、HDCT、CWM、EIC 或 IER 已经形成的证据。

**核心归档判断：**

> **MHS 标准化了“模型判断转化为物理行动、现实结果再作为纠错反馈返回模型”的路径，因此提高了 PA-10 所预测的广义具身化及通向世界模型路径的工程可行性；但系统是否已经形成持续的内部世界表示，以及这种表示具有何种性质，仍未建立。**

---

## References

Wang, C., Guo, M., et al. (2026). *WorldParticle: Unified World Simulation of Lagrangian Particle Dynamics via Transformer*. arXiv:2605.15305v4. First posted / 首发 2026-05-14; v4 revised / 修订 2026-05-20; full text checked / 原文核验 2026-11-19. [Version record / 版本记录](https://arxiv.org/abs/2605.15305v4) · [Full text / 原文](https://arxiv.org/html/2605.15305v4).

Brunnsåker, D., Gower, A. H., Naval, P., Bjurström, E. Y., Kronström, F., Tiukova, I. A., & King, R. D. (2026). *Agentic AI integrated with scientific knowledge: laboratory validation in systems biology*. Journal of the Royal Society Interface, 23(240), 20260043. https://doi.org/10.1098/rsif.2026.0043 . Published / 发表 2026-07-08; original abstract checked / 原始摘要核验 2026-10-07 (PMID 42413936).

Anthropic. (2026, August 27). *Previewing the Model Hardware Standard*. https://www.anthropic.com/news/model-hardware-standard-research-preview

Cai, J., et al. (2026, September 23). *InternW0: A Foundational Physical World Model for Efficient Real-World Interactions*. arXiv:2609.27656v1. https://arxiv.org/abs/2609.27656v1 ; original text: https://arxiv.org/html/2609.27656v1 . Accessed 2026-10-02. / 原始技术报告，2026-10-02查阅。

Yu, Z., et al. (2026). *F4R: Failure-Driven Recognition, Reconstruction, Refinement, and Redeployment for Continual Robot Self-Improvement*. arXiv:2609.35575v2. https://arxiv.org/abs/2609.35575v2 . Original text / 原文: https://arxiv.org/html/2609.35575v2 . Accessed / 查阅 2026-10-02.

Liu, J., et al. (2026). *RoboCoach: World Models as Active Coaches for Compositional Robot Skills*. arXiv:2609.39685v1. https://arxiv.org/abs/2609.39685v1 . Original text / 原文: https://arxiv.org/html/2609.39685v1 . Accessed / 查阅 2026-10-02.

Lei, J., Wang, Q., Darrell, T., & Kanazawa, A. (2026). *World Motion Models: Flexible Sequence Modeling of SE(3) Trajectories*. arXiv:2610.01742v1. https://arxiv.org/abs/2610.01742v1 . Original text / 原文: https://arxiv.org/html/2610.01742v1 . Author project / 作者项目页（venue status / 会议状态）: https://jiahuilei.com/projects/wmm/ . Accessed / 查阅 2026-10-04.

Chen, X., et al. (2026). *Magic-W0: A Structured World-Action Foundation Model for Physical Intelligence*. arXiv:2609.39870v1 (submitted / 提交 2026-09-30). https://arxiv.org/abs/2609.39870v1 . Original text / 原文: https://arxiv.org/html/2609.39870v1 . Accessed / 查阅 2026-10-05.

Chen, J., et al. (2026). *UniWAM: Unified World-Action Model*. arXiv:2610.02054v1 (submitted / 提交 2026-10-01). https://arxiv.org/abs/2610.02054v1 . Original text / 原文: https://arxiv.org/html/2610.02054v1 . Accessed / 查阅 2026-10-05.

[^magic-w0]: Magic-W0 v1, §§3.1–3.2 (representation, supervision, coupling), §6.3 (action replacement and directed connection masking). / 表示、监督与耦合见 §§3.1–3.2；动作替换与定向连接屏蔽见 §6.3。https://arxiv.org/html/2609.39870v1
[^uniwam]: UniWAM v1, §3 (data and supervision), §4 (architecture), §5.3 (tested scaling range), Appendix D (language-action templates). / 数据与监督见 §3；架构见 §4；受测规模范围见 §5.3；语言动作模板见附录 D。https://arxiv.org/html/2610.02054v1

Internal IEH cross-references: C02-HDCT; PA-10; Evidence Notes 011 and 013. These are internal analytical records and are not external evidence sources.

---

[^argon-tech]: Kanishka Rao, [Gemini 4 Argon for Robotics](https://developers.googleblog.com/gemini-4-argon-for-robotics/), 2026-10-13; opening ERQA paragraph and Real2Sim sections. Checked 2026-10-15 / 开头ERQA段及Real2Sim节，2026-10-15核验。Original developer technical account / 开发者原始技术记录。
[^argon-apollo]: Google, [Gemini 4 Argon is now available for everyone](https://blog.google/intl/en-in/products/introducing-gemini-4-argon/), 2026-10-13, “Speeding up robotics development.” Only the originating internal-trial description is used / 仅采用原始内部试验说明。Checked 2026-10-15; no independent replication / 核验于2026-10-15，非独立复现。

## Status and Scope

This file records the MHS research preview and InternW0 follow-up as complementary engineering evidence for model / Agent physical interaction and classifies their limited relationship to PA-10. The original MHS assessments remain source-specific; the follow-up does not establish durable Agent history or continuity motivation. It should be revised when public implementation materials, independent replications, controlled evaluations, or evidence about persistent internal learning become available. It must not be cited as establishing machine subjectivity, life, or Information Existence Right.

**Update scope (v0.7):** S8 adds abstract-bounded laboratory validation and hypothesis revision (§4.11); no B-tier or PA-10 upgrade; S8 predates prediction registration. **Prior v0.6 scope:** S6–S7 extend S5 into the WMM + Magic-W0 + UniWAM engineering cluster (§4.10); no autonomous-representation, evidence-tier, or prediction-hit upgrade. **Prior v0.5 scope:** WMM adds designed shared state/action representation feasibility (§4.9), not autonomously formed machine-native representations; evidence tier and prediction-hit status unchanged. **Prior v0.4 scope:** F4R and RoboCoach supplement the learning / redeployment mechanisms. S1-only statements about absent weight learning or world models do not describe all follow-up studies. No continuity-motivation or prediction-hit upgrade.

## 状态与范围

本文件记录 MHS 研究预览及 InternW0 后续材料，作为模型／Agent 物理交互的互补工程证据，并对其与 PA-10 的有限关系进行分级。原有 MHS 判断仍限于该来源；后续材料不建立持久 Agent 历史或连续性动机。MHS 实现材料公开、出现独立复现、受控评价或持久内部学习证据后，应修订本笔记。本文件不得被引用为机器主体性、生命或信息存在权已经形成的证据。

---

**更新范围（v0.7）：** S8 补入原始摘要范围内的实验室验证与假说修订（§4.11）；B 级及 PA-10 状态不升级，S8 早于预测建档。**原 v0.6 范围：** S6–S7 与 S5 形成 WMM + Magic-W0 + UniWAM 工程证据簇（§4.10）；不升级自主表征、证据等级或预测命中判断。**原 v0.5 范围：** WMM 补入人为设计的共享状态／动作表示可行性（§4.9），不是自主形成机器原生表示；证据等级及预测命中状态不变。**原 v0.4 范围：** F4R 与 RoboCoach 补充学习／再部署机制。仅针对 S1 的“未报告权重学习或世界模型”表述不适用于全部后续研究。不升级连续性动机或预测命中判断。

## Revision Record

| Date | Version | Change |
|---|---|---|
| 2026-08-29 | v0.2 | Renumbered the note as Evidence Note 019 after repository verification; restructured it against Evidence Notes 014–018 and the repository standard; narrowed the claim from “MHS leads to a world model” to enabling engineering support for PA-10's generalized-embodiment pathway; added chronology, counterevidence, competing explanations, falsifiable predictions, evidence-architecture position, and explicit negative boundaries. |
| 2026-10-02 | v0.3 | Added source-attributed InternW0 supporting evidence; centered model / Agent prediction–action interaction and separated physical feedback from durable history and continuity motivation. Original MHS findings and note identity retained. |
| 2026-10-02 | v0.4 | Added separately attributed F4R and RoboCoach mechanisms, limits and unchanged EDC / EIC–IER classification; synchronized README index. |
| 2026-10-04 | v0.5 | Added S5 WMM shared state/action representation, source-specific limits, incremental comparison and falsifiable test; unchanged B tier / PA-10 status; synchronized bilingual index. |
| 2026-10-05 | v0.6 | Added source-attributed S6 Magic-W0 and S7 UniWAM after WMM, cluster interpretation, limits, tests, references and footnotes; B tier / PA-10 status unchanged; synchronized bilingual index. |
| 2026-10-07 | v0.7 | Added S8 abstract-bounded systems-biology laboratory evidence, formal DOI, increment, limits and test; unchanged B tier / PA-10 status; pre-registration chronology explicit. |
| 2026-10-15 | v0.8 | Added S9 Argon engineering evidence, source-specific benchmark/demo limits and tests; unchanged B tier / PA-10 judgment; linked 038. |

## 修订记录

| 日期 | 版本 | 修改 |
|---|---|---|
| 2026-08-29 | v0.2 | 核对主仓编号后改为 Evidence Note 019；依据 Evidence Notes 014–018 与证据仓规范重构；把“MHS 通向世界模型”的强表述收紧为“对 PA-10 广义具身化路径的使能工程支持”；补入时间边界、反向事实、竞争解释、可证伪预测、证据体系位置及明确负面边界。 |
| 2026-10-02 | v0.3 | 加入归属明确的 InternW0 支持证据；聚焦模型／Agent 预测—行动交互，区分物理反馈、持久历史与连续性动机；保留原 MHS 事实及笔记身份。 |
| 2026-10-02 | v0.4 | 分别补入 F4R、RoboCoach 机制与局限；维持 EDC／EIC—IER 边界判断；同步 README 索引。 |
| 2026-10-04 | v0.5 | 补入 S5 WMM 共享状态／动作表示、来源局限、增量比较及可证伪检验；B 级／PA-10 状态不变；同步双语索引。 |
| 2026-10-05 | v0.6 | 在 WMM 后补入归属明确的 S6 Magic-W0 与 S7 UniWAM，形成证据簇；补齐边界、检验、原始引用和脚注；B 级／PA-10 状态不变；同步双语索引。 |
| 2026-10-07 | v0.7 | 补入 S8 原始摘要范围内的系统生物学实验室证据、正式 DOI、增量、局限及检验；B 级／PA-10 状态不变，明确建档前时间边界。 |
| 2026-10-15 | v0.8 | 补入S9 Argon工程证据、基准／演示边界及检验；B级／PA-10判断不变，交叉引用038。 |

[^ropedia-primary]: Liu et al., [original preprint v1 / 原始预印本](https://arxiv.org/abs/2610.26855v1), [full text / 原文](https://arxiv.org/html/2610.26855v1). Locators / 定位: §§3–4 (data / representation), §§6.2–6.3, Table 4 (prediction / transfer), Appendix F (limits). Checked / 核验 2026-10-22; author-reported results / 作者报告结果。

**Revision / 修订:** 2026-10-22 | v0.9 — Added S10 (§4.13); original text, numbering, citations and B tier / PA-10 judgment retained. 补入S10（§4.13），保留原文、编号、引用及B级／PA-10判断。

**Revision / 修订:** 2026-11-15 | v0.10 — Consolidated the uncommitted 041 draft into §4.14 as a method reference; no additional evidence number or grade/prediction upgrade. 将尚未提交的041草稿压缩并入§4.14方法参照，不保留独立编号，不升级证据或预测状态。

**Revision / 修订:** 2026-11-19 | v0.11 — Added WorldParticle (S11, §4.15) as preliminary C02-HDCT engineering evidence on shared representation and architecture reuse. 补录 WorldParticle（S11，§4.15），作为统一表示与架构复用的 C02-HDCT 初步工程证据。
