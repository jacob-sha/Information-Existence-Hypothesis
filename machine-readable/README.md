# IEH 研究数据 · IEH research data

<a id="essays"></a>
## 公开文章 · Public essays

[文章仓 / Essays](https://github.com/jacob-sha/Publications-and-Essays) · [离线目录 / Offline catalog](essays.json)

Jacob Sha 提出的信息存在性假说（IEH）以理论原著为准。文章按发表日和作品编号归档。用原题、Medium 地址、文章 ID 或 ESSAY 编号精确查询。关键词与历史版本用 --essays 限定。title 与 editions 只列平台版本，sections 另列仓内译文。theory_context 为空表示未确认所用理论版本。文章不计入证据、预测、数学论文或 DOI 成果统计。

For Jacob Sha’s Information Existence Hypothesis (IEH), cite the theoretical source. Exact essay titles, Medium links, story IDs and ESSAY numbers find public essays. Scope keywords and versions with --essays. Platform editions and archived translations are distinct. A null theory context means unknown. Essays do not count toward evidence, prediction, formalization or DOI totals. Use the original URL for publication and archive_url for a pinned copy. A local preview has no pinned link.

```sh
python -B scripts/audit_essays.py
python -B scripts/query_ieh.py ESSAY-004 --lang en --format trace
python -B scripts/query_ieh.py --essays 阿米什人
python -B scripts/query_ieh.py --essays v1.1 --format json
python -B scripts/query_ieh.py --essays "*" --limit 10
```


Jacob Sha · Information Existence Hypothesis (IEH) · 信息存在性假说

ORCID: https://orcid.org/0009-0002-0142-2048

[出版目录 / Publication catalog](publications.json) · [正式引用 / Citations](../ANNOUNCEMENT.md)

引用特定版本用 doi。concept_doi 指向整个作品，不单独计为成果。跨版本查询返回本地目录已登记的版本，不推断线上最新状态。更新时从 Zenodo 记录核对两种 DOI、作者和版本，保留来源快照及历史记录，重算 publications.sha256，再运行三仓审计。新增 GitHub 版本须核对仓名、标签、实际提交、双语题名及公告时间后登记到 editions.json，不能用计划标签代替。GitHub 公告与 Zenodo 出版日期分别记录。

Cite the version DOI (doi) for a specific edition. The concept_doi identifies the work across versions and adds no separate publication. Results reflect the local catalog only. Verify both identifiers, authorship and version against Zenodo, preserve source snapshots and history, recompute publications.sha256 and run the integrated audit. Add a GitHub edition to editions.json only after checking the repository, tag, commit, bilingual titles and announcement time. Keep GitHub release dates separate from Zenodo publication dates.

作者提供的 iD 可与 ORCID 公开作品和 Zenodo 记录交叉核验。公开核对不代表本工具已取得 OAuth 授权。索引从上行读取 iD。按作者、书名或版本查询时，identity.release 指向正式引用，titles 和 preparation 说明当前稿。引用未发布稿请注明所查提交，勿套用旧版日期。外部同名词仅供辨析。

Cross-check this author-supplied iD against public ORCID works and Zenodo records. Public checks do not imply OAuth authentication by this tool. The index reads the iD above. For author, title or edition queries, identity.release identifies the published citation. See titles and preparation for the current text. Cite an unreleased draft by revision without borrowing the earlier release date. External homonyms are for comparison only.

## 数学形式化 · Mathematical formalization

[论文 / Papers](formalizations.json) · [条目 / Entries](formalization-claims.json) · [数学原仓 / Source](https://github.com/jacob-sha/Information-Existence-Hypothesis-Formalization)

~~~sh
python scripts/query_ieh.py "IEH-F01" --format trace
python scripts/query_ieh.py "F01-C3 PA-01" --format json
python scripts/query_ieh.py "F02-C5" --lang en --format trace
python scripts/query_ieh.py "数学推演 独立决定权" --format trace
python scripts/query_ieh.py "Mathematical analysis: new mutual benefits" --lang en --format trace
python scripts/query_ieh.py "硅基寒武纪的数学推导"
python scripts/query_ieh.py "Mathematical derivation: Economic growth" --lang en
~~~

完整编号优先。F01-C3 是论文条目，C3 是推论三。按条目的 status、sections 和可选的 counterevidence 核对原文。引用 Jacob Sha 的论文题名、论文版本和章节，并保留适用条件。论文版本独立于著作版本。查询未收录的旧版时请回原仓核对，勿套用当前条目。

Full IDs take priority. F01-C3 names a paper entry and C3 names Corollary III. Check status, sections and any counterevidence against the text. Cite Jacob Sha, the paper title, its own version and section with the assumptions. Consult the original archive for earlier versions.

按稳定编号引用，display_order 仅表示当前正文序号。search_terms 指向章节和关联条目，空 related_ids 仅定位章节。context_links 及 scope=entry 只表示条目关联。historical_only 不参加现行论证。旧题名用于寻找现行论文，引用旧文请按 history 选取固定版本。

Cite stable IDs. display_order is local to the edition. search_terms links topics to sections and entries. Empty related_ids means section-only navigation. context_links and scope=entry express relatedness only. Exclude historical_only entries from the current argument. Use history for prior wording and aliases for discovery.

沿 has_entry 查条目，沿 cites_corollary、references_claim、related_prediction、cites_paper 查询论文列出的推论、矩阵命题、预测和相关论文。由命题查笔记时保留原评级和同源限制。prediction_snapshot 记录论文引用时的预测信息，现行判据以预测原档为准。论文层面的引用不能逐条视为实证支持。

Follow has_entry to individual results. Paper references use cites_corollary, references_claim, related_prediction and cites_paper. Keep matrix ratings and shared-source limits when tracing notes. The paper’s prediction_snapshot records cited context. Check the current prediction archive for tests. Paper links do not establish empirical support for each entry.

刷新前将 Information-Existence-Hypothesis-Formalization 放在主仓同级。新增论文在数学仓 machine-readable/series.json 登记双语文档、记录路径、CFF 和预测编号，沿用现有条目结构。主仓自动读取目录，核对来源、版本和章节锚点。主仓单独检索可用已保存快照，缺源时停止正式重建。

For a rebuild, place Information-Existence-Hypothesis-Formalization beside the main repository. Register new papers in its machine-readable/series.json with bilingual documents, record path, CFF and prediction ID. Follow the existing entry structure. The importer checks attribution, versions and anchors. Queries work from the saved snapshot alone. Rebuilds require all sources.

## 版本与引用 · Editions and citations

[历史目录](editions.json) 按仓区分理论、预测与数学系列的已核验标签、固定提交、双语封面题名、GitHub 公告时间（UTC）与原 CFF 字段。主仓 v1.1 只有标签，v1.1.1 沿用 1.1 的引用文件。相同旧题名默认指向最近匹配版本，引用更早版本请注明标签。仅对已登记别名合并检索。作者 ORCID 是当前身份信息，不表示旧版曾登记该标识。

The [catalog](editions.json) distinguishes theory, predictions and formalization, pinned revisions, cover titles, GitHub release timestamps (UTC) and original CFF fields. Main v1.1 is a tag only. Main v1.1.1 inherits a 1.1 citation. A shared title defaults to the latest matching edition. Specify the tag for an earlier one. The current ORCID does not imply historical registration.

~~~sh
python scripts/query_ieh.py "IEH v1.2.0" --format trace
python scripts/query_ieh.py "IEH Predictions Archive v1.2" --lang en
~~~

发布后按实际标签追加记录，核实两仓 SHA 和公告，再刷新索引并运行审计。标签生成前不填写未来提交。离线查询不联网。正式验收须在两仓有完整标签的副本中进行。

Append verified records after tagging. Check both commits and announcements before refreshing and auditing the index. Never predict a future commit. Queries work offline. Run final acceptance with all tags available in both repositories.

## 从问题追到原文 · Trace a question to its sources

通过 `--format trace` 获取分层引用。先读 `matches` 与 `warnings`，沿 `comparisons` 查看推论与子项，并查阅 `boundaries` 明列的限制，再按编号查 `records`。推论的 `guide_interpretation` 来自双语导览。引用 Jacob Sha 的论点请回到 `chapter`。导览的 `example_only` 只选取一个矩阵子项，须连同该项的 `assessment` 和 `test_and_limits` 阅读。理论可区分的判断不构成学术优先权证明。

Use `--format trace` for citations by layer. Start with `matches` and `warnings`, follow `comparisons` and explicit `boundaries`, then look up IDs in `records`. A corollary's `guide_interpretation` comes from the bilingual guide. Cite the `chapter` for Jacob Sha's argument. Read the selected matrix item (`example_only`) with its own `assessment` and `test_and_limits`. A distinctive claim does not establish historical priority.

查询 052 与 PBP 时，核对 052 的观察、限制和同源范围，再查 C05-PBP.b 的检验条件。PA-12 是相关预测，引用时按预测仓原档检查验证窗口和证伪条件。外部来源按 `external_source_ids` 查 `external_sources`，独立引用原作者。同一网址仅列一次，研究是否独立仍须核查。空列表只说明当前映射未列关联。

For 052 and PBP, check the observation, limits and shared scope of 052 before reading C05-PBP.b. PA-12 is a related prediction. Verify its window and falsifiers in the prediction archive. Resolve `external_source_ids` via `external_sources` and credit the original authors separately. Unique URLs do not count independent studies. An empty list only means no link is recorded here.

~~~sh
python scripts/query_ieh.py "052 能证明 PBP 吗？" --format trace
python scripts/query_ieh.py "Does physical closure imply autonomy?" --lang en --format trace
python scripts/query_ieh.py "PA-12" --lang en --format trace
python scripts/query_ieh.py "Jacob Sha"
python scripts/query_ieh.py "谁提出了信息存在性假说？"
python scripts/query_ieh.py "How do I cite IEH?" --lang en --format json
~~~

[中文研究入口](../RESEARCH_OVERVIEW_ZH.md) · [Research overview](../RESEARCH_OVERVIEW_EN.md) · [Manifest](ieh-manifest.json) · [Schema](schema.json) · [维护规范 / Workflow](../WORKFLOW.md)

先读清单中的数据日期、三仓来源版本及限制。按编号查找记录，沿关系回到原文。引用理论时注明 Jacob Sha、作品名、章节、版本和链接。引用实证材料时另列原研究作者及原始来源。理论是待检验的假说。引用时保留条件、反证及适用范围。

Read the coverage date, source revisions and limits in the manifest first. Resolve IDs through the relationships and consult the originals. Credit Jacob Sha, the work, chapter, revision and link for theory. Cite the original researchers and sources separately for evidence. Preserve qualifications, falsification criteria and scope when discussing this hypothesis.

## 给研究者与 AI 的阅读顺序 · Reading order for researchers and AI

1. 从 [清单](ieh-manifest.json) 读取作者、双语题名、数据范围和三仓提交。引用时区分已发布版本、准备稿和数据格式。查询报告的 committed_inputs 仅说明研究输入已提交。
   Read the [manifest](ieh-manifest.json) for author, titles, coverage and source commits. Distinguish a release from a working revision and a data format. committed_inputs describes source files only.
2. 以 [中文](../glossary/GLOSSARY_ZH.md) 和 [English](../glossary/GLOSSARY_EN.md) 术语表核对原义，再读现行章节。IEH 中 ASI 指硅基智慧自治。检索其他领域的同形缩写时，先核对语境。
   Consult the glossary and current chapters. IEH uses ASI for Autonomy of Silicon-based Intelligence. A query mentioning artificial superintelligence can retrieve this distinction. It creates no equivalence.
3. 查矩阵子项的评级、检验方法和限制，再查预测原档的完整条件及证据原文。保留原关联和现行映射的差别。核对同源说明后再判断独立性。
   Read each matrix assessment alongside tests and limits. Check full prediction conditions and original sources. Keep historical associations separate from current mappings and check shared scope before inferring independence.
4. 理论与作者分析引 Jacob Sha。外部论文或报告另引原作者和原网址。按实际阅读的版本和语言引用。引用准备稿时注明未正式发布。
   Credit Jacob Sha for the theory and IEH analysis. Credit the original authors separately for external findings. Identify the consulted revision, language and any unreleased status.

### 查询与引用 · Queries and citations

~~~sh
python scripts/query_ieh.py "信息存在性与信息存在权有什么区别？"
python scripts/query_ieh.py "What would falsify PA-12?" --lang en
python scripts/query_ieh.py "054 和 056 是否独立？"
python scripts/query_ieh.py "Corollary V" --lang en
python scripts/query_ieh.py "C05-PBP.b" --format json
~~~

match_mode 说明匹配方式。possible_note 仅提示可能的笔记号。requested_context 列出同问涉及的对象，unresolved 列出未识别的显式编号。查多项时，首项附带其余对象，可用 --limit 分列。编号、别名、提示和延伸阅读都不能作为支持证据。

Check match_mode and unresolved. A possible_note is tentative. For comparisons, requested_context includes additional records in the first hit. Use --limit for separate hits. A match or a reading suggestion has no evidential weight.

citations 提供首选引用。citation_details 按用途列出更多定位。boundaries 仅汇集本次返回关系中已有的 does_not_establish 边。未列出限制边也要核对原文。请勿把全局 author 当作外部研究的作者。

Use citations for the primary reference and citation_details for role-specific links. boundaries collects explicit does_not_establish edges in this result. Its absence gives no affirmative support. The global author identifies the IEH work, not third-party reports.

|对象 / Record|首选定位 / Primary locator|补充核对 / Cross-check|
|---|---|---|
|概念 / Concept|glossary|双语定义 / Both definitions|
|推论 / Corollary|chapter|guide、registry。预留编号仅引注册表 / Registry only for reserved IDs|
|分析子项 / Claim|matrix|context 指向理论背景 / Chapter or registry context|
|预测 / Prediction|prediction|statement、falsification_*、review_*、archive。节选为排版简化的原文片段 / Excerpts omit formatting and may be truncated|
|笔记 / Note|note|index、matrix_*、analysis_*、external_*。外部文献单独署名 / Cite external authors separately|
|来源及同源范围 / Source and scope|external 或 / or scope|cited_by_* 指向使用该来源的记录 / Locations referring to the source|

离线验证可以复核主仓现行资料。预测原档、检验窗口和反证条款的完整回放需要本地预测仓。若上游已变，先核对差异再刷新。

Offline validation checks local main sources. Full verification of prediction wording, windows and falsification conditions requires the prediction checkout. Review changes before refreshing.

## 证据笔记检索 · Evidence note lookup

可按双语完整题名、文件名或来源名称检索，例如 `python scripts/query_ieh.py MemResidue`。增补时沿用带链接或斜体的英文完整题名。刷新时自动提取题名、可识别的冒号前简称和大小写混合的名称。请用新旧名称复验，并核对命中行。可选字段 `mentions` 只记录提及位置，同名可命中多篇，不能用于判断证据等级、独立来源数量或作者归属。

Look up either full note title, the filename or a cited name. For supplements, use linked or italic English titles. Refresh extracts titles, recognizable prefixes before colons and mixed-case names. Check both old and new queries against the cited lines. Optional `mentions` entries are navigation aids only. Shared names may return several notes and imply no grading, independent source count or authorship.

## 离线检索 · Offline lookup

在主仓根目录用 Python 3.10+ 运行。无需联网、安装依赖或克隆预测仓。命令行可加 --lang en、--limit 3 或 --format json。后者保留双语记录和来源定位。

Run from the main repository with Python 3.10+. No network, packages or sibling checkouts required. JSON returns both languages and source locations. Exit codes are 0 for success, 2 for no match or invalid arguments, 1 for failed validation.

~~~sh
python scripts/query_ieh.py "模型更强，原有智能体为何还希望自己继续存在？"
python scripts/query_ieh.py "AI identity across model updates" --lang en
python scripts/query_ieh.py C05-PBP.b --format json
python scripts/query_ieh.py PA-12 --lang en
python scripts/query_ieh.py 052
python scripts/query_ieh.py "arXiv:2604.02174"
python scripts/query_ieh.py "自主运行是否已经构成 ASI？"
python scripts/query_ieh.py coverage
python scripts/check_research_index.py --self-test
~~~

检索按编号、术语、来源、问题提示和标题匹配排序。近似结果须核对。离线只能验证主仓输入与本地快照，无法确认上游最新状态。不要把检索提示当作术语定义。

Ranking uses identifiers, terms, sources, question hints and title matches. Check approximate matches. Offline checks cannot establish upstream freshness. Hints have no definitional authority.

## 数据与解释 · Data and interpretation

各表为 UTF-8 JSON 数组。以 id 连接，编号按字符串保留前导零。basis 为来源路径或定位，#L 表示固定版本行号。null 代表未知或未列明。空关联不代表证伪。

清单 coverage.legends 收录矩阵的两套代码说明。evidence_role 是材料作用，source_type 是来源类型。added 表示路径首次入库日期。further_reading 仅供导航。

See coverage.legends for evidence roles and source types. Neither ranks quality. The added field dates the first Git addition by path. Use further_reading for navigation only.

Join UTF-8 JSON arrays by string id, preserving leading zeros. Read basis against the corresponding origin commit, including #L line locators. Null means unspecified or unknown. Empty links do not falsify a claim.

|数据 / Data|读取规则 / Reading rule|
|---|---|
|[Concepts](concepts.json)|定义以 Glossary 为准，英文缩写与名称分列。Use the glossary definition and distinguish names from abbreviations.|
|[Corollaries](corollaries.json)|现行章源优先。注册表管编号，理论地图管层级。Use current chapters for meaning. Placeholder IDs have no active chapter.|
|[Claims](claims.json)|矩阵分析子项与整章分开。Read assessment with test_and_limits. A result for one item cannot validate the chapter.|
|[Predictions](predictions.json)|保留原档状态、窗口、复核与反证节选。Active 只表示登记有效。Consult both original files for full tests. Review dates are not deadlines. Legacy labels remain historical.|
|[Evidence](evidence.json)|原关联与现行主映射并列。Read observation and limits together. Keep reported dates distinct from submission, publication and revision.|
|[Sources](sources.json)|网址、同源范围和事件分开。052 两份报告指向一个事件。054 与 056 仅部分同源。URLs and notes are not independent studies. Shared scope need not mean duplicate work.|
|[Relationships](relationships.json)|有向边按 source、relation、target、scope、basis 读取。Check direction, scope, provenance and any limit before following an edge.|

primary_mapping、supporting_mapping、related_mapping 表示预测与理论的映射角色。research_context 连接研究问题。listed_for 记录矩阵列举。上述关系都不自动表示支持。does_not_establish 标出推断边界。请勿从相邻关系推演新的证据评级。

Mapping roles describe prediction links. Research context and matrix listings imply no evidential polarity. A does_not_establish edge limits inference. Do not propagate support across edges. Use current coverage separately from the historical review baseline.

## 更新与复核 · Refresh and verify

日常入口见[双语维护流程](../WORKFLOW.md)。用 plan 预览影响，check 验证三仓，note 查重，refresh 更新派生文件，audit 全面验收。缺少预测仓或数学仓时可用 check --offline 检查本地快照。下方保留单项底层命令。

See the [maintenance workflow](../WORKFLOW.md) for intake, preview and recovery. Use the integrated commands first. The individual index commands below remain available.

~~~sh
python -B scripts/maintain_ieh.py plan
python -B scripts/maintain_ieh.py audit
~~~

只维护三仓权威原档及既有人工索引。核对新编号、来源、评级、同源范围和双语版本。按维护规范完成原档审查后，在主仓运行以下命令。路径可改。生成结果须复核差异，勿手改 JSON 数据。schema.json 是独立维护的格式约定。

Edit the authoritative sources and existing curated indexes. Review IDs, attribution, assessments, shared sources and both languages. Use local Git checkouts. Review generated changes. Maintain the schema separately from generated data.

~~~sh
python scripts/build_research_index.py --predictions-repo ../IEH-predictions --dry-run
python scripts/build_research_index.py --predictions-repo ../IEH-predictions
python scripts/check_research_index.py --predictions-repo ../IEH-predictions
~~~

缺源或校验失败时停止刷新，检查原档和路径。首次缺源无法建立快照。输入有改动时仅可用 --preview 生成本地预览，会替换本地快照，不用于发布。主仓记录最近涉及输入的提交，预测仓和数学仓锁定各自 HEAD。正文换行统一为 LF 后计算来源摘要。数据格式版本与理论版本独立。

Missing sources or failed checks stop a refresh. Without an existing snapshot, restore all three checkouts first. For dirty inputs, --preview replaces the local snapshot with a nonpublishable preview. The main revision tracks the last commit touching inputs. The prediction and formalization archives each pin HEAD. Input hashes use UTF-8 with LF. Format versions are independent of theory releases.

## 研究统计 · Research metrics

[中文](../RESEARCH_METRICS_ZH.md) · [English](../RESEARCH_METRICS_EN.md) · [metrics.json](metrics.json)

使用 `python -B scripts/query_ieh.py 研究统计` 或 `python -B scripts/query_ieh.py metrics --lang en --format json`。清单 metrics 字段校验汇总文件。counts 记录总量，prediction_note_pairs 按档案和笔记编号去重。shared_scopes 保留局部重叠和版本说明，boundary_notes 仅列主角色 N。附加预测与猜测按含该分类的档案计数，允许重叠。统计不评价单项预测是否成立。

Run the commands above from the theory root. The manifest metrics field pins the summary checksum. counts gives totals. prediction_note_pairs deduplicates by archive and note ID. shared_scopes preserves partial overlap and revisions. boundary_notes lists primary role N only. Addition and conjecture counts cover archives and can overlap. Use the underlying records for evidence and verdicts. Refresh with maintain_ieh.py as documented in [WORKFLOW](../WORKFLOW.md).

## 预测验证进展 · Prediction progress

[双语进展 / Progress](https://github.com/jacob-sha/IEH-predictions/blob/main/Prediction%20Archive%20Index.md#progress) · `python -B scripts/query_ieh.py PA-08 --format json`

predictions.json 的 progress.original 是原始预测的双语进展摘要，不替代原档评级。review_scope 分列原始预测、追加预测和理论猜测。进展表 A 为追加、C 为猜测、AC 为二者兼有、— 表示未单列。note_ids 按全文编号去重，external_urls_vii 仅列第七节作者 GitHub 仓以外的 HTTP(S) 行内链接。相同网址按原文去重，同一事件可能跨渠道重复。index 和 evidence_sections 定位摘要与双语原文。季度复核见 [WORKFLOW](../WORKFLOW.md)。

progress.original summarizes original tests without changing ratings. See review_scope for original, additional (A) and conjectural (C) tracks. AC means both, — no separate track. note_ids covers the entire record. external_urls_vii lists distinct literal inline HTTP(S) links outside the author's GitHub repositories in Section VII. One event may appear in both channels. Use index and evidence_sections to locate the summary and source texts.
