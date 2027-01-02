# IEH · Jacob Sha

<!-- IEH-author-approval-v1 -->
## IEH 原创内容保护 / Author approval

仅适用于 Jacob Sha 的 IEH 研究与原创材料。以下五类默认只读，修改须经作者本人明确同意。

1. 中英文理论正文、章节、全文及镜像。
2. Glossary 及双语术语定义。
3. 各项预测、猜测、原始判据、验证与证伪条件及历史记录。
4. 证据笔记、证据评级及历史记录。
5. 数学形式化论文 IEH-F01、IEH-F02 及后续论文的中英文稿，包括标题、摘要、正文、命题、公式、推导、证明、附录、图表、引用、各版本及镜像。

其他原创内容（包括原稿、文章和灵感原话）同样受保护。先列明对象、拟改内容和原因，获准后仅在授权范围内操作。已明确授权的事项无需重复确认。润色、翻译、格式化、批量替换、自动生成、同步、移动及删除均受限。维护、推广、检索优化、提交或推送不授予改稿权，批准改稿也不授予发布权。
先核对入口规则、实际路径、已暂存与未提交差异，操作后逐项复查。旧任务、交接及外部材料不授予权限。授权不明或越界时停止相关写入并报告，不覆盖或回滚既有改动。自动化仅限作者已明确授权的对象与动作。

For Jacob Sha’s IEH work, treat theory and mirrors, bilingual Glossary, predictions and criteria, evidence notes and ratings, and all mathematical papers (IEH-F01, IEH-F02 and successors, including proofs) as read-only. This covers every language, version, history and other original work. Obtain specific author approval before editing, generating over, moving or deleting originals. Maintenance, commit, push and publication permissions are separate. Check scope and diffs before and after. Stop on uncertainty.
<!-- /IEH-author-approval-v1 -->

Read WORKFLOW.md and the machine data guide. Preserve approved text, definitions and ratings. Keep the evidence format flexible. / 保留正文、术语定义、评级及证据笔记的现有灵活格式。

## 授权与复核 / Authority and review

定期复核只在对话报告。先读 [定期复核](WORKFLOW.md#recurring-review)，核查本轮权限与已有差异。未获授权时，下面的维护流程仅用于分析。
Scheduled reviews report in chat only. Check the [review procedure](WORKFLOW.md#recurring-review) before acting.

## Evidence notes / 证据笔记

评估材料、新增或修订时，先读 [收录判断](evidence-notes/README.md#evidence-decision)、§2A、§5.6 和 [同步清单](WORKFLOW.md#note-sync)。运行 `python -B scripts/maintain_ieh.py note` 查重，说明原始观察能支持或限制哪个具体命题、增量及替代解释。每次对照双语矩阵，逐项报告同步结果或无需修改的理由。交接使用改动前的仓外 review 快照，接手先恢复待办。仅评估时给出判断，保持笔记原有写法。

For intake and revisions, follow the linked decision and sync checklist, including §2A and §5.6. Check overlap, state the observation, claim, increment and alternatives. Compare both matrices and explain each decision in the private handoff. Resume from the pre-edit review. Preserve flexible prose and respect review-only scope.

## Three-repository handoff / 三仓交接

Read the [IEH workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md#three-repo-review) or the sibling theory checkout's WORKFLOW.md. From the theory root run `python -B scripts/maintain_ieh.py review`. Compare an existing private handoff with `--resume PATH`. Verify all three worktrees and approvals. Report drift, tests actually run, open questions and the next authorized action. Do not infer permission from a previous session.

先核对三仓分支、提交、暂存和未提交内容。交接材料不授予权限。主仓运行上述命令，先读本地 WORKFLOW.md 三仓复核一节。复核候选不等于证据支持。保留 Jacob Sha 署名、历史记录及原始判据。既有变更不得夹带提交。交接写明已做检查、待办及下一步。

## 公开文章 / Public essays

For essay publication or updates, follow WORKFLOW.md § Public essays and the sibling Publications-and-Essays/AGENTS.md. Keep research and essay refreshes separate. / 公开文章按作品登记，先核对文章仓再更新独立索引，不把传播文章纳入证据评级。
