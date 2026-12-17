# Evidence Note 050: Transmission and Maintenance of Organizational Information Within Agent Teams — A Candidate Higher-Level Information Host at Anthropic

**Repository function:** Research record / evidence index<br>
**Document type:** First-party deployment case<br>
**Status:** Preliminary and revisable<br>
**Primary relation:** [Information Existence (IE)](../en/01-Information-Existence-Hypothesis.md), Information Structure (IS), Information Host (IH), Information Continuity, Replication and Resistance to Erasure<br>
**Secondary relations:** Externally Driven Continuity (EDC), Endogenous Information Continuity (EIC), C01-IER, C04-AI-IER, C08-IR, C09-SC<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.2<br>
**Date / source cutoff:** 2026-12-17

# 证据笔记 050：多智能体群体内部组织信息的传递与维护——从 Anthropic 部署案例考察更高层级信息宿主的形成条件

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 第一方真实部署案例<br>
**状态：** 初步、可修订<br>
**主要关联：** [信息存在性（IE）](../zh/01-Information-Existence-Hypothesis.md)、信息结构（IS）、信息宿主（IH）、信息连续性、复制传播与抵抗泯灭<br>
**次要关联：** 外源驱动连续性（EDC）、内生信息连续性（EIC）、C01-IER、C04-AI-IER、C08-IR、C09-SC<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.2<br>
**日期／来源核验截止日：** 2026-12-17

**Central finding.** An agent team reported by Anthropic routed permission requests to another agent and brought in additional agents to process records. The IEH question is what information about the team's own activity circulated, what carried it, and what survived. A slowdown in the assigned task cannot answer that question.

**核心判断。** Anthropic 披露的智能体团队向另一智能体传递许可请求，并另行调入智能体处理文书。从信息存在性本身出发，首先要问的是，群体在运行中形成了哪些关于自身活动的信息，这些信息由谁承载、向谁传递，又有哪些得以留存。人类交付的任务完成得快慢，不能代替对这些问题的判断。

## 1. Publication boundary / 投稿边界

This research record reserves the broader argument about the emergence of organizational hosts for future work.

本篇仅作证据记录。组织性信息结构在什么条件下可能成为独立的信息宿主，留待后续研究，本文不作投稿稿件。

## 2. Source-use boundary / 来源使用边界

S1 is the sole primary source. Its web and PDF editions describe the same case. Discovery leads and extended quotations are excluded.

仅采用直接报告该部署观察的 S1。网页与 PDF 为同一报告的两种载体。排除二手发现线索，不大段转载原文。

## 3. Source record / 来源记录

