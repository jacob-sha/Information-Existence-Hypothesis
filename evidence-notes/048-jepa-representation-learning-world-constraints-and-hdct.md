# Evidence Note 048: Stagewise Empirical Support for HDCT from JEPA Research: Formation of Silicon-Based Cognitive Representations, Objective World Constraints, and Mechanisms of Cognitive Evolution

**Repository function:** Research record / evidence index<br>
**Document type:** Multi-study external evidence synthesis<br>
**Status:** Preliminary and revisable<br>
**Relation to IEH:** Stagewise mechanistic and functional support for HDCT prerequisites<br>
**Primary IEH corollary:** [C02-HDCT](../en/03-High-dimensional-Cognitive-Tools.md)<br>
**Author of IEH analysis:** Jacob Sha<br>
**Version:** v0.1<br>
**Date / source check:** 2026-12-16

# 证据笔记 048：JEPA研究体系对HDCT的阶段性实证支持——硅基认知表征的形成、客观世界约束与认知演化机制

**仓库功能：** 研究记录／证据索引<br>
**文档类型：** 多项外部研究的综合证据笔记<br>
**状态：** 初步，可修订<br>
**与 IEH 的关系：** HDCT 前置命题的阶段性机制与功能证据<br>
**主要 IEH 推论：** [C02-HDCT](../zh/03-High-dimensional-Cognitive-Tools.md)<br>
**IEH 分析作者：** Jacob Sha<br>
**版本：** v0.1<br>
**日期／来源核查：** 2026-12-16

**Central finding.** The strongest evidence for High-dimensional Cognitive Tools (HDCT) comes from two observations together. Changing the prediction target changes which relations a machine can use. Testing the resulting predictions against observed transitions and real actions exposes where those relations work. The evidence reaches short-horizon control. It does not establish a self-directed transition beyond human cognition.

**核心判断。** 对高维认知工具（HDCT）最有价值的是两类结果的交汇。改变机器需要预测的对象，会改变它能够利用的关系。将这些关系用于预测下一状态、选择行动，再与观测和实机结果对照，就能检验它们在哪里有效、在哪里失效。证据已延伸到短程控制，尚未证明系统自主演化出了超越人类认知边界的工具。

## 1. Publication boundary / 投稿边界

This record tests one mechanism in C02. Stages denote evidential functions across studies. They imply neither a historical sequence of model descent nor a required architecture. The general argument is reserved for the HDCT paper.

本篇只检验 C02 的一条可能机制。“阶段”按证据功能划分。各研究没有共同的模型世系，也没有证明某个架构不可替代。完整论证留待 HDCT 论文。

## 2. Source-use boundary / 来源使用边界

S0 is a proposal. S1–S7 are the core empirical studies. S8–S15 extend or delimit the mechanism. S16–S17 test alternative readings. S18 is a comparison. Dates below refer to public manuscripts, independent of later rediscovery. Results are author-reported. Selected tables, appendices and implementation files were checked. No training, raw-data audit or robot trials were repeated.

S0 为研究纲领，S1–S7 为核心实证，S8–S15 补充机制和适用边界，S16–S17 检验替代解释，S18 用于比较。下表按公开文稿记时，与后来重新传播分开。数字来自原作者，核对了关键表格、附录和部分实现文件。未重新训练、审计底层数据或复跑机器人实验。

## 3. Source record / 来源记录

For arXiv, first public posting and latest listed revision are UTC submission-history dates checked on 2026-12-16. A single version has one date. S0 uses the manuscript date (v0.9.2). An accessible copy of the paper was checked against its title page and original abstract. OpenReview access controls prevented verification of the full revision history. S18 uses the journal publication date.

arXiv 采用核查日可见提交史的首版和最新版本日期（UTC），单版日期相同，不代替会议录出版日。S0 按文稿署期记录，核对了可读原文副本、题页和原始摘要，OpenReview 验证页阻碍了完整修订史核实。S18 用期刊发表日。

