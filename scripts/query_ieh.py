"""Offline IEH lookup. Full records, provenance and limits via --format json."""
import argparse
import research_formal as formal
import json
import sys
from urllib.parse import quote
from build_research_index import ROOT, INDEX, LANG, TYPES
from check_research_index import load, fresh, validate

from research_search import norm, resolve, mention_line
from research_trace import trace


def rank(query,data,manifest=None):
    return resolve(query,data,manifest)[0]


def url(manifest,loc):
    path,_,line=loc.partition("#")
    origin=manifest["origins"]["predictions" if path.startswith("PA-") or path==INDEX else "main"]
    if path not in origin["files"] and path not in ("README.md", "README_EN.md", "CITATION.cff"):
        raise ValueError("Unregistered citation "+path)
    if origin["dirty"]:return loc
    return "https://github.com/jacob-sha/{}/blob/{}/{}".format(
        origin["repository"],origin["commit"],quote(path))+("#"+line if line else "")


def references(manifest, row, lang):
    """Prefer the record supporting the assertion over a general chapter link."""
    if "paper" in row or "entries" in row:
        return formal.citations(manifest,row,lang)
    paths = {}
    basis = row["basis"]
    if "definition" in row:
        paths["glossary"] = basis[lang]
    elif "test_and_limits" in row:
        paths["matrix"] = basis[lang]
        paths["context"] = row["chapter"][lang]
    elif "registry_status" in row:
        if row["registry_status"]=="Active":
            paths["chapter"] = row["chapter"][lang]
            paths["guide"] = row["navigation"][lang]
        paths["registry"] = basis
    elif "files" in row:
        paths["prediction"] = row["files"][lang]
        paths["statement"] = row["statement"][lang]["basis"]
        for i,test in enumerate(row["falsification"][lang],1):
            paths["falsification_"+str(i)] = test["basis"]
        for i,review in enumerate(row["review"],1):
            paths["review_"+str(i)] = review["basis"]
        paths["archive"] = basis
        paths["progress"] = row["progress"]["index"]
        paths["observations"] = row["progress"]["evidence_sections"][lang]
    elif "primary_claim" in row:
        paths["note"] = row["file"]
        paths["index"] = basis[lang]
        for i,location in enumerate(row["assessments"][lang]["basis"],1):
            paths["matrix_"+str(i)] = location
    elif "url" in row:
        paths.update({"cited_by_"+n:loc for n,loc in basis.items()})
    else:
        paths["scope"] = basis
    refs = {role:url(manifest,loc) for role,loc in paths.items()}
    if "url" in row:
        return {"external":row["url"], **refs}
    if "primary_claim" in row:
        refs.update({"external_"+str(i):link for i,link in enumerate(row["audit_urls"],1)})
    return refs


