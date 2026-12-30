"""Derived counts only. Never infer a verdict or the number of independent studies."""
from collections import Counter
import json
from build_research_index import require, encode, digest, LANG
from research_review import links

VIEWS = {l: "RESEARCH_METRICS_"+l.upper()+".md" for l in LANG}
# Classification uses the complete approved pair. New labels require explicit review.
LABELS = {
    "经验 · 有限": "Empirical · limited",
    "机制 · 仅前提": "Mechanism · prerequisite only",
    "机制 · 证据不足": "Mechanism · insufficient",
    "条件 · 未确证": "Conditional · unconfirmed",
    "预测 · 不足": "Prediction · insufficient",
    "定义 · 不评级": "Definition · ungraded",
    "规范 · 不评级": "Normative · ungraded",
    "占位 · 待定义": "Placeholder · pending definition",
}
ROLES = {"M": ("机制","Mechanism"), "I": ("间接","Indirect"), "B": ("行为","Behaviour"),
         "N": ("反向或边界","Counterevidence or boundary"), "F": ("框架或理论参照","Framework or theory")}
SOURCES = {"A": ("期刊或会议摘要","Journal or conference abstract"), "P": ("作者稿或形式接口","Author manuscript or formal interface"),
           "R": ("一手报告、声明或档案","Primary report, statement or archive"),
           "X": ("同一事件的外部调查","External investigation of the same event"),
           "T": ("理论参照或综合","Theory or synthesis")}


def pairs(data, archive):
    by_lang = []
    for lang in LANG:
        subset = {r["files"][lang]:archive[r["files"][lang]] for r in data["predictions"]}
        by_lang.append(sorted([pa,note] for note,rows in links(data,subset).items() for pa in rows))
    require(by_lang[0]==by_lang[1], "Bilingual prediction-note references differ")
    return by_lang[0]


def compute(data, manifest, direct):
    def keyed(name):
        rows = data[name]
        out = {r["id"]:r for r in rows}
        require(len(out)==len(rows),"Duplicate metric ID "+name)
        return out
    claims,notes,pa = map(keyed, ("claims","evidence","predictions"))
    registry, papers, sources = map(keyed, ("corollaries","formalizations","sources"))
    cov = manifest["coverage"]
    require(cov["current"]==dict(claims=len(claims),evidence=len(notes),predictions=len(pa)), "Metric coverage drift")
    edges = [(k,n) for k,r in claims.items() for n in r["notes"]]
    reverse = [(k,n) for n,r in notes.items() for k in r["claims"]]
    require(sorted(edges)==sorted(reverse) and len(edges)==len(set(edges))==cov["note_links"]
            and all(k in claims and n in notes for k,n in edges),"Inconsistent claim-note links")
    require(direct==sorted([k,n] for k,n in set(map(tuple,direct))) and
            all(k in pa and n in notes for k,n in direct),"Duplicate or unknown prediction-note link")
    for k,row in pa.items():
        require(row["progress"]["note_ids"]==sorted(n for pid,n in direct if pid==k),"Progress note mismatch "+k)
    levels = Counter()
    testable = []
    for k,row in claims.items():
        label = row["assessment"]["zh"]
        require(LABELS.get(label)==row["assessment"]["en"] and label in LABELS,"Review assessment "+k)
        levels[label]+=1
        if LABELS[label].split(" · ")[0] in {"Empirical","Mechanism","Conditional","Prediction"}:
            testable.append(k)
    scopes = [r for r in sources.values() if r["kind"] in ("event","shared_scope")]
    for row in scopes:
        require(set(row["notes"])=={n for n,r in notes.items() if row["id"] in r["groups"]}
                and len(set(row["notes"]))==len(row["notes"])>0,"Shared scope "+row["id"])
    require({g for r in notes.values() for g in r["groups"]}=={r["id"] for r in scopes},"Missing shared scope")
    roles = Counter(r["evidence_role"] for r in notes.values())
    types = Counter(r["source_type"] for r in notes.values())
    require(set(roles)<=ROLES.keys() and all(set(t.split(" + "))<=SOURCES.keys() for t in types),"Review evidence codes")
    require(all(r["kind"] in ("reference","shared_scope","event") for r in sources.values()),"Review source kinds")
    covered = {k for k,n in edges}
    codes = Counter(r["registry_status"] for r in registry.values())
    require(set(codes)<={"Active","Placeholder"},"Review registry status")
    parents = ["concept:IEH",*sorted(registry)]
    require(all(r["parent"] in parents for r in claims.values()),"Unknown theory parent")
    def scoped(k):
        return [pid for pid,r in pa.items() if r.get("review_scope",{}).get("en",{}).get(k)]
    external = [(k,url) for k,row in pa.items() for url in row["progress"]["external_urls_vii"]]
    return dict(author=manifest["author"],orcid=manifest["identity"]["orcid"],status=manifest["status"],
        evidence_through=cov["coverage_through"], latest_prediction_revision=max(r["updated"] for r in pa.values()),
        historical=cov["historical"], origins={k:dict(commit=v["commit"],dirty=v["dirty"]) for k,v in manifest["origins"].items()},
        counts=dict(**cov["current"],active_corollaries=codes["Active"],placeholder_corollaries=codes["Placeholder"],
                    claims_with_notes=len(covered),testable=len(testable),testable_with_notes=len(covered.intersection(testable)),
                    claim_note_pairs=len(edges),prediction_note_pairs=len(direct),notes_cited_by_predictions=len({n for _,n in direct}),
                    external_url_pairs_vii=len(external),distinct_external_urls_vii=len({url for _,url in external}),
                    references=sum(r["kind"]=="reference" for r in sources.values()),scope_records=len(scopes),
                    papers=len(papers),formal_entries=sum(len(r["entries"]) for r in papers.values())),
        assessments=[dict(zh=k,en=LABELS[k],count=v) for k,v in sorted(levels.items())],
        coverage_by_parent={p:dict(total=len(ids),with_notes=len(covered.intersection(ids))) for p in parents
                            if (ids:=[k for k,r in claims.items() if r["parent"]==p])},
        evidence_roles=dict(roles),source_types=dict(types),shared_scopes=scopes,
        boundary_notes=[n for n,r in notes.items() if r["evidence_role"]=="N"],
        archive_evidence_status=dict(Counter(r["evidence_status"] or "unspecified" for r in pa.values())),
        archives_with_additions=scoped("additional"),archives_with_conjectures=scoped("conjecture"),
        prediction_note_pairs=direct,
        limits={"zh":"按档案及唯一编号对计数。引用不等于验证，同源记录不可直接相减。未统计外部直接观察、独立研究总数或预测命中率。",
                "en":"Counts cover archives and distinct ID pairs. Citations do not establish validation. Do not subtract scope records. Direct external observations, independent study totals and hit rates are not counted."})


