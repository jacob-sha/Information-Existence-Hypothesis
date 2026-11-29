# Evidence Note 042: Alpöge–Claude RH and Dirichlet GRH, Formal Verification, and HDCT

**Repository function:** Research record / evidence index<br>
**Document type:** Non-narrative external evidence note<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Candidate HDCT functional evidence<br>
**Primary IEH corollary:** C02-HDCT<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.1<br>
**Date:** 2026-11-29

# 证据笔记 042：Alpöge 与 Claude 的黎曼猜想及 Dirichlet 版广义黎曼猜想、形式化验证与 HDCT

**仓库功能：** 研究记录 / 证据索引<br>
**文档类型：** 非叙事性外部证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** HDCT 功能性候选证据<br>
**主要 IEH 推论：** C02-HDCT<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.1<br>
**日期：** 2026-11-29

## 1. Source Record / 来源记录

- **S1.** Levent Alpöge, original announcement and Lean archive links / 作者原始声明及 Lean 归档入口，2026-11-20. [Author statement / 作者声明](https://alpo.ge/remark.pdf)
- **S2.** Luke Sernau, Anthropic colleagues and Claude, shorter Lean development, commit `72fead10` / 精简 Lean 项目，2026-11-25. [Source / 源码](https://github.com/lsernau/grh-lean)
- **S3.** Michael Rubinstein, exposition drafts and independent checks / 讲解草稿和独立检查. [Waterloo project page / 项目页](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) · [Original logs / 原版日志](https://mrubinst.github.io/grh-lean-verification/) · [Compact logs / 精简版日志](https://mrubinst.github.io/grh-lean-compact-check/)
- **S4.** Andrew Sutherland, independent build and checking records / 独立构建与检查记录. [Original / 原版](https://math.mit.edu/~drew/grh/) · [Shorter editions / 两个精简版本](https://math.mit.edu/~drew/shortgrh/)
- **S5.** Lean FRO and Mathlib Initiative, joint certification of classical RH / 关于经典 RH 的联合认证，2026-11-21. [Joint statement / 联合声明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- **S6.** GRH Polymath organizers and Clay Mathematics Institute, review activity and institutional status / 公开研读与机构状态. [Project announcement / 项目公告](https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/) · [Clay problem record / 问题页](https://www.claymath.org/millennium/riemann-hypothesis/)
- **S7.** Anthropic research team's first-party technical account of the August experiment, and the released proof manuscript / 八月实验的一手技术记录及相关证明的作者手稿. [Research account / 研究记录](https://www.anthropic.com/research/riemann-zeta) · [Manuscript / 手稿](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)

## 2. Minimal Finding Index / 最小事实索引

| ID | Finding | 事实 |
|---|---|---|
| F1 | On November 20 Alpöge announced a joint result with Claude and released the Lean source. Classical RH puts all nontrivial zeta zeros on Re s = 1/2. The GRH target here quantifies over complex Dirichlet characters and zeros in 0 < Re s < 1, including imprimitive characters. The five checked statements comprise Mathlib's RH, an explicit zeta formulation, Dirichlet nonvanishing to the right of 1/2, and critical-strip zero statements for all and for primitive characters. Broader extensions remain outside these targets. (S1, S3–S4) | 11 月 20 日，Alpöge 公布与 Claude 的合作成果及 Lean 源码。经典 RH 断言 ζ 函数的非平凡零点均满足 Re s = 1/2。这里的 GRH 量化复 Dirichlet 特征及 0 < Re s < 1 内的零点，涵盖非本原特征。五个核验目标分别为 Mathlib 的 RH、ζ 函数的显式版本、1/2 右侧的 Dirichlet 非零性、适用于所有特征和本原特征的两个临界带零点命题。更广的推广超出这些目标。 |
| F2 | Rubinstein reports source hash checks, compilation of all 175,187 modules, axiom checks, Lean replay and nanoda acceptance of the dependency closure of the five theorems. Sutherland reports independent sandboxed rebuilding with a byte-identical proof export, checks on the full export and matching of all five targets against the challenge. S5 specifically certifies the statement and the proof of classical RH. (S3–S5) | Rubinstein 报告了源文件哈希核对、全部 175,187 个模块的构建、公理审计、Lean 内核重检及 nanoda 对五个定理依赖闭包的检查。Sutherland 报告了独立隔离构建、字节一致的证明导出、完整导出重检及五个目标与挑战文件的对照。S5 联合认证明确覆盖经典 RH 的命题和证明。 |
| F3 | The November 25 rewrite retains all five statements. Sutherland counts 17,374,215 total source lines in the original, including 15,531,759 code lines. The compact edition has 76,149 nonblank, noncomment code lines and 112,827 total lines. On November 26 UTC the compact edition passed six checker configurations: default and paranoid Lean, nanoda, lean4lean, con-leche and con-ron. Rubinstein's Comparator run lacked its usual sandbox. Sutherland's sandboxed compact runs on two machines also passed. His readable-edition run passed on the larger machine, while the second run stopped for memory. (S2–S4) | 11 月 25 日发布的重写版保留五个命题。Sutherland 统计原版源码共 17,374,215 行，其中 15,531,759 行为代码；紧凑版共 112,827 行，其中 76,149 行为非空且非注释的代码。按 UTC，11 月 26 日紧凑版通过六种检查器配置：Lean 默认及 paranoid 配置、nanoda、lean4lean、con-leche、con-ron。Rubinstein 的 Comparator 运行未使用其通常的隔离环境。Sutherland 在两台机器上的隔离验证均通过。可读版在较大机器上通过，另一次因内存不足中止。 |
| F4 | The five theorems depend on `propext`, `Classical.choice` and `Quot.sound` only. Statement comparison checks the formal target, while expert inspection connects its definitions to the standard mathematics. Replay on an inert export reduces dependence on executable source and multiple implementations reduce reliance on a single checker. The result still relies on the logic and axioms, faithful definitions, and the integrity of the export and checking environment. S5 describes soundness of con-leche and con-ron relative to set theory. This note checks public records and does not report a local Lean rerun. (S3–S5) | 五个定理仅依赖 `propext`、`Classical.choice` 和 `Quot.sound`。命题对照核对形式化目标，专家审阅负责把形式定义与标准数学命题对应起来。对惰性导出进行重检可降低对可执行源码的依赖，多套实现降低对单一检查器的依赖。结论仍依赖逻辑与公理、定义的忠实性、导出及检查环境的完整性。S5 说明 con-leche 与 con-ron 的可靠性证明相对于集合论。本笔记核对公开记录，未本机复跑 Lean。 |
| F5 | Alpöge says he selected the setting and guided the combination of two ideas from a toy case. He credits Claude with suggesting a theta-lift chain of length √X for the von Mangoldt sum of length X. Sernau attributes the rewrite to collaboration with Anthropic colleagues and Claude. The verification teams document external runs, both with Claude Code assistance. The public records reviewed here establish these attributions and procedures but leave the complete division of discovery, implementation and revision unresolved. (S1–S4) | 据 Alpöge 自述，他引导研究进入合适的情形，并尝试把简化情形中的两种思路结合起来。他将对长度为 X 的 von Mangoldt 和使用长度 √X 的 theta 提升链这一建议归功于 Claude。Sernau 将重写归于他与 Anthropic 同事及 Claude 的合作。两组外部核验者均公开了借助 Claude Code 的检查过程。公开资料可核对这些署名归因和检查步骤，尚无法还原发现、实现和改写的完整分工。 |
| F6 | Rubinstein's November 27 study guide still takes three key results from the formal development, outlining rather than supplying their proofs. GRH Polymath organized collective reconstruction and simplification. At the cutoff Clay lists RH as Active, and the reviewed sources do not establish completed peer review or a Clay decision recognizing a solution. (S3, S6) | Rubinstein 的 11 月 27 日研究指南仍从形式化项目借用三个关键结果，只给出证明提纲。GRH Polymath 已组织集体重建和简化。截至核验日，Clay 将 RH 标记为 Active；已查原始出处未显示同行评议已经完成，也未显示 Clay 已正式认定解答。 |
| F7 | The August 10 Anthropic account reports a rise from 41.6% to 67.2% for the asymptotic lower bound on the proportion of simple zeta zeros on the critical line, counted against all nontrivial zeros with multiplicity. It describes Claude's search and human validation by Alpöge and Ralph Furman. This establishes a related earlier research episode. The source record does not establish a technical dependency from that proof to the November result. (S7) | Anthropic 的 8 月 10 日技术记录报告：临界线上单重 ζ 零点占全部非平凡零点的渐近比例下界由 41.6% 提高到 67.2%，分母按重数计。记录说明了 Claude 的搜索及 Alpöge、Ralph Furman 的人工核验。这是较早的相关研究事件。现有来源未建立八月证明到十一月证明的技术依赖。 |

## 3. IEH Evidence Classification / IEH 证据分级

Externally reproduced formal evidence for the five mathematical targets. For IEH, indirect and preliminary functional evidence relevant to High-dimensional Cognitive Tools (HDCT). Discovery provenance remains partial, and explanatory understanding is at a different stage from proof checking.

对五个数学目标，有外部可复核的形式证据。对 IEH，归为与高维认知工具（HDCT）有关的间接、初步功能性候选证据。发现过程的归因仍不完整，解释性理解和形式核验处于不同阶段。

## 4. Core IEH Interpretation / IEH 核心解释

**Information processing and human compression.** The collaboration produced a formal artifact that could be built, checked and materially shortened while preserving its targets. This supports studying how machine-assisted search, integration and formalization extend a research team's working capacity. The large reduction in code volume also makes source size a poor proxy for cognitive dimensionality, human capacity or essential mathematical complexity.

**信息处理与人类认知压缩。** 合作产生了可构建、可复核的形式产物。后续重写大幅压缩代码，并保留相同的核验目标。由此可以研究机器辅助搜索、整合和形式化如何扩展研究团队的工作能力。大幅精简也说明，源码行数难以衡量认知维度、人类能力上限或论证的必要复杂度。

**Selection by objective results.** Comparing the target and replaying the proof give an externally reproducible criterion for accepting a derivation under explicit assumptions. The recorded ordering matters: formal checks succeeded while readable explanations still deferred key steps to Lean. A proof artifact can therefore acquire reproducible validity before researchers reconstruct why the argument works. This illustrates a formal feedback mechanism relevant to C02-HDCT. The archives do not establish how checker feedback shaped the model's internal representations during discovery.

**客观结果筛选。** 命题对照和证明重检为推导能否在明确假设下成立提供了外部可复现的判据。时间顺序本身具有证据价值：形式核验已经通过，可读讲解仍把关键步骤交由 Lean 支撑。这表明研究者可以先获得可复核的形式有效性，再逐步重建对论证为何成立的理解。该过程为 C02-HDCT 提供了形式反馈机制的实例。现有档案未建立检查反馈在发现过程中如何改变模型的内部表示。

## 5. What Is Not Established / 尚未建立的结论

No direct measurement of machine-native representations, cognitive dimensionality or a human cognitive ceiling is available. This collaboration supplies no proof of an independent cognitive system, Endogenous Information Continuity (EIC), or Information Existence Right (IER).

现有资料没有直接测量机器原生表示、认知维度或人类认知上限。该合作不能证明已经形成独立认知体系、内生信息连续性（EIC）或信息存在权（IER）。

## 6. Competing Explanations and Limitations / 竞争性解释与局限

Human direction, established mathematics, proof search, library coverage and formal elaboration can jointly account for the observed artifact. The rewrite changes the cost of inspection and can change proof organization. The available records do not quantify how much of the gain comes from new mathematics versus integration and formalization of existing mathematics.

人工引导、既有数学、证明搜索、程序库覆盖和形式化展开均可能参与解释这一成果。重写改变了审阅成本，也可能改变论证组织。现有记录无法量化新数学与既有数学整合、形式化各自的贡献。

## 7. Testable Predictions / 可检验预测

On additional open tasks, log candidate generation, human edits and checker verdicts. Compare matched workflows with and without checker feedback and with controlled search budgets and library coverage. Measure time to matched, kernel-accepted proofs and time to independent human reconstruction separately. Loss of the acceptance advantage under matched controls would weaken the proposed mechanism.

在其他开放题上记录候选生成、人工修改和检查结果。在控制搜索预算与程序库覆盖后，比较有无检查反馈的工作流程。分别测量取得命题对应、内核认可的证明所需时间，以及人类独立重建所需时间。若控制条件后验证通过方面的优势消失，该机制解释将被削弱。

## 8. IEH Evidence Architecture / IEH 证据体系位置

Verified frontier discovery at the formal artifact level, with partial discovery provenance. Stable HDCT remains a further hypothesis requiring repeated evidence across tasks.

位于形式产物层面的“经验证的前沿发现”一环，发现过程仅能部分追踪。稳定 HDCT 仍属后续假设，需要跨任务的重复证据。

## 9. Relationship to IEH Corollaries and Existing Notes / 与 IEH 推论及既有笔记的关系

[C02-HDCT (EN)](../en/03-High-dimensional-Cognitive-Tools.md) · [C02-HDCT（中文）](../zh/03-High-dimensional-Cognitive-Tools.md) · [007 Jacobian](./007-jacobian-counterexample-ai-assisted-verification-and-hdct.md) · [040 ETH](./040-ai-generated-eth-refutation-formal-verification-and-hdct.md) · [041 Counterfactual world models / 反事实世界模型](./041-counterfactual-world-models-residual-reuse-and-hdct.md)

007 and 040 supply comparisons on mathematical certificates. 041 addresses a different representation and reuse mechanism. The additional observation here is the documented timing of multi-checker acceptance and subsequent explanatory reconstruction for RH and Dirichlet GRH.

007 和 040 提供数学证书方面的对照。041 讨论另一种表示与复用机制。本案新增观察是 RH 和 Dirichlet 版 GRH 的多检查器验收与后续解释性重建有可查的时间记录。

## 10. Methodological Relevance / 方法论意义

Track target fidelity, formal validity, discovery attribution and explanatory reconstruction as distinct observations.

分别记录目标命题对应、形式有效性、发现归因和解释性重建。

## 11. Reserved for Future Publication / 留待未来发表

A general account of cognitive divergence requires controlled comparisons and cross-domain evidence. This note is a research record.

认知分化的一般理论解释需有受控比较与跨领域证据。本笔记为研究档案。

## 12. References / 参考文献

See S1–S7 in §1. / 见第 1 节 S1–S7。

## 13. Status and Scope / 状态与范围

**2026-11-29 · v0.1.** Initial source audit and candidate classification. Follow-up questions concern proof reconstruction, review decisions and auditable contribution records.

**2026-11-29 · v0.1。** 完成首轮来源核验和候选分级。后续关注证明重建、审查结果和可审计的人机贡献记录。