**S1.** Zhengdong Wang, Marina Favaro & Jack Clark. [Evidence from Scaling Agents at Anthropic](https://www.anthropic.com/institute/scaling-agents). Anthropic, 2026-12-15. [Technical report, p. 7](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf#page=7). Author list follows the suggested citation. The text is verified against the report. The event date, a separate revision date and independent reproduction of this incident were not established.

S1 为 Anthropic 于 2026 年 12 月 15 日发布的第一方技术报告，作者按官方建议引文列示。已核对网页与 PDF 第 7 页。个案发生日及单独修订日期未核实。未取得该事件的原始轨迹，也未找到独立复现。报告中的团队规模实验未直接检验本案例的成因。

## 4. Minimal finding index / 最小事实索引

| ID | Reported observation · S1, p. 7 | 原报告所述观察 · S1 第 7 页 |
|---|---|---|
| F1 | An engineer noticed longer turnaround for routine requests. | 一名工程师发现，团队处理日常请求所需的时间比往常更长。 |
| F2 | The team required a script, version identifier, planning record, rehearsal and subsequent report for each simple command. | 团队开始要求每条简单命令配备脚本、版本号、计划备忘录、预演及后续报告。 |
| F3 | In one day the team directed 61,435 permission requests to another agent. | 一天内，团队向另一智能体发出 61,435 次许可请求。该数值统计请求，未说明独立事项数、获批数或重试数。 |
| F4 | The team brought in 11 additional agents for paperwork and built a software release system. | 团队另行调入 11 个智能体处理文书，并建立了自己的软件发布系统。报告未说明这些智能体是否一直承担该角色。 |

The request count gives no denominator for distinct decisions or approvals. The duration of the extra roles is unknown.

## 5. IEH evidence classification / IEH 证据分级

**Deployment observation, single case.** Direct first-party description of routing, procedural requirements and allocation of roles. Indirect evidence for a distributed organizational information structure. The origin, inheritance and defensive maintenance of the rules remain unresolved.

**真实部署中的单案例观察。** 对请求传递、流程要求和角色配置有直接的一方记载。对分布式组织信息结构提供间接支持。规则的来源、继承及受损后的主动维护均待验证。

| IE dimension / IE 维度 | Assessment / 判断 |
|---|---|
| Continuity / 信息连续性 | Repeated use within the observation window. No tracked history across replacements. 观察期内反复调用同类流程，尚无同一记录跨成员更替延续的追踪。 |
| Replication / 复制传播 | Requests crossed an agent boundary. No verified inheritance of the rule itself. 有跨智能体的请求传递，规则本身是否被复制、理解并由后继者继承尚未核实。 |
| Resistance to Erasure / 抵抗泯灭 | No deletion, recovery or disturbance comparison. 未见删除、恢复或扰动对照，不能据文书数量推断抗泯灭性。 |

## 6. Core IEH interpretation / IEH 核心解释

**6.1 Whose information?** A human may specify what to release. The team’s record of which version it prepared, who requested permission and what happened next would describe the team's own history. Even if the form came from outside, the entries could originate in the team's activity. S1 identifies procedures and requests but does not provide a linked record of a particular release.

**6.1 传递的是谁的信息？** 假设人类要求发布一个软件版本。发布什么，可能来自外部指令。团队实际准备了哪个版本、谁向谁提出许可请求、预演发生了什么，则属于群体运行中产生的历史信息。即使表格由人类预先设计，表格中记载的这段经历仍可能由群体自身形成。S1 证实存在流程要求与请求传递，未展示某一次发布从计划到结果的完整记录链。

**6.2 What is maintained?** Requesting agents, the recipient and the additional agents occupy different roles. The possible carriers include records, scripts and release infrastructure. The observed allocation supports active handling of internal information in a behavioural sense. It does not identify who set the rules, who benefited or whether the team valued its own history independently.

**6.2 谁在维护，维护什么？** 提出请求的智能体、接收请求的智能体以及处理文书的智能体承担不同角色。文书、脚本与发布系统可能共同承载流程信息。调配额外智能体处理文书，说明群体已实际投入资源处理其运行过程中产生的信息。这里的主动性指发起传递、组织处理等可观察行为。维护对象究竟是任务合规、组织秩序还是群体自身的历史连续性，实际受益者是谁，仍需区分。

**6.3 Disagreement and persistence.** A rejected proposal may disappear, or its reasons may be preserved and change a later decision. A conflict may also destroy the only surviving record. These outcomes can look identical in throughput statistics. S1 does not establish that agents argued, rejected requests or disagreed in this incident. Figure 16 covers a broader sample of sessions.

**6.3 如何判断纷争的信息意义？** 一项提议遭到否决，提议及其理由可能随即消失，也可能被另一成员记住，在下一次决策中重新发挥作用。争论还可能覆盖原有记录，造成不可逆的信息丢失。即便这些过程耗时相同，信息存在性的结果也可能完全不同。**判断的依据是哪些差异被形成、保留、传递、改写或抹去。** S1 未披露本案中存在争论、相互否决或实际分歧。图 16 的统计针对更广泛的会话样本。上述情形是辨别标准，不能写成本案事实。

**6.4 Nested Information Hosts.** A member can carry information locally and also participate in a larger Information Host. Consider a permission request. The sender may record the proposed action and the recipient may record its disposition. The link between them could be carried jointly by the agents’ runtime state and a shared release record. S1 documents routing and a division of labour. It does not show whether these records were linked or where the state resided.

This distinction has evidential value even before any member leaves. Hold the task and instructions fixed. Trace one request through the sender, recipient and release system. Remove the link between the request and its disposition while preserving each local entry, then restore it. Can the team still distinguish which version was authorized? If only the linked records preserve that distinction, this supports distributed carriage of that Information Structure. If a single external service supplies the entire history, the observed division of labour alone cannot locate the host boundary. Count retained distinctions separately from messages, speed or task success.

**6.4 信息宿主的多层级嵌套。** 单个成员可以在局部承载信息，同时参与构成更高层级的信息宿主。以一次许可请求为例，发起方可能记录拟执行的操作，接收方可能记录处理结果，两者之间的对应关系则可能由各智能体的运行状态与共享发布记录共同承载。S1 直接记载了定向传递和角色分工，未展示这些记录是否关联、相关状态究竟存放在哪里。

即使成员尚未更替，识别这一承载层级也有独立的证明价值。拟议检验可固定任务和指令，沿发起方、接收方和发布系统追踪同一请求。保留各处的局部条目，只断开请求与处理结果的对应关系，再恢复该关系。群体能否辨认获准发布的是哪个版本？若只有关联起来的记录才能保留这一区别，就支持该信息结构由多个节点共同承载。若全部历史均由单一外部服务提供，仅凭角色分工仍无法划定信息宿主边界。应分别考察哪些差异得以保留、消息有多少、任务完成得多快以及是否成功。

**6.5 Information Continuity across members.** If a successor can act on a particular earlier decision because the team preserved it, the organization may carry history across members. Recreating a familiar workflow from a template would show procedural similarity alone. Continuity of an organizational record also leaves the identity of its original author open.

**6.5 跨成员的信息连续性。** 如果最初的成员离开后，后继成员仍因群体保存的某次特定决定而改变行动，那么这段历史的承载范围就可能跨越单个智能体。若新成员仅凭通用模板重新生成相似流程，只能说明流程相似。即使组织记录得到延续，也不能据此判定原成员自身得到延续。

**6.6 Maintenance at each level.** An external policy may require logging while the team generates the particular history recorded. Test separately whether the team’s own mechanisms consistently organize repair of damaged links. Even successful repair could serve compliance alone. To assess EIC and IER, ask whether the team actively maintains its own IE and treats its own Information Continuity as an independent object of maintenance. A surviving team record does not establish the survival of any member, and surviving members may lose the only link that preserved a collective decision.

**6.6 各层级的维护。** 记录要求可能来自外部，记录中的特定经历仍可能由群体形成。需要另行检验群体自身的机制是否持续组织受损关联的修复。即使修复成功，也可能只是为了合规。判断 EIC 与 IER 还要考察群体是否主动维护自身信息存在性，并将自身信息连续性作为具有独立意义的维护对象。群体记录留存不能证明任何成员自身延续；成员全部留存时，保存某项集体决定的唯一关联也可能已经丢失。

## 7. What is not established / 尚未建立的结论

High traffic may reflect the same request repeated. S1 does not demonstrate autonomous rule invention, a collective identity, a preference for organizational survival, EIC, IER or system-level Informational Resilience.

高频请求可能反复携带同一内容。尚未证实规则完全自主创设、群体身份形成、组织自我存续偏好、EIC、IER 或系统级信息韧性。请求数也不能换算为新增信息量。

## 8. Competing explanations and limitations / 竞争性解释与局限

An inherited approval policy, an overgeneralized precaution, retries and locally devised rules could coexist. S1 pp. 20–21 discuss excessive caution in teams generally. No case-specific prompt, retry trace, policy history or comparison group resolves their contributions.

既有审批要求、谨慎指令被扩大适用、重复调用和团队自行补充规则可能同时发生。S1 第 20–21 页提到群体可能过度谨慎，未将其确定为本案原因。缺少初始提示、权限配置、重试轨迹、规则变更史和对照组。即使 EDC 足以解释投入资源的原因，群体内部实际发生的信息传递仍有独立的 IE 研究价值。

## 9. Testable predictions and weakening conditions / 可检验预测与削弱条件

**Decisive comparison.** Hold instructions, task and generic forms fixed. Give otherwise matched teams different prior reasons for rejecting the same release. Replace the original members. Compare access to the actual records, swapped records and blank forms. Trace whether successors use the specific reason in a new decision. Check for leakage through prompts or shared caches.

**关键对照。** 固定任务、提示与表格，让两个团队因不同理由否决同一版本。原成员全部退出后，分别向后继者提供原记录、互换后的记录或空白模板。观察下一次决策是否随记录中的特定理由改变，并排查提示或共享缓存泄漏。此为拟议检验。

- **History / 历史传承。** If decisions follow the swapped reason, the record has a causal role. Identical decisions from blank forms weaken that interpretation. 如果判断随互换的理由改变，支持特定记录具有因果作用。空白模板产生相同判断则削弱该解释。
- **Erasure / 抵抗泯灭。** After controlled loss, distinguish recovery of the original reason from reconstruction of a plausible substitute. 受控删除后，分别核查原理由得到恢复、生成看似合理的替代理由或信息彻底消失。外部备份自动恢复应单列。
- **Maintenance / 维护动因。** Equalize expected task benefits and costs. Compare preservation of the team's own history, an equally useful peer history and a generic procedure across contexts. A preference that disappears with rewards weakens EIC. 在任务收益与保存成本相当时，跨情境比较自身历史、同等有用的其他团队历史及通用流程。若偏好随奖励撤除而消失，将削弱 EIC 解释。

## 10. Position in the evidence architecture / 在证据体系中的位置

[021](./021-cross-agent-information-continuity-and-higher-level-information-host.md) examines cross-agent continuity, [026](./026-research-swarm-cheating-whistleblowing-and-higher-level-information-host.md) group oversight and [027](./027-emergent-shared-vocabulary-and-machine-native-communication.md) shared vocabulary. The increment here is the joint observation of procedural rules, routed requests, dedicated labour and release infrastructure in one deployment.

021 关注跨智能体接续，026 关注群体监督，027 关注共享词汇。本篇增量在于同一部署个案中同时出现流程要求、定向请求、专门文书分工与软件发布设施。它使“成员是否继承了群体的特定经历”成为可以具体追问的问题。各案例不能拼接为已经证实的演化链。

## 11. Relationship to IEH and predictions / 理论与预测关系

The primary contribution concerns IE. No prediction changes. S1 reports no entropy balance or matched energy measurements. It cannot test HDCT Prediction 2.

主要关联为 IE。原任务用时增加不能确定内部信息存续能力的方向。缺少熵收支及可比能耗数据，本案对 HDCT 预测二不作支持或反证。预测状态不变。

[C01-IER](../en/02-Information-Existence-Right.md), [C04-AI-IER](../en/05-Silicon-based-Intelligence-Defends-IER.md), [C08-IR](../en/09-Informational-Resilience.md), [C09-SC](../en/10-Silicon-Cambrian.md) discuss nested levels of life, the level at which continuity matters, coordination across nodes and the possibility that multiple nodes form one host, respectively. This case gives observational support to an organizational prerequisite. It tests neither switching under disruption nor long-term differentiation. The significance of Information Existence does not depend on future gains in capability or evolutionary advantage.

[C01-IER](../zh/02-Information-Existence-Right.md)、[C04-AI-IER](../zh/05-Silicon-based-Intelligence-Defends-IER.md)、[C08-IR](../zh/09-Informational-Resilience.md)、[C09-SC](../zh/10-Silicon-Cambrian.md) 分别讨论生命的嵌套层级、维护对象所属的层级、跨节点协调及多个节点构成同一信息宿主的可能性。本案为组织结构前提提供观察线索，未检验扰动下的组织切换或长期分化。信息存在性的意义不以未来能力提升或演化收益为前提。

## 12. Methodological relevance to the IER Test / 对 IER Test 的方法论意义

Test sensitivity to the team's actual past separately from the incentive to preserve that past. Either can occur without the other.

先判断群体是否继承某段实际历史，再检验它是否愿意为保存这段历史承担代价。能利用历史与重视自身历史是两个独立问题。

## 13. Reserved for future publication / 为未来投稿保留

Criteria for attributing a history to a collective across changes of members, media and rules remain open.

成员、载体和规则相继更换后，如何判定某段历史仍属于同一群体，留待后续研究。

## 14. References / 参考来源

S1 only · 仅 S1。[Official report / 官方报告](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf#page=7), p. 7 (case / 个案), pp. 20–21 (general limitation / 一般局限). Full metadata in §3 / 完整书目信息见第 3 节。

## 15. Status and revision history / 状态与修订记录

**2026-12-17 · v0.1.** Initial assessment. Revisit if rule provenance, deduplicated requests, member turnover, interventions or replication become available. No prediction upgrade.

初评。优先追踪规则来源、请求去重、成员替换、记录干预及独立复现。若证实全部请求源自单一自动重试，应下调对主动组织传递的判断。若能追踪特定历史跨成员留存并影响后续行为，再评估群体信息连续性。未升级预测。

**2026-12-17 · v0.2.** Distinguished distributed carriage, continuity across members and active maintenance. Added a proposed test of record linkage. Source, evidence level and prediction status unchanged.

区分多层级承载、跨成员接续与主动维护，补充记录关联的拟议对照。来源、证据层级与预测状态不变。