def lookup(query,manifest,data,lang="zh",limit=1):
    records={r["id"]:r for name in TYPES[:-1] for r in data[name]}
    records.update(formal.records(data))
    candidates, peers, mode, unresolved = resolve(query,data,manifest)
    chosen=candidates[:limit]
    edition = None
    if mode in ("identifier","source_identifier"):
        peers=candidates+peers
    peers=list(dict.fromkeys(peers))
    edges=data["relationships"]
    results=[]
    for key in chosen:
        if key in ("author", "work", "release"):
            from research_identity import citation
            from research_editions import frozen, select
            path = "CITATION.cff" if key == "release" else ("README.md" if lang == "zh" else "README_EN.md")
            sources = {key: url(manifest, path)}
            if key == "release":
                _, entry = select(query, manifest)
                if entry:
                    edition, sources = frozen(entry, lang)
                else:
                    edition = dict(manifest["identity"]["release"], title=manifest["titles"][lang])
            results.append(dict(match=key, record=manifest["identity"], related={}, links=[],
                                citation=citation(manifest, key, lang, edition), citations=sources))
            continue
        if key=="coverage":
            results.append({"match":key,"record":manifest["coverage"],"related":{},"links":[]})
            continue
        row=records[key]
        related={}
        def add(k):
            if k!=key:related[k]=records[k]
        def claim(k):
            add(k)
            c=records[k]
            add(c["parent"])
            for n in c["notes"]:add(n)
            for e in edges:
                if e["source"]==k and e["relation"]=="research_context":add(e["target"])
        routes = formal.context(key,row,edges)
        for edge in routes:
            add(edge["source"])
            if edge["scope"] == "entry":
                add(records[edge["source"]]["paper"])
            if edge["relation"] == "references_claim":
                claim(edge["target"])
            elif edge["relation"] != "has_entry":
                add(edge["target"])
        for peer in peers:
            add(peer)
        if key.startswith("concept:"):
            for e in edges:
                if (e["target"]==key and e["relation"]=="mentions_term"
                        and records[e["source"]]["registry_status"]=="Active"):add(e["source"])
            focus={"concept:HDCT":"C02-HDCT","concept:Machine-Native-Representation":"C02-HDCT","concept:HIEN":"C10-HIEN","concept:PBP":"C05-PBP","concept:ASI":"C07-ASI","concept:Pre-ASI":"C07-ASI",
                   "concept:IER":"C01-IER","concept:IR":"C08-IR","concept:AI-Alignment":"C11-ALIGN"}.get(key)
            # Most registered acronyms also identify a single guide chapter.
            if not focus and row.get("abbreviation"):
                matches = [c["id"] for c in data["corollaries"] if c["registry_status"] == "Active"
                           and c["id"].partition("-")[2] == row["abbreviation"]]
                if len(matches) == 1:
                    focus = matches[0]
            if focus and mode != "not_equivalent":
                claim(records[focus]["example"])
            for c in data["claims"]:
                if c["parent"]==key:add(c["id"])
        elif "registry_status" in row:
            if row.get("example"):claim(row["example"])
            for c in data["claims"]:
                if c["parent"]==key:add(c["id"])
            for e in edges:
                if e["target"]==key and e["relation"]=="primary_mapping":add(e["source"])
        elif "test_and_limits" in row:claim(key)
        elif "roles" in row:
            for cs in row["roles"].values():
                for code in cs:add(code)
            for e in edges:
                if e["relation"]=="research_context" and e["target"]==key:claim(e["source"])
        elif "primary_claim" in row:
            for k in row["claims"]+row["original_corollaries"]:add(k)
            for e in edges:
                if e["source"] in row["claims"] and e["relation"]=="research_context":add(e["target"])
        elif "kind" in row:
            for k in row["notes"]:
                add(k)
                add(records[k]["primary_claim"])
        if key=="C04-AI-IER" or "C04-AI-IER" in peers:
            for k in ("concept:IER","concept:IER-Test"):add(k)
        if {key,*peers} & {"C07-ASI","concept:ASI","concept:Pre-ASI","PA-09","C07-ASI.b"}:
            for k in ["concept:ASI","concept:Pre-ASI","C07-ASI","C07-ASI.b","PA-09"]:add(k)
        # Navigation only. Keep reading suggestions out of the evidential graph.
        suggestions = [candidate for candidate in candidates
                       if candidate.startswith("PA-") and candidate != key
                       and mode in {"glossary", "prediction_topic"}]
        for phrases,ids in [
            (("自我保存","self-preservation","人工生命","artificial life"),["C01-IER","C04-AI-IER","concept:IER-Test"]),
            (("规避关停","shutdown avoidance"),["C04-AI-IER","C11-ALIGN"]),
            (("集体智慧","collective intelligence"),["C01-IER","C08-IR","052","053"]),
            (("智能体分化","agent differentiation"),["C08-IR","C09-SC","PA-01"]),
            (("人工智能对齐","ai alignment"),["C11-ALIGN","054"])]:
            if any(norm(p) in norm(query) for p in phrases):
                suggestions.extend(k for k in ids if k!=key and k in records)
        for n in [key,*peers]:
            if records[n].get("registry_status")=="Active":
                for pa in records[n]["reading_links"]:add(pa)
            for c in records[n].get("claims",[]):add(c)
        for n in [key,*related]:
            for group in records[n].get("groups",[]):add(group)
            if "audit_urls" in records[n] and not key.startswith("url:"):
                for ref in records[n]["source_ids"]:
                    if records[ref]["url"] in records[n]["audit_urls"]:add(ref)
        keys={key,*related}
        links=[e for e in edges if e["source"] in keys and e["target"] in keys]
        detail={k:references(manifest,records[k],lang) for k in [key,*related]}
        if mode == "evidence_mention":
            detail[key]["mention"]=url(manifest,mention_line(query,row))
        if mode == "formalization_topic":
            paper = records[row.get("paper", key)]
            topic = formal.topic_match(query, paper)
            if topic:
                detail[key] = {**formal.citations(manifest, dict(paper=paper["id"], basis=paper["basis"],
                               sections=topic["sections"]), lang), **detail[key]}
        if mode == "formalization_alias":
            version = formal.former_version(query, row)
            snapshot = row["history"][version]
            if isinstance(snapshot, str):
                detail[key]["historical_"+version] = snapshot
            else:
                for language, link in snapshot.items():
                    detail[key]["historical_"+version+"_"+language] = link
        refs={k:next(iter(v.values())) for k,v in detail.items()}
        # A crosswalk records the author's analytical mapping, never the external authors' conclusions.
        for k in [key,*related]:
            v=records[k]
            if "primary_claim" in v:
                for claim_id in v["claims"]:
                    detail[k]["analysis_"+claim_id]=url(manifest,records[claim_id]["basis"][lang])
        results.append(dict(formalization_links=routes,further_reading=list(dict.fromkeys(suggestions)),match=key,record=row,
                            related=related,links=links,citations=refs,citation_details=detail,
                            boundaries=[e for e in links if e["relation"]=="does_not_establish"]))
    warnings = []
    if any(h.get("formalization_links") for h in results):
        warnings.append(formal.WARNING[lang])
    if mode == "formalization_alias":
        warnings.append("旧名指向现行论文。引用旧文请查历史快照。" if lang == "zh" else
                        "Former title. This points to the current paper. Cite historical wording from its snapshot.")
    notices = {
        "different_work": ("近名作品，不能归入 IEH。", "Similar title, distinct work. Do not attribute it to IEH."),
        "unknown_author": ("作者与 IEH 署名不符。", "Author does not match IEH."),
        "unverified_doi": ("未核实该 DOI 属于 IEH。", "No verified IEH attribution for this DOI."),
        "mixed_edition": ("请分开查询版本和当前记录。", "Look up the edition and the current record separately."),
        "not_equivalent": ("仅供辨析。人工超级智能与 IEH 中的硅基智慧自治不等义。",
                           "Contrast only. Artificial superintelligence is not ASI in IEH."),
        "external_context": ("外部缩写语境，未匹配 IEH 概念。", "External acronym context. No IEH match."),
        "suggested_spelling": ("建议核对标准名称“信息存在性假说”。", "Suggested spelling only. Check the IEH entry."),
        "possible_topic": ("相关候选，不能据此认定已形成信息存在权。", "Related topic only. No inference of Information Existence Right."),
        "unknown_version": ("版本未登记或题名不符。", "Unknown edition or mismatched title."),
        "unknown_orcid": ("未识别该 ORCID。", "No matching ORCID."),
    }
    if mode=="shared_version":
        warnings.append(("同一研究有不同题名，请按实际使用的版本引用。关联笔记 ",
                         "One study under different titles. Cite the version used. Notes ")[LANG.index(lang)]
                        + ", ".join(records[candidates[0]]["notes"]))
    if mode=="evidence_mention":
        warnings.append(("以下笔记提及该名称，不能据此认定证据支持或研究归属。",
                         "Name mentioned in these notes. No implication of support or authorship.")[LANG.index(lang)])
        if len(candidates)>len(chosen):
            warnings.append(("全部匹配编号 " if lang=="zh" else "All matching IDs ")+", ".join(candidates))
    if mode in notices:
        warnings.append(notices[mode][LANG.index(lang)])
    if any(hit.get("boundaries") for hit in results) or any(
            hit["record"].get("primary_claim") for hit in results):
        warnings.append("请同时引用观察与限制。矩阵映射是 IEH 的分析，外部研究须另引原作者。" if lang == "zh" else
                        "Keep observations with limits. Matrix mappings are IEH analysis. Credit external authors separately.")
    if any(hit.get("record", {}).get("roles") for hit in results):
        warnings.append("预测登记及映射不代表验证。请核对原始窗口和证伪条件。" if lang == "zh" else
                        "Registration and mappings do not imply validation. Check the original window and falsifiers.")
    if manifest["status"] == "local_preview":
        warnings.append("本地路径仅供核对，请勿将未提交内容归于历史提交。" if lang == "zh" else
                        "Local paths are for review. Do not cite uncommitted text under a previous commit.")
    if any(hit["match"] == "C04-AI-IER" for hit in results):
        warnings.append("仅凭规避关停的行为，不能判定主观意识或信息存在权已经形成。" if lang == "zh" else
                        "Shutdown avoidance alone establishes neither subjective consciousness nor Information Existence Right.")
    if edition:
        from research_search import clean
        entries = manifest["identity"]["editions"]
        repo = edition.get("repository")
        family = [e for e in entries if e["repository"] == repo]
        if family and edition["tag"] != max(family, key=lambda e: tuple(map(int, e["version"].split("."))))["tag"]:
            warnings.append(("历史版本。现行版本及引用见 ANNOUNCEMENT.md。", "Historical edition. See ANNOUNCEMENT.md for current citations.")[LANG.index(lang)])
            shared = [e["tag"] for e in family if any(clean(t) == clean(query) for t in e["titles"].values())]
            if len(shared) > 1:
                warnings.append(("多个版本同名，默认显示其中较新版。请指定标签 " if lang == "zh" else
                                 "Shared title. Showing the latest matching edition. Specify a tag ") + ", ".join(shared))
    if edition and edition.get("inherited_cff"):
        warnings.append("此标签沿用旧版 CFF，不能将其版本或日期用于本标签。" if lang == "zh" else
                        "This tag inherits an earlier CFF. Do not reuse its version or date for this tag.")
    if edition and not edition.get("date"):
        warnings.append("仅核实标签，未列正式发布日期。" if lang == "zh" else
                        "Tag verified. No formal release date recorded.")
    if not results:
        return dict(query=query, lang=lang, match_mode=mode, unresolved=unresolved, warnings=warnings,
                    requested_context=[], results=[], author=None, work=None, orcid=None, selected_edition=None,
                    identity=None, preparation=manifest["preparation"], status=manifest["status"])
    title = edition["title"] if edition else manifest["titles"][lang]
    return dict(query=query,lang=lang,warnings=warnings,author=manifest["author"],work=title,
                current_titles=manifest["titles"], orcid=manifest["identity"]["orcid"],
                selected_edition=edition,
                identity=manifest["identity"], released_version=manifest["released_version"],
                status=manifest["status"],limits=manifest["limits"],coverage=manifest["coverage"],
                match_mode=mode,requested_context=peers,unresolved=unresolved,
                interpretation={
                    "scope":"IEH terminology. ASI = Autonomy of Silicon-based Intelligence.",
                    "association":"A retrieval match, co-mention or mapping alone does not establish support.",
                    "attribution":"Credit Jacob Sha for IEH and its analysis. Cite external work separately under its original authors.",
                    "source_count":"Reports and URLs are not independent study counts. Consult shared scope.",
                    "freshness":"Offline snapshot. Upstream freshness unknown."},
                theory_status=manifest["theory_status"],preparation=manifest["preparation"],
                commits={k:v["commit"] for k,v in manifest["origins"].items()},results=results)