def render(x,data,lang):
    zh = lang=="zh"
    def t(c,e):return c if zh else e
    def table(head,rows):
        return "\n".join("| "+" | ".join(map(str,r))+" |" for r in [head,["---"]*len(head),*rows])
    c=x["counts"]
    matrix="IEH_EVIDENCE_MATRIX_"+lang.upper()+".md"
    notes={r["id"]:r for r in data["evidence"]}
    def link(n):return f'[{n}]({notes[n]["file"]})'
    def archive(k):return f'[{k}]({matrix}#review-{k.lower()})'
    def title(code,ref):
        return " + ".join(k+" "+ref[k][0 if zh else 1] for k in code.split(" + "))
    def heading(c,e):return "## "+t(c,e)
    def two(rows):return table([t("项目","Measure"),t("数量","Count")],rows)
    out=[t("# IEH 研究统计","# IEH research metrics"),
         f'Jacob Sha · [ORCID]({x["orcid"]}) · '+t("[English](RESEARCH_METRICS_EN.md)","[中文](RESEARCH_METRICS_ZH.md)")+
         f' · [{t("实证矩阵","Matrix")}]({matrix}) · [JSON](machine-readable/metrics.json)',
         t("证据材料截至 ","Evidence through ")+x["evidence_through"]+t(" · 最新预测修订 "," · Latest prediction revision ")+x["latest_prediction_revision"]+
         t(" · 第五轮基线 "," · Fifth review ")+x["historical"]["date"],
         t("仅供本地预览。","Local preview only.")+x["limits"][lang] if x["status"]=="local_preview" else x["limits"][lang],
         heading("研究范围","Research scope"),
         two([(t(a,b),c[k]) for k,a,b in [
             ("active_corollaries","正式推论","Active corollaries"),("claims","分析子项（含占位）","Analytical items including placeholders"),
             ("evidence","双语证据笔记","Bilingual notes"),("references","参考来源记录","Reference records"),
             ("predictions","双语预测档案","Bilingual prediction archives"),("papers","数学形式化论文","Formalization papers"),
             ("formal_entries","形式化条目","Formal entries")]]),
         t("形式化是条件推导，不增加实证权重。","Formalization is conditional reasoning and adds no empirical weight."),
         heading("命题评价与材料覆盖","Assessments and note coverage"),
         two([(a[lang],a["count"]) for a in x["assessments"]]),
         t(f'{c["claims"]} 项中有 {c["claims_with_notes"]} 项关联笔记。排除定义、规范及占位后，{c["testable"]} 项中有 {c["testable_with_notes"]} 项关联笔记。共 {c["claim_note_pairs"]} 组子项与笔记关联。',
           f'{c["claims_with_notes"]} of {c["claims"]} items link to notes. Excluding definitions, normative items and placeholders leaves {c["testable_with_notes"]} linked items out of {c["testable"]}. There are {c["claim_note_pairs"]} item–note pairs.'),
         table([t("理论部分","Parent"),t("子项","Items"),t("关联笔记的子项","Items with notes")],[(k.replace("concept:",""),a["total"],a["with_notes"]) for k,a in sorted(x["coverage_by_parent"].items(),key=lambda item:(item[0]!="concept:IEH",item[0]))]),
         heading("证据角色与来源类型","Evidence roles and source types"),
         t("分别按每篇笔记的角色与来源统计。复合来源只计一次。代码不表示质量高低。","Each breakdown counts each note once, including combined source types. Codes do not rank quality."),
         two([(title(k,ROLES),v) for k,v in sorted(x["evidence_roles"].items())]),
         two([(title(k,SOURCES),v) for k,v in sorted(x["source_types"].items())]),
         heading("反向证据与适用边界","Counterevidence and limits"),
         t("仅列主角色为 N 的笔记。其他笔记也可能含反向结果。边界材料不等于整项证伪。","Only notes coded N are listed. Other notes can contain adverse findings. A boundary does not falsify an entire prediction."),
         "\n".join(f'- {link(n)} · {notes[n]["title"][lang]}' for n in x["boundary_notes"]),
         heading("同源及版本关系","Shared sources and versions")+f' ({c["scope_records"]})',
         "\n".join('- '+" / ".join(map(link,r["notes"]))+" · "+r["description"][lang] for r in x["shared_scopes"]),
         heading("预测档案","Prediction archives"),
         t(f'第七节共 {c["external_url_pairs_vii"]} 组档案与外部网址关联，跨档案按网址原文去重后有 {c["distinct_external_urls_vii"]} 个。仅计外部行内链接，排除作者 GitHub 仓。可能与笔记同源，不能合计为独立观察。',
           f'Section VII contains {c["external_url_pairs_vii"]} archive–URL pairs and {c["distinct_external_urls_vii"]} distinct literal URLs across archives. Only external inline links outside the author’s GitHub repositories count. These may overlap with notes. Do not sum them as independent observations.'),
         t(f'{c["notes_cited_by_predictions"]} 篇笔记与预测形成 {c["prediction_note_pairs"]} 组直接引用。双语、重复引用均按同一对编号计一次。没有笔记链接的档案仍可能记录外部案例。',
           f'{c["notes_cited_by_predictions"]} notes form {c["prediction_note_pairs"]} direct pairs. Repeated and bilingual citations count once per pair. Archives without note links can still document external cases.'),
         two([(({"unspecified":"未单列","unverified":"尚未验证","Early Signals Detected":"发现早期信号","Mechanism Partially Validated":"机制部分得到验证"}.get(k,k) if zh else k),v) for k,v in sorted(x["archive_evidence_status"].items())]),
         t("按核对表分别列出含新增预测及理论猜测的档案。两类可重叠，均不追溯计入原始预测。","The review lists archives containing additions and conjectures separately. Categories can overlap. Neither is credited retrospectively to original tests.")]
    for field,label in [("archives_with_additions",t("新增预测","Additional predictions")),("archives_with_conjectures",t("理论猜测","Conjectures"))]:
        out.append(f'**{label} ({len(x[field])})** · '+" · ".join(map(archive,x[field])))
    out.append(t("由三仓快照自动生成。请通过[维护流程](WORKFLOW.md)更新。","Generated from three repository snapshots. Use the [maintenance workflow](WORKFLOW.md) to update."))
    return ("\n\n".join(out)+"\n").encode()


def verify(folder,manifest,data,archive=None):
    raw=(folder/"metrics.json").read_bytes()
    require(manifest["metrics"]==dict(path="metrics.json",sha256=digest(raw)),"Metrics checksum")
    saved=json.loads(raw)
    direct=pairs(data,archive) if archive is not None else saved["prediction_note_pairs"]
    require(saved==compute(data,manifest,direct),"Stale metrics")
    return saved
