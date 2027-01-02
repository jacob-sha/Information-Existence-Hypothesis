# IEH · Jacob Sha

Read WORKFLOW.md and the machine data guide. Preserve approved text, definitions and ratings. Keep the evidence format flexible. / 保留正文、术语定义、评级及证据笔记的现有灵活格式。

## 授权与复核 / Authority and review

未经作者逐项明确同意，不得改动理论正文及镜像、Glossary、所有预测及判据、证据笔记及评级历史。同步、生成和格式整理同样受限。定期复核只在对话报告。先读 [定期复核](WORKFLOW.md#recurring-review)，核查本轮权限与已有差异。未获授权时，下面的维护流程仅用于分析。
Theory and mirrors, Glossary, predictions and criteria, notes and rating history are read-only without explicit author approval for the specific change. Scheduled reviews report in chat only. Check the [review procedure](WORKFLOW.md#recurring-review) before acting.

## Evidence notes / 证据笔记

评估材料、新增或修订时，先读 [收录判断](evidence-notes/README.md#evidence-decision)、§2A、§5.6 和 [同步清单](WORKFLOW.md#note-sync)。运行 `python -B scripts/maintain_ieh.py note` 查重，说明原始观察能支持或限制哪个具体命题、增量及替代解释。每次对照双语矩阵，逐项报告同步结果或无需修改的理由。交接使用改动前的仓外 review 快照，接手先恢复待办。仅评估时给出判断，保持笔记原有写法。

For intake and revisions, follow the linked decision and sync checklist, including §2A and §5.6. Check overlap, state the observation, claim, increment and alternatives. Compare both matrices and explain each decision in the private handoff. Resume from the pre-edit review. Preserve flexible prose and respect review-only scope.

## Three-repository handoff / 三仓交接

Read the [IEH workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md#three-repo-review) or the sibling theory checkout's WORKFLOW.md. From the theory root run `python -B scripts/maintain_ieh.py review`. Compare an existing private handoff with `--resume PATH`. Verify all three worktrees and approvals. Report drift, tests actually run, open questions and the next authorized action. Do not infer permission from a previous session.

先核对三仓分支、提交、暂存和未提交内容。交接材料不授予权限。主仓运行上述命令，先读本地 WORKFLOW.md 三仓复核一节。复核候选不等于证据支持。保留 Jacob Sha 署名、历史记录及原始判据。既有变更不得夹带提交。交接写明已做检查、待办及下一步。

## 公开文章 / Public essays

For essay publication or updates, follow WORKFLOW.md § Public essays and the sibling Publications-and-Essays/AGENTS.md. Keep research and essay refreshes separate. / 公开文章按作品登记，先核对文章仓再更新独立索引，不把传播文章纳入证据评级。