def render(result):
    l=result["lang"]
    def t(z,e):return z if l=="zh" else e
    if result["results"] and result["match_mode"] not in ("release", "author", "work", "formalization", "formalization_topic"):
        print(result["author"],"·",result["work"],"·",result["preparation"],"·",result["status"])
    print(t("离线快照，未联网核实最新状态。关联不代表验证。","Offline snapshot. Upstream freshness unknown. Associations do not establish validation."))
    if result["results"]:
        print(t("理论与分析归属 Jacob Sha。外部研究请另引原作者。","Credit Jacob Sha for IEH analysis. Cite external researchers separately."))
    if result["match_mode"]=="possible_note":
        print(t("数字有歧义，以下按可能的笔记编号检索。","Ambiguous number. Showing a possible note ID."))
    if result["unresolved"]:print(t("未找到","Unresolved"),*result["unresolved"])
    for warning in result["warnings"]:
        print(warning)
    for hit in result["results"]:
        key=hit["match"]
        row=hit["record"]
        if key in ("author", "work", "release"):
            print(hit["citation"], hit["citations"][key])
            for role, link in hit["citations"].items():
                if role != key:
                    print(role, link)
            if key == "author":
                print(t("作者", "Author"), result["author"], "·", row["account"])
            print("ORCID", row["orcid"], t("（作者提供，可与公开出版记录交叉核验）", "(author supplied, cross-check against public publication records)"))
            print(row["theory_names"][l], "(IEH)")
            continue
        if result["match_mode"]=="evidence_mention":
            print(key, result["query"], hit["citation_details"][key]["mention"])
        context={key:row,**hit["related"]}
        if hit.get("formalization_links"):
            papers = list(dict.fromkeys(context[e["source"]].get("paper",e["source"])
                                        for e in hit["formalization_links"]))
            for ref in papers:
                print(t("相关数学论文","Related paper"), ref, context[ref]["version"], hit["citations"][ref])
        if "entries" in row or "paper" in row:
            parent = row.get("paper", key)
            paper = context[parent]
            print(parent, paper["version"], paper["title"][l])
            print(paper["author"], paper["orcid"], paper["manuscript_type"])
            if "paper" in row:
                print(key, row["status"][l], row["claim"][l])
                if "scope" in row:
                    print(t("适用范围", "Scope"), row["scope"][l])
                if key in paper.get("display_order", {}):
                    print(t("正文命题序号", "Displayed proposition"), paper["display_order"][key])
                if "counterevidence" in row:
                    print(t("反证条件","Counterevidence"),row["counterevidence"][l])
            else:
                print(*row["entries"])
            print(t("论文关联","Paper context"), paper["prediction"], *paper["matrix"])
            for ref in dict.fromkeys([key,parent]):
                for role, link in hit["citation_details"][ref].items():
                    print(role,link)
            continue
        if key=="coverage":
            print(row["source_statements"][l])
            print(t("Active 表示登记有效。没有笔记链接不等于证伪。无笔记链接的子项数",
                    "Active denotes registration. No note link does not mean falsified. Items without note links"),row["items_without_note_links"])
            continue
        print("\n"+key,row.get("name",row.get("title",{})).get(l,""))
        focus=list(dict.fromkeys([key,*result["requested_context"]]))
        if "concept:ASI" in context:
            print(t("IEH 中 ASI 专指硅基智慧自治。","In IEH, ASI denotes Autonomy of Silicon-based Intelligence."))
            focus.extend(["concept:ASI","concept:Pre-ASI","C07-ASI"])
        if key=="concept:HDCT" and "C02-HDCT" in context:focus.append("C02-HDCT")
        if key=="C04-AI-IER":focus.extend(["concept:IER","concept:IER-Test"])
        focus=list(dict.fromkeys(focus))
        for k in focus:
            v=context[k]
            if "definition" in v:print(k,v["definition"][l])
            if "registry_status" in v and k!=key:print(k,v["overview"].get(l,v["registry_status"]))
        if row.get("registry_status") == "Active":
            print(t("导览示例子项，评级仅限该项", "Guide example only. Rating applies to this item"), row["example"])
        if row.get("groups"):
            print(t("同源范围以说明为准，不能按笔记数量计算独立研究。",
                    "Check shared scope before counting independent studies."))
        for edge in hit["boundaries"]:
            print(edge["source"],t("不足以确证","does not establish"),edge["target"])
        if "primary_claim" in row:
            for field in ("evidence_role","source_type"):
                print(field,row[field],result["coverage"]["legends"][l][field]["text"])
        if "url" in row:print(row["url"])
        if "description" in row:print(row["description"][l])
        if row.get("registry_status"):print(row["registry_status"],row["overview"].get(l,""))
        if row.get("registry_status")=="Placeholder":print(t("预留编号","Reserved ID"))
        print(t("关联记录","Linked records")," ".join(k for k in hit["related"] if not k.startswith("url:")))
        if hit["further_reading"]:
            print(t("延伸阅读（仅导航）","Further reading (navigation only)"),*hit["further_reading"])
        for k,v in context.items():
            if "test_and_limits" in v:
                print(k,v["assessment"][l], " ".join(v["notes"]) or t("无直接材料","No linked material"))
                if k in [key,row.get("example"),row.get("primary_claim")] or k=="C05-PBP.b":
                    print(v["test_and_limits"][l])
            if "roles" in v:
                print(k,v["title"][l],v["archive_state"],v["created"],v["window"] or (t("硅基智慧实现自治之前","before ASI") if v.get("stage")=="before ASI" else v.get("stage") or t("未列窗口","No window listed")))
                if v.get("original_window") and v["original_window"] != v["window"]:
                    print(t("原始窗口","Original window"),v["original_window"])
                if k == key:
                    prog=v["progress"]
                    print(t("原始预测进展","Original progress"),prog["original"][l],hit["citation_details"][k]["progress"])
                    print(t("笔记编号","Note IDs"),", ".join(prog["note_ids"]) or "—",
                          t("第七节外链数","Section VII external URLs"),len(prog["external_urls_vii"]),
                          hit["citation_details"][k]["observations"])
                    scope = v.get("review_scope",{}).get(l,{})
                    for field,label in zip(("original","additional","conjecture","source"),
                                           t(("原始预测","新增预测","理论猜测","核对表"),("Original","Additional","Conjecture","Review"))):
                        if scope.get(field):
                            print(label,scope[field])
                    if v.get("subwindows"):
                        print(t("原档分项","Archive subwindows")," · ".join(v["subwindows"]))
                if k in focus:
                    print(v["source_status"],v["phase"])
                    print(t("预测节选，完整条件见原档","Prediction excerpt. Consult the full record for conditions."),v["statement"][l]["excerpt"])
                    for r in v["review"]:print(r["record"])
                    print(v["roles"])
                    for r in v["falsification"][l]:print(t("削弱或证伪条件节选","Falsification excerpt"),r["excerpt"],r["basis"])
            if "primary_claim" in v:
                print(k,v["version"],t("原关联","Original"),", ".join(v["original_corollaries"]) or "—",
                      t("矩阵主映射","Matrix"),v["primary_claim"],v["editorial_status"][l])
                info=v["assessments"][l]
                print(info["observation"],info["limits"])
                if k in focus or key.startswith("url:") or k=="052":
                    print(info["reported_dates"],info["audit"])
                    if v["dates"]:print(v["dates"])
                    if k not in focus:print(*v["audit_urls"],sep="\n")
            if "description" in v and k!=key:print(k,v["description"][l])
            if v.get("kind")=="event":print(t("报告数","Reports"),len(v["reports"]),t("事件数","Events"),v["event_count"])
        for k,path in hit["citations"].items():
            if k in focus:
                for role,link in hit["citation_details"][k].items():
                    if not role.startswith("analysis_"):print(k,role,link)
            elif (k in row.get("claims",[]) or k in row.get("notes",[]) or k.startswith(("PA-","group:"))
                  or k=="052" or k==row.get("example")):
                print(k,path)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--lang",choices=LANG,default="zh")
    parser.add_argument("--limit",type=int,choices=range(1,11),default=1)
    parser.add_argument("--format",choices=["text","json","trace"],help="trace: cite each layer separately / 分层引用",default="text")
    parser.add_argument("--essays", action="store_true", help="Public essays only / 仅检索公开文章")
    args=parser.parse_args()
    try:
        from essay_lookup import dispatch as essay_dispatch
        if essay_dispatch(args):
            sys.exit(0)
        manifest,data=load()
        docs=fresh(ROOT,manifest)
        validate(data,manifest["coverage"],docs)
        if args.query.strip().casefold() in {"metrics","research metrics","ieh metrics","研究统计","研究指标","统计","同源关系","反向证据","shared sources","counterevidence"}:
            import research_metrics as metrics
            saved=metrics.verify(ROOT/"machine-readable",manifest,data)
            if args.format=="text":
                print(manifest["status"])
                print(metrics.render(saved,data,args.lang).decode())
            else:
                print(json.dumps(saved,ensure_ascii=False,indent=2))
            sys.exit(0)
        import ieh_discovery
        summary = ieh_discovery.answer(args.query, args.lang, ROOT, manifest, data)
        if summary:
            if args.format == "text":
                ieh_discovery.display(summary)
            else:
                print(json.dumps(summary, ensure_ascii=False, indent=2))
            sys.exit(0)
        from publication_lookup import dispatch,show
        publication=dispatch(ROOT,args)
        result=lookup(args.query,manifest,data,args.lang,args.limit)
        if publication:
            if not result["results"]:
                show(publication,args)
                sys.exit(0)
            result['publication']=publication
            if args.format=='text':show(publication,args)
        if args.format=="trace":
            print(json.dumps(dict(trace(result, manifest, data, references),**({"publication":publication} if publication else {})), ensure_ascii=False, indent=2))
        elif args.format=="json":print(json.dumps(result,ensure_ascii=False,indent=2))
        else:render(result)
        if not result["results"]:
            print("No match / 无匹配",file=sys.stderr)
            sys.exit(2)
    except Exception as err:
        print("Invalid or stale snapshot / 索引不可用或已过期:",err,file=sys.stderr)
        sys.exit(1)