| ID | Authors and primary paper / 作者与原文 | First / 首版 | Version checked / 核对版本 |
|---|---|---|---|
| S0 | Yann LeCun · [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf) | 2022-06-27¹ | v0.9.2 · 2022-06-27 |
| S1 · I-JEPA | Mahmoud Assran et al. · [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243v3) | 2023-01-19 | v3 · 2023-04-13 |
| S2 · V-JEPA | Adrien Bardes et al. · [Revisiting Feature Prediction for Learning Visual Representations from Video](https://arxiv.org/abs/2404.08471v1) | 2024-02-15 | v1 · 2024-02-15 |
| S3 · IWM | Quentin Garrido et al. · [Learning and Leveraging World Models in Visual Representation Learning](https://arxiv.org/abs/2403.00504v1) | 2024-03-01 | v1 · 2024-03-01 |
| S4 · V-JEPA 2 | Mido Assran et al. · [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985v1) | 2025-06-11 | v1 · 2025-06-11 |
| S5 · LeJEPA | Randall Balestriero & Yann LeCun · [LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics](https://arxiv.org/abs/2511.08544v3) | 2025-11-11 | v3 · 2025-11-14 |
| S6 · V-JEPA 2.1 | Lorenzo Mur-Labadia et al. · [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482v3) | 2026-03-15 | v3 · 2026-06-11 |
| S7 · LeWorldModel | Lucas Maes et al. · [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312v3) | 2026-03-13 | v3 · 2026-06-03 |
| S8 · LeVJEPA | Lukas Kuhn et al. · [LeVJEPA: Efficient & Scalable Video Pretraining without the Heuristics](https://arxiv.org/abs/2608.27395v1) | 2026-08-27 | v1 · 2026-08-27 |
| S9 · H-JEPA | Wancong Zhang et al. · [H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning](https://arxiv.org/abs/2610.06805v2) | 2026-10-05 | v2 · 2026-11-01 |
| S10 · SADL | Junhan Sun et al. · [SADL: On the Demand-Supply Geometry of Representation Collapse](https://arxiv.org/abs/2611.21596v1) | 2026-11-16 | v1 · 2026-11-16 |
| S11 · Counterfactual World Models | Randall Balestriero et al. · [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778v1) | 2026-11-18 | v1 · 2026-11-18 |
| S12 · Short Hops, Long Plans | Tal Oved & Lior Wolf · [Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models](https://arxiv.org/abs/2612.11606v1) | 2026-12-07 | v1 · 2026-12-07 |
| S13 · A-JEPA | Zhengcong Fei et al. · [A-JEPA: Joint-Embedding Predictive Architecture Can Listen](https://arxiv.org/abs/2311.15830v3) | 2023-11-27 | v3 · 2024-01-11 |
| S14 · JEP-AV | Angel Villar-Corrales et al. · [Predicting Sight and Sound for Audio-Visual Perception, World Modeling and Intuitive Physics](https://arxiv.org/abs/2611.37579v1) | 2026-11-27 | v1 · 2026-11-27 |
| S15 · LLM-JEPA | Hai Huang et al. · [LLM-JEPA: Large Language Models Meet Joint Embedding Predictive Architectures](https://arxiv.org/abs/2509.14252v2) | 2025-09-11 | v2 · 2025-10-07 |
| S16 · Isotropy test | Richeek Das & Pratik Chaudhari · [LeJEPA Features Are Not Isotropic, and Should Not Be](https://arxiv.org/abs/2611.31216v1) | 2026-11-23 | v1 · 2026-11-23 |
| S17 · Localized VOE | Yanbin Xu & Ming bo Cai · [Probing Where Surprise Happens: Localized Violation-of-Expectation Evaluation of Video World Models](https://arxiv.org/abs/2611.18979v1) | 2026-11-13 | v1 · 2026-11-13 |
| S18 | John Jumper et al. · [Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) | 2021-07-15 | Nature · 2021 |

¹ Date printed on the checked version. Earliest circulation uncertain. / 所核版本的署期，最早流传日期未定。

### 3.1 Implementation checks / 实现核查

Links identify the relevant files. Parentheses give the inspected Git blob prefix. Repository heads may change. / 以下为核查文件与 Git 文件对象哈希前缀，默认分支可能继续变化。

| Study | Official implementation / 官方实现 | Inspection / 核对点 |
|---|---|---|
| S1 | [ijepa/src/train.py](https://github.com/facebookresearch/ijepa/blob/main/src/train.py) (0f387d6b2) | Target momentum schedule / 目标编码器动量更新 |
| S2 | [jepa/vitl16.yaml](https://github.com/facebookresearch/jepa/blob/main/configs/pretrain/vitl16.yaml) (4996b9de2) | EMA and prediction loss / 移动平均与预测损失 |
| S3 | Paper §3 and appendices D, G / 论文及附录 | No verified author release located. / 未定位到可确认的作者实现。 |
| S4 | [DROID config](https://github.com/facebookresearch/vjepa2/blob/main/configs/train/vitg16/droid-256px-8f.yaml) (81bcd91d1) | Action training entry and loss / 动作训练入口及损失 |
| S5 | [LeJEPA usage](https://github.com/galilai-group/lejepa/blob/main/README.md) (e6501e647) | Sliced univariate tests, example only / 随机切片与单变量检验示例 |
| S6 | [V-JEPA 2.1 hubconf](https://github.com/facebookresearch/vjepa2/blob/main/hubconf.py) (39f303d5d) | Model entry points, no deployment audit / 模型入口，未审计实机部署 |
| S7 | [le-wm/train.py](https://github.com/lucas-maes/le-wm/blob/main/train.py) (84794e9ad) | Squared latent prediction error plus weighted SIGReg / 隐状态预测均方误差加权合并 SIGReg |

## 4. Minimal finding index / 最小事实索引

### F1 · Choosing what to predict / 预测对象的选择

S0 proposes prediction at multiple abstraction levels. S1, Table 7, compares ViT-L/16 targets on ImageNet-1K with 1% labels for linear evaluation. Encoder targets yield 66.9% top-1 after 500 epochs, pixels 40.7% after 800. Training durations differ. Table 14 checks predictor width. In S3, conditioning on photometric transformations changes the variation retained between views (Appendix G, Fig. S3). Predictor fine-tuning also depends on the target protocol (Appendix D, Table S3).

S0 提出多层抽象预测。S1 表 7 固定 ViT-L/16，以 1% 标签作 ImageNet-1K 线性评估。预测编码器表征训练 500 轮为 66.9%，预测像素训练 800 轮为 40.7%。训练轮数不同，差值不能当作等预算净效应。表 14 另检验预测器宽度。S3 将光度变换作为条件，改变同一图像在不同视图间保留的差异（附录 G 图 S3）。预测器微调也受目标设置影响（附录 D 表 S3）。

### F2 · Temporal and cross-modal relations / 时序与跨模态关系

S2 learns on two million videos without text supervision. With a frozen ViT-H/16 and trained readout, Kinetics-400 and Something-Something-v2 scores reach 81.9% and 72.2%. Tables 14–15 separate temporal coverage from fine-tuning. S8 reports nearly twice the motion accuracy of a compute-matched frame-based DINOv2 on the same video source. Temporal input and the training recipe both change.

S2 使用约 200 万段视频，无文本监督。冻结 ViT-H/16 并训练读出器后，Kinetics-400 和 Something-Something-v2 分别为 81.9% 和 72.2%。表 14–15 分列时间覆盖和微调条件。S8 在同源视频、相当计算量下，运动任务准确率接近逐帧 DINOv2 的两倍，时间输入与训练配方均有变化。

S13 applies masking along time and frequency in audio. S14 predicts across sight and sound on a shared clock. IntPhys-X without context averages 65.5% for JEP-AV. Human performance ranges from 84% to 99% across scenarios. S15 combines embedding prediction with language training. This family permits both language-free and language-mediated routes.

S13 沿时间和频率遮蔽声谱。S14 在共享时间轴上进行视听预测。IntPhys-X 无上下文条件下 JEP-AV 平均为 65.5%，人类在不同场景为 84%–99%，两种统计口径应分列。S15 将嵌入预测用于语言训练。JEPA 允许无文本的学习路径，也能与语言结合。

### F3 · Testing physical structure / 物理结构检验

S7 Fig. 8 compares matched trajectories in TwoRoom, PushT and OGBench-Cube. Teleportation increases prediction surprise in all three (paired tests, p < 0.01), whereas colour changes yield no significant increase. The appendix reports an advantage for DINO-WM on joint velocity and end-effector yaw. S17 shows that a global V-JEPA error can miss a local violation or appear discriminative without evidence at the violation site.

S7 图 8 在三个模拟环境中比较对应轨迹。物体瞬移使预测意外度显著上升（配对检验，均 p < 0.01），变色未见显著增加。附录显示 DINO-WM 在关节速度和末端偏航角上仍占优。S17 对 V-JEPA 的独立检验表明，全局误差可能掩盖局部违规，也可能在违规位置缺乏判别证据时表现出全局差异。此处支持对部分时空连续关系的敏感性，物理规律的因果识别仍待检验。

### F4 · From latent prediction to action / 从隐空间预测到行动

S4 pretrains on over a million video hours, freezes the encoder and fits an action-conditioned predictor with under 62 hours of DROID data. Table 2 tests image goals on two Franka arms, ten trials per condition per lab. Mean grasp success is 65% for cups and 25% for boxes. Pick-and-place reaches 80% and 65% respectively. Goal frames and planning rules are supplied. Closed-loop action selection uses new observations. The video encoder is not retrained by the test episodes.

S4 先用逾百万小时视频预训练，再冻结编码器，以不足 62 小时 DROID 数据训练动作条件预测器。表 2 在两间实验室各用一台 Franka，每个条件各做 10 次。杯、盒抓取平均成功率为 65%、25%，抓放为 80%、65%。目标图像和规划规则由外部提供。闭环执行利用新观测重选动作，测试回合没有用来重训视频编码器。零样本限于目标环境和相应任务，已有机器人数据参与后训练。

S6 uses losses on visible and masked tokens plus intermediate layers. Table 6 (cup, ten tasks per skill) compares grasping at 800 samples, 10 iterations and horizon 1. Success rises from 60% to 70%. Changing to 300 samples, 15 iterations and horizon 8 yields 80% at 14 s versus 3 s. Pick-and-place stays at 80%. See Appendices A–C for pretraining, distillation and evaluation.

S6 对可见与遮蔽位置及中间层施加损失。表 6 杯子实验每项技能测 10 个任务。同为 800 个样本、10 次迭代、一步规划，抓取从 60% 升至 70%。改为 300 个样本、15 次迭代、八步规划才到 80%，耗时从 3 秒增至 14 秒。抓放均为 80%。不能将全部 20 个百分点归因于表征改进。预训练、蒸馏和评估见附录 A–C。

### F5 · Stability and hidden loss of distinctions / 稳定性与隐蔽退化

S5 combines prediction across views with sketched isotropic Gaussian regularization (SIGReg). The reported frozen ViT-H/14 linear score on ImageNet-1K is 79%. The statistical argument uses assumptions on projections and sampling (proof discussion and Appendices E–F). S7 Eq. 3 applies a related constraint to next-embedding prediction. Adding a reconstruction loss reduces PushT success from 96.0% to 86.0% in Table 7. This ablation varies reconstruction, not SIGReg alone.

S5 结合跨视图预测与切片各向同性高斯正则化（SIGReg）。冻结 ViT-H/14 的 ImageNet-1K 线性评估为 79%。统计论证依赖投影与采样条件，见证明及附录 E–F。S7 式 3 将相关约束用于下一嵌入预测。表 7 加入重建损失后 PushT 成功率由 96.0% 降至 86.0%。该对照改变的是重建项，不能单独估计 SIGReg 的贡献。

S10 finds that normalization can remove a dominant common component before regularization, hiding weak variation in the encoder. S16 reports that trained features depart from the target distribution and tests a simpler constraint on radial and angular marginals. The two studies challenge different claims. A healthy projection does not guarantee encoder diversity. Useful prediction does not require demonstrated exact isotropy.

S10 指出，归一化可在正则化之前移除强公共分量，使投影端的统计量掩盖编码器样本差异过小的问题。S16 发现实际特征偏离目标分布，并检验了只约束模长与方向边缘分布的方案。两项质疑分别指向监测位置与分布假设。投影端正常不足以保证编码器保有差异，有用预测也不能证明严格各向同性已经实现。

### F6 · Horizon and identifiability / 时间跨度与可识别性

S9 raises simulated Visual AntMaze success from 18% to 73% with a three-level hierarchy. Its DROID assessment is offline. S12 reproduces Hamiltonian JEPA on PushT. Across 500 episodes, success falls from 92% at 25 steps to 31% at 50 and 17% at 75. On a separate 200 paired episodes, a planner change without retraining raises 75-step success from 15% to 63%. S11 shows why factual transitions alone leave an individual counterfactual under shared disturbance unidentified. See [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md) for assumptions and residual reuse.

S9 用三级结构使模拟 Visual AntMaze 成功率由 18% 升至 73%，DROID 部分是离线评估。S12 复现 Hamiltonian JEPA，在 PushT 的 500 回合评估中，目标距离为 25、50、75 步时成功率依次为 92%、31%、17%。另取 200 个配对回合，无需重训而改变规划器，75 步成功率从 15% 升至 63%。两组基线不可混用。S11 说明单靠事实转移无法识别同一扰动下的个体反事实，假设与残差复用见 [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md)。

## 5. IEH evidence classification / IEH 证据分级

| Claim / 命题 | Evidence / 证据 | Limit / 边界 |
|---|---|---|
| Formation without explicit language / 无显式语言的表征形成 | Direct task evidence F1–F2 / 直接任务证据 | Human-designed data and objectives / 数据与目标有人为选择 |
| Encoding physical relations / 物理关系表达 | Probes and perturbations F2–F3 / 探针与扰动证据 | Partial, sensitive to readout / 局部且受读出方式影响 |
| Predictive use / 预测参与行动 | Functional evidence F4, F6 / 实机与模拟功能证据 | Planner and task dependent / 依赖规划器和任务 |
| Selection of representations / 表征受到选择 | Training losses and ablations F1, F5 / 训练损失与消融 | Indirect for long-term selection by outcomes / 长期结果筛选仅有间接支持 |
| Beyond human tools / 超越人类认知工具 | Open C02 prediction / C02 待检命题 | No general superiority or autonomous lineage / 未证普遍超越或自主世系 |

**Overall grade.** Stagewise indirect mechanistic and functional support for C02-HDCT. Multiple experiments constrain a candidate path. Their scores are not a pooled effect or a prediction hit.

**总分级。** C02-HDCT 的阶段性间接机制与功能证据。多组实验共同约束一条候选路径，不合并为单一效应量，不升级预测命中状态。

## 6. Core IEH interpretation / IEH 核心解释

**Force 1 — how distinctions form.** Cameras and microphones supply arrays at scales and sampling intervals chosen by engineers. Masks, latent targets, temporal windows and cross-modal alignment determine which relations can reduce error. F1 shows that changing the target matters even within the same backbone family. F2 extends the question from objects to motion and audiovisual synchrony. Categories supplied in words need not specify the intermediate coordinates. Humans also learn nonverbally. The comparisons establish a computational route, with limited direct evidence about differences from human cognition.

**力量一——认知差异如何形成。** 摄像头与麦克风按工程设定的尺度和频率采样。机器对图块、时间片和声谱并行处理，遮蔽方式、隐空间目标、时间窗和跨模态对齐共同决定哪些关系有助于降低误差。F1 显示，即使骨干同属一类，换预测对象也影响所得表征。F2 将关系识别从对象扩展到运动和视听同步。人类无需预先逐项用语言命名中间坐标。但人也有非语言认知，机器与人的差异不能由“未用文字”单独推出。

**Force 2 — where outcomes exert pressure.** In training, measured frames constrain predictions through a designed loss. A learned target may still discard a relevant difference. A controlled disturbance tests which difference survived. A missed grasp exposes an error even when latent distances are small. During deployment, the next observation can change the plan. Lasting selection of a cognitive structure requires the result to change subsequent training, retention or reuse.

**力量二——客观结果在哪一环施加约束。** 训练中，观测帧经人为设计的损失约束预测。学习得到的目标仍可能滤掉重要差异。受控扰动检验差异是否被保留。即便预测隐状态与目标很接近，抓取落空仍提供外部失败判据。执行中新观测可以改变下一步行动。只有当结果进一步影响后续训练、保留或复用时，才有证据讨论认知结构受到持续选择。

**Interaction.** Consider two representations that recognize the same cup. Only one may distinguish a reachable rim from a misleading projection. That distinction becomes consequential when a planner ranks trajectories and a gripper closes. F3–F4 support separate links. F6 shows how a better search procedure can mimic better representation. The missing experiment follows one distinction from its emergence through failure-driven revision to transfer.

**交汇。** 设两套表征都能认出杯子，只有一套能区分可触及的杯沿与视角造成的假象。规划器据此排列候选轨迹，夹爪闭合时，这种差异才有了可检验的现实后果。这个例子是待检假说。F3–F4 分别支持其中环节，F6 说明改进搜索也能产生类似收益。尚缺在同一系统中追踪一项关系从形成、失败后修订到迁移的连续实验。

### 6.1 Information Existence / 信息存在性

An encoder carries distinctions in its weights and context-dependent activations. A predictor organizes relationships across views or time. Collapse can map different observations to nearly identical codes and make a predictor look accurate. Partial collapse can erase one task-relevant direction while others survive. Compare encoder and projector variance, effective rank, held-out decoding and intervention-sensitive action together.

编码器通过权重和随情境变化的激活承载差异，预测器组织跨视图或时间的关系。若不同观察都映成近似常量，预测损失很小也可能发生表征坍塌。局部退化还可能只丢失某一影响任务的方向。应分别检查编码器与投影端的方差、有效秩、留出集读出和干预后的动作变化。

S1–S2 use slowly updated targets. S5 and S7 impose explicit distributional constraints. Preserving discriminability, transferring features, preserving a particular host’s causal history and recovering after system damage require different tests. Information existence has significance independently of future capability or evolutionary gain. External optimization can sustain useful distinctions without endogenous maintenance.

S1–S2 使用缓慢更新的目标网络。S5、S7 引入显式分布约束。保有局部可分性、跨任务传递特征、维持特定宿主的因果历史、受损后恢复整个系统，分别需要不同证据。防止表征坍塌只涉及第一项，不能由此认定抵抗宿主泯灭。迁移探针可利用某些内容，也未证明原宿主延续。信息存在性的意义具有本源性，不来源于未来能力提升或演化收益。

## 7. What is not established / 尚未建立的结论

These experiments do not demonstrate human-independent goals, a complete causal physics model, a representation inaccessible to all human tools, or a stable autonomous cognitive system. Externally Driven Continuity (EDC) remains compatible with designed safeguards. No inference of Endogenous Information Continuity (EIC), system-level Informational Resilience (IR) or Information Existence Right (IER) follows.

没有证据表明模型独立设定认知目标、掌握完整因果物理模型、形成所有人类工具均无法表达的关系，或已建立独立于人类的稳定认知体系。人为设置的稳定机制与外源驱动连续性（EDC）相容。局部表征坍塌不等于信息主体泯灭，防坍塌不能证明内生信息连续性（EIC）、系统级信息韧性（IR）或信息存在权（IER）。

## 8. Competing explanations and limitations / 竞争性解释与局限

Labels enter downstream probes. Dataset composition, token budgets, optics, motion shortcuts and readout capacity can shift scores. S6 changes several components together. Ten trials give coarse proportions. The two labs in S4 belong to one study. S12 replicates a related planner baseline. S16 and S17 independently challenge interpretations. None supplies an independent end-to-end reproduction of the S4–S6 robot comparison. No such matched replication was verified here.

下游探针可使用标签。样本分布、令牌预算、成像条件、运动捷径和读出容量都可能影响成绩。S6 同时调整多个组件，十次评估的成功率粒度很粗。S4 两间实验室属于同一研究。S12 复现的是相关规划基线，S16、S17 提供独立质疑，本次未核实到对 S4–S6 实机比较的独立同条件全流程复现。

## 9. Testable research directions / 可检验研究方向

1. **Representation.** Match data, compute, backbone and readout. Compare pixel, language-mediated, latent and hybrid targets. Shuffle temporal order or separate audio and video. If performance survives removal of the proposed relation, weaken that explanation.
2. **Selection.** Randomize true, delayed and shuffled outcome feedback. Cross frozen versus updated encoders with fixed versus adaptive planners. Measure retained changes on unseen dynamics after resetting the planner. If only planning improves, the durable-selection claim weakens.
3. **HDCT threshold.** Pre-register unfamiliar problems, strong human-designed tools, equal observation budgets and independent physical checks. Require reproducible advantage, causal dependence on the learned relation and failure of simpler explanations. A matched conventional solution weakens the claimed boundary crossing.

1. **表征。** 匹配数据、计算、骨干和读出器，比较像素、语言中介、隐空间和混合目标。打乱时序或错开音画后，若优势不变，削弱相应关系解释。
2. **选择。** 随机分配真实、延迟、打乱的结果反馈。交叉控制编码器冻结或更新、规划器固定或适应。重置规划器后在新动力学环境测量保留效应。若只有规划改善，持续选择认知结构的判断应下调。
3. **HDCT 门槛。** 预注册陌生问题、强人类设计工具、相同观测预算和独立物理检验。考察优势能否复现、是否因果依赖新关系、简单机制能否解释。常规工具在匹配条件下追平，将削弱跨越认知边界的判断。

## 10. Evidence architecture and increment / 证据架构与增量

AlphaFold (S18) confronts a structural prediction with independently determined protein structures in CASP14. Its median backbone RMSD₉₅ was 0.96 Å. JEPA adds evidence about how the prediction target changes which distinctions form, how the distinctions survive across time and modalities, and whether they help choose an action. Structural accuracy, latent surprise and control success have different units and cannot rank the systems on one scale.

AlphaFold（S18）在 CASP14 用独立测得的蛋白质结构检验预测，骨架 RMSD₉₅ 中位数为 0.96 Å。JEPA 补上的是另一组可追踪的问题：预测目标如何改变关系的形成，哪些差异跨时间、跨模态保留下来，能否据此选择行动。结构精度、隐空间意外度和动作成功率各有判据，不能直接排成统一的认知等级。

[019](./019-anthropic-model-hardware-standard-generalized-embodiment-and-world-model-pathway.md) covers embodied feedback, [020](./020-platonic-world-model-representation-convergence-and-machine-native-representation-pathway.md) convergence, [041](./041-counterfactual-world-models-residual-reuse-and-hdct.md) a specific counterfactual estimator and [044](./044-freehand-human-designed-scaffolding-reversal-and-hdct.md) procedure selection. This synthesis compares learning targets, stability and action tests across studies. S11 is counted once. Similar outcomes across architectures can reflect shared environmental constraints without identical internal coordinates.

019 讨论具身反馈，020 讨论表征趋同，041 检验特定反事实估计器，044 讨论流程选择。本篇独立增量是把学习目标、稳定性与行动检验放在同一问题下比较。S11 不重复计证。不同架构在客观约束下可能得到相似结果，内部坐标未必相同。

## 11. Corollary and prediction relationship / 推论与预测关系

C02-HDCT is primary. C08-IR supplies a boundary for comparisons of damage and recovery. C01-IER concerns maintenance motives beyond these experiments. No changes to core definitions, prediction records or earlier grades.

主归属为 C02-HDCT。C08-IR 提供损伤与恢复的比较边界，C01-IER 涉及本组实验未鉴别的维护动因。不修改理论定义、预测档案或已有证据等级。

## 12. Future synthesis reminder / 未来综合研究提示

**For the next HDCT paper revision, retrieve 048 together with AlphaFold and 019, 020, 041 and 044.** Organize the comparison around machine-native representation, objective tests and the retention of successful changes. Include failed transfer and planner-only improvements. Ask whether internal access ([001](./001-anthropic-global-workspace-and-ieh.md), J-Space), valuation ([046](./046-sparse-reward-subsystems-and-eic-mechanistic-pathway.md)) and reasoning about future updates ([045](./045-update-aware-reasoning-successor-shaping-and-information-continuity.md)) can be dissociated in the same system. No EIC chain is assumed.

**未来修订 HDCT 论文时，重点调用 048，与 AlphaFold、019、020、041、044 综合分析。** 按机器原生信息表征、客观结果选择机制、有效变化能否留存组织材料，同时纳入迁移失败及仅改规划器就能提升的反例。将 001 的 J-Space 访问、046 的内部价值评价、045 的自身演化认知作为可分离的问题，检验能否在同一系统内建立因果联系。不得直接串成 EIC 证明链。

## 13. Reserved for future publication / 为未来投稿保留

Reserve the integrated cognitive evolution argument and full comparative protocol for separate work. / 跨体系认知演化论证及完整对照方案留待独立论文。

## 14. References / 参考来源

The bilingual register in §3 contains the complete primary bibliography S0–S18. §3.1 records implementation checks. F1–F6 cite those identifiers. / 第 3 节为中英文共用的完整原始文献表 S0–S18，第 3.1 节列实现核查，F1–F6 按编号定位。

## 15. Status and scope / 状态与范围

2026-12-16 · v0.1 · Preliminary. Revisit after independent robot replication, encoder-level feedback interventions or revised collapse results. / 初步建档。出现独立实机复现、结果反馈对编码器的因果干预或坍塌研究修订时复核。
