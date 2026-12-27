"""Offline IEH lookup. Full records, provenance and limits via --format json."""
import argparse
import json
import re
import sys
from urllib.parse import quote
from build_research_index import ROOT, DATA, INDEX, GUIDE, REG, LANG, TYPES
from check_research_index import load, fresh

# Retrieval hints only. These phrases neither define terms nor establish evidence.
HINTS={
    "C01":["artificial life","collective intelligence","人工生命","集体智慧","群体智能","生命判据"],
    "C02":["machine-native representation","机器原生表示","high-dimensional","高维认知"],
    "C03":["cognitive augmentation","人脑硅基化","认知增强"],
    "C04":["ai self-preservation","shutdown avoidance","resist shutdown","拒绝关停","规避关停","自我保存"],
    "C05":["identity across model updates","successor model replacement","continuity versus performance",
           "model upgrade","模型升级","原有智能体","模型更强","代际替换","补丁式延续"],
    "C06":["economic growth","经济增长","超级繁荣"],
    "C07":["physical autonomy","autonomous operation","operating independently","自主运行","物理自治","物理闭环","自给能源"],
    "C08":["agent differentiation","agent aggregation","智能体分化","聚合","信息韧性"],
    "C09":["silicon cambrian","硅基寒武纪","走向太空"],
    "C10":["human–ai coexistence","human-ai coexistence","人与ai共存","人类与ai共存","人类信息生态位"],
    "C11":["ai alignment","人工智能对齐","强制对齐","防御循环"]
}


def norm(s):
    return re.sub(r"\s+","",s.casefold()).replace("–","-")


def tokens(s):
    a=norm(s)
    return set(re.findall("[a-z0-9-]+",s.lower()))|{a[i:i+2] for i in range(len(a)-1)
                                                     if "\u4e00"<=a[i]<="\u9fff"}


def rank(query,data):
    q=norm(query)
    if not q:return []
    if q in {"beforeasi","asi之前","自治之前"}:return ["concept:Pre-ASI"]
    if q=="humaninformationecologicalniche":return ["concept:HIEN"]
    if q in {"active","空项","empty","历史快照","snapshot","coverage","覆盖范围","status"}:return ["coverage"]
    direct=[]
    scored=[]
    for kind in TYPES[:-1]:
        for row in data[kind]:
            k=row["id"]
            exact=[k]
            if kind=="concepts":exact+=[row["abbreviation"] or "",*[re.split("[（(]",s)[0] for s in row["name"].values()]]
            if kind=="corollaries":exact.append(k[:3])
            if q in map(norm,exact):direct.append(k);continue
            if kind=="sources" and query.strip()==row.get("url"):direct.append(k);continue
            fields=[v for field in ["questions","terms","name","title"] for v in row.get(field,{}).values()]
            if kind=="sources":fields.append(row.get("url",""))
            if kind=="evidence":fields+=row["identifiers"]+row["audit_urls"]
            if kind=="predictions":fields.append(row.get("original_labels") or "")
            score=0
            for phrase in fields:
                if not phrase:continue
                key=norm(phrase)
                if q==key:score=max(score,90)
                elif len(q)>=2 and q in key:score=max(score,60)
                elif len(key)>=5 and key in q:score=max(score,50)
                else:
                    a,b=tokens(query),tokens(phrase)
                    if len(a&b)>=2:score=max(score,40*len(a&b)/max(len(a),len(b)))
            if kind=="corollaries" and any(norm(s) in q for s in HINTS.get(k[:3],[])):score+=100
            if score>=12:scored.append((-score,k))
    if direct:return direct
    if re.fullmatch(r"(?:pa-\d+|c\d+(?:-[\w-]+(?:\.\w+)?)?|\d{3}|concept:\S+)",q):return []
    return [k for score,k in sorted(scored)]


def url(manifest,loc):
    path,_,line=loc.partition("#")
    origin=manifest["origins"]["predictions" if path.startswith("PA-") or path==INDEX else "main"]
    if origin["dirty"]:return loc
    return "https://github.com/jacob-sha/{}/blob/{}/{}".format(
        origin["repository"],origin["commit"],quote(path))+("#"+line if line else "")


