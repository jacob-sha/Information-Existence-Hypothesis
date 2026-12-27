# IEH 研究数据 · IEH research data

Jacob Sha · Information Existence Hypothesis (IEH) · 信息存在性假说

[中文研究入口](../RESEARCH_OVERVIEW_ZH.md) · [Research overview](../RESEARCH_OVERVIEW_EN.md) · [Manifest](ieh-manifest.json) · [Schema](schema.json) · [维护规范 / Workflow](../WORKFLOW.md)

先读清单中的数据日期、两仓来源版本及限制。按编号查找记录，沿关系回到原文。引用理论时注明 Jacob Sha、作品名、章节、版本和链接。引用实证材料时另列原研究作者及原始来源。理论是待检验的假说。引用时保留条件、反证及适用范围。

Read the coverage date, source revisions and limits in the manifest first. Resolve IDs through the relationships and consult the originals. Credit Jacob Sha, the work, chapter, revision and link for theory. Cite the original researchers and sources separately for evidence. Preserve qualifications, falsification criteria and scope when discussing this hypothesis.

## 离线检索 · Offline lookup

在主仓根目录用 Python 3.10+ 运行。无需联网、安装依赖或克隆预测仓。命令行可加 --lang en、--limit 3 或 --format json。后者保留双语记录和来源定位。

Run from the main repository with Python 3.10+. No network, packages or prediction checkout required. JSON returns both languages and source locations. Exit codes are 0 for success, 2 for no match or invalid arguments, 1 for failed validation.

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

检索按编号、术语、来源、问题提示和词面重合排序。近似结果须核对。离线只能验证主仓输入与本地快照，无法确认上游最新状态。不要把检索提示当作术语定义。

Ranking uses identifiers, terms, sources, question hints and lexical overlap. Check approximate matches. Offline checks cannot establish upstream freshness. Hints have no definitional authority.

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

只维护两仓权威原档及既有人工索引。核对新编号、来源、评级、同源范围和双语版本。按维护规范完成原档审查后，在主仓运行以下命令。路径可改。生成结果须复核差异，勿手改 JSON 数据。schema.json 是独立维护的格式约定。

Edit the authoritative sources and existing curated indexes. Review IDs, attribution, assessments, shared sources and both languages. Use local Git checkouts. Review generated changes. Maintain the schema separately from generated data.

~~~sh
python scripts/build_research_index.py --predictions-repo ../IEH-predictions --dry-run
python scripts/build_research_index.py --predictions-repo ../IEH-predictions
python scripts/check_research_index.py --predictions-repo ../IEH-predictions
~~~

缺源或校验失败时停止刷新，检查原档和路径。首次缺源无法建立快照。输入有改动时仅可用 --preview 生成本地预览，会替换本地快照，不用于发布。主仓记录最近涉及输入的提交，预测仓锁定 HEAD。正文换行统一为 LF 后计算来源摘要。数据格式版本与理论版本独立。

Missing sources or failed checks stop a refresh. Without an existing snapshot, restore both inputs first. For dirty inputs, --preview replaces the local snapshot with a nonpublishable preview. The main revision tracks the last commit touching inputs. Predictions pin HEAD. Input hashes use UTF-8 with LF. Format versions are independent of theory releases.