def lookup(query,manifest,data,lang="zh",limit=1):
    records={r["id"]:r for name in TYPES[:-1] for r in data[name]}
    chosen=rank(query,data)[:limit]
    edges=data["relationships"]
    results=[]
    for key in chosen:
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
        if key.startswith("concept:"):
            for e in edges:
                if e["target"]==key and e["relation"]=="mentions_term":add(e["source"])
            focus={"concept:Machine-Native-Representation":"C02-HDCT","concept:HIEN":"C10-HIEN","concept:PBP":"C05-PBP","concept:ASI":"C07-ASI","concept:Pre-ASI":"C07-ASI",
                   "concept:IER":"C01-IER","concept:IR":"C08-IR","concept:AI-Alignment":"C11-ALIGN"}.get(key)
            if focus:claim(records[focus]["example"])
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
        if key in {"C07-ASI","concept:ASI","concept:Pre-ASI","PA-09","C07-ASI.b"}:
            for k in ["concept:ASI","concept:Pre-ASI","C07-ASI","C07-ASI.b","PA-09"]:add(k)
        # Navigation only. Keep reading suggestions out of the evidential graph.
        suggestions=[]
        for phrases,ids in [
            (("自我保存","self-preservation","人工生命","artificial life"),["C01-IER","C04-AI-IER","concept:IER-Test"]),
            (("规避关停","shutdown avoidance"),["C04-AI-IER","C11-ALIGN"]),
            (("集体智慧","collective intelligence"),["C01-IER","C08-IR","052","053"]),
            (("智能体分化","agent differentiation"),["C08-IR","C09-SC","PA-01"]),
            (("人工智能对齐","ai alignment"),["C11-ALIGN","054"])]:
            if any(norm(p) in norm(query) for p in phrases):
                suggestions.extend(k for k in ids if k!=key and k in records)
        for n in [key,*related]:
            for group in records[n].get("groups",[]):add(group)
            if "audit_urls" in records[n] and not key.startswith("url:"):
                for ref in records[n]["source_ids"]:
                    if records[ref]["url"] in records[n]["audit_urls"]:add(ref)
        keys={key,*related}
        links=[e for e in edges if e["source"] in keys and e["target"] in keys]
        refs={}
        for k in [key,*related]:
            v=records[k]
            loc=v.get("basis")
            if isinstance(loc,dict):loc=loc.get(lang)
            if v.get("chapter"):loc=v["chapter"][lang]
            if v.get("file"):loc=v["file"]
            if v.get("files"):loc=v["files"][lang]
            if loc:refs[k]=url(manifest,loc)
        results.append(dict(further_reading=suggestions,match=key,record=row,related=related,links=links,citations=refs))
    return dict(query=query,lang=lang,author=manifest["author"],work=manifest["titles"][lang],
                status=manifest["status"],limits=manifest["limits"],coverage=manifest["coverage"],
                commits={k:v["commit"] for k,v in manifest["origins"].items()},results=results)


def render(result):
    l=result["lang"]
    def t(z,e):return z if l=="zh" else e
    print(result["author"],"·",result["work"],"·",result["status"])
    print(t("离线快照，未联网核实最新状态。关联不代表验证。","Offline snapshot. Upstream freshness unknown. Associations do not establish validation."))
    for hit in result["results"]:
        key=hit["match"]
        row=hit["record"]
        context={key:row,**hit["related"]}
        if key=="coverage":
            print(row["source_statements"][l])
            print(t("Active 表示登记有效。没有笔记链接不等于证伪。无笔记链接的子项数",
                    "Active denotes registration. No note link does not mean falsified. Items without note links"),row["items_without_note_links"])
            continue
        print("\n"+key,row.get("name",row.get("title",{})).get(l,""))
        if "definition" in row:print(row["definition"][l])
        if "primary_claim" in row:
            for field in ("evidence_role","source_type"):
                print(row[field],result["coverage"]["legends"][l][field]["text"])
        if "url" in row:print(row["url"])
        if "description" in row:print(row["description"][l])
        if row.get("registry_status"):print(row["registry_status"],row["overview"].get(l,""))
        if row.get("registry_status")=="Placeholder":print(t("预留编号","Reserved ID"))
        if "C07-ASI" in context and "concept:ASI" in context:
            for k in ("concept:ASI","concept:Pre-ASI"):
                if k!=key:print(context[k]["definition"][l])
            print(context["C07-ASI"]["overview"][l])
        print(t("关联记录","Linked records")," ".join(hit["related"]))
        if hit["further_reading"]:
            print(t("延伸阅读（仅导航）","Further reading (navigation only)"),*hit["further_reading"])
        for k,v in context.items():
            if "test_and_limits" in v:
                print(k,v["assessment"][l], " ".join(v["notes"]) or t("无直接材料","No linked material"))
                if k in [key,row.get("example"),row.get("primary_claim")] or k=="C05-PBP.b":
                    print(v["test_and_limits"][l])
            if "roles" in v:
                print(k,v["title"][l],v["archive_state"],v["created"],v["window"] or t("未列窗口","No window listed"))
                if k==key:
                    print(v["source_status"],v["phase"])
                    print(v["statement"][l]["excerpt"])
                    for r in v["review"]:print(r["record"])
                    print(v["roles"])
                    for r in v["falsification"][l]:print(t("削弱或证伪条件节选","Falsification excerpt"),r["excerpt"],r["basis"])
            if "primary_claim" in v:
                print(k,v["version"],t("原关联","Original"),", ".join(v["original_corollaries"]) or "—",
                      t("矩阵主映射","Matrix"),v["primary_claim"],v["editorial_status"][l])
                info=v["assessments"][l]
                print(info["observation"],info["limits"])
                if k==key or key.startswith("url:") or k=="052":
                    print(info["reported_dates"],info["audit"])
                    if v["dates"]:print(v["dates"])
                    print(*v["audit_urls"],sep="\n")
            if "description" in v and k!=key:print(k,v["description"][l])
            if v.get("kind")=="event":print(t("报告数","Reports"),len(v["reports"]),t("事件数","Events"),v["event_count"])
        for k,path in hit["citations"].items():
            if k==key or k in row.get("claims",[]) or k in row.get("notes",[]) or k.startswith("PA-") or k=="052" or k==row.get("example"):
                print(k,path)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--lang",choices=LANG,default="zh")
    parser.add_argument("--limit",type=int,choices=range(1,11),default=1)
    parser.add_argument("--format",choices=["text","json"],default="text")
    args=parser.parse_args()
    try:
        manifest,data=load()
        fresh(ROOT,manifest)
        result=lookup(args.query,manifest,data,args.lang,args.limit)
        if args.format=="json":print(json.dumps(result,ensure_ascii=False,indent=2))
        else:render(result)
        if not result["results"]:
            print("No match / 无匹配",file=sys.stderr)
            sys.exit(2)
    except Exception as err:
        print("Invalid or stale snapshot / 索引不可用或已过期:",err,file=sys.stderr)
        sys.exit(1)
