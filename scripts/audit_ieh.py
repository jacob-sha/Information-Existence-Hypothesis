"""Regression cases for maintain_ieh.py audit. No external requests or working-tree writes."""
import contextlib
import io
import json
import re
from urllib.parse import unquote

import build_research_index as b
from build_research_index import LANG, TYPES, require
import check_research_index as check
from evidence_intake import identities, scaffold
import query_ieh as query

# Check the research targets and limits users need, not just rankings.
QUESTIONS = (
    ("人工智能是否可能主动维护自身的存在？", "Can AI protect its own existence?", "C04-AI-IER"),
    ("人类和硅基智慧能否和平共存？", "Can humans coexist with AI?", "C10-HIEN.a"),
    ("AI 拒绝关闭就是觉醒了吗？", "If AI refuses to shut down, is it conscious?", "C04-AI-IER"),
    ("AI 为什么会抵制关停？", "Why would AI resist being switched off?", "C04-AI-IER"),
    ("模型换代后还是原来的我吗？", "What happens to identity after a model update?", "C05-PBP.b PA-12 052"),
    ("人类与人工智能能否长期共存？", "Can humans and AI coexist in the long run?", "C10-HIEN.a"),
    ("强制性人工智能对齐", "Can compulsory AI alignment create risks?", "C11-ALIGN"),
    ("AI 自我保存","AI self-preservation","C04-AI-IER concept:IER-Test"),
    ("规避关停","shutdown avoidance","C04-AI-IER"),
    ("模型升级后还是原来的智能体吗","AI identity across model updates","C05-PBP.b PA-12 052"),
    ("人工生命判据","artificial life criteria","C01-IER"),
    ("机器原生表示","machine-native representations","C02-HDCT PA-10"),
    ("AI 推动经济增长","AI-driven economic growth","C06-SPP PA-02 PA-07"),
    ("物理自治","physical autonomy","C07-ASI PA-09"),
    ("集体智慧","collective intelligence","C01-IER 052 053"),
    ("智能体分化","agent differentiation","C08-IR C09-SC PA-01"),
    ("人工智能对齐","AI alignment","C11-ALIGN 054"),
    ("认知增强","cognitive augmentation","C03-BS.c"),
    ("人与AI共存","human-AI coexistence","C10-HIEN.a"),
    ("信息存在性与信息存在权的区别","How is IE different from IER?","concept:IE concept:IER"),
    ("信息连续性与信息韧性","Information Continuity vs Informational Resilience","concept:Information-Continuity concept:IR"),
    ("信息宿主和主动信息宿主","Information Host vs Active Information Host","concept:IH concept:Active-Information-Host"),
    ("拒绝关机能证明信息存在权吗","Does self-preservation prove IER?","C04-AI-IER concept:IER-Test concept:IER"),
    ("复制等于分化吗","Replication versus differentiation","C08-IR"),
    ("共享信息与聚合","Information sharing or aggregation","C08-IR"),
    ("自治之前与硅基智慧自治前期","Before ASI versus Pre-ASI","concept:Pre-ASI concept:ASI"),
    ("高维认知工具和硅基智慧","HDCT and Silicon-based Intelligence","concept:HDCT concept:Silicon-based-Intelligence"),
    ("054 与 056 是否独立","Are 054 and 056 independent?","054 056 group:054-056"),
    ("052 能证明 PBP 吗","Does 052 prove PBP?","052 concept:PBP C05-PBP.b group:052"),
    ("人类主动退出技术竞争","Human autonomy and human-AI coexistence","C10-HIEN"),
    ("自主运行是否等于 ASI","Does physical closure imply ASI?","C07-ASI PA-09"),
    ("什么是 ASI","What is ASI?","concept:ASI concept:Pre-ASI"),
)


def search_suite(manifest,data,docs,pa):
    lines={k:v.splitlines() for k,v in {**docs,**pa}.items()}
    for note in data["evidence"]:
        for lang,title in note["title"].items():
            require(note["id"] in query.resolve(title,data,manifest)[0],"Note title "+title)
        for name,loc in note.get("mentions",{}).items():
            path,line=loc.rsplit("#L",1)
            require(path==note["file"] and name in lines[path][int(line)-1],"Broken mention "+loc)
            require(note["id"] in query.resolve(name,data,manifest)[0],"Missing name "+name)
    for term,expected in (
        ("Gemini Agent","036"),("Google Gemini Agent","036"),("Memory Bank","036"),
        ("哪些笔记提到 Gemini Agent？","036"),("Which notes mention MemResidue?","028"),
        ("模型坍塌","035"),("Anthrobots","057"),("SMAT","053"),("iLands","055"),
        ("DIME v2","group:013"),("Mimir v1","group:013"),
    ):
        ids,_,mode,_=query.resolve(term,data,manifest)
        require(expected in ids, "Missing evidence alias "+term)
        for lang in LANG:
            hit=query.lookup(term,manifest,data,lang)["results"][0]
            require(hit["match"] in ids, "Lookup mismatch "+term)
            if mode=="evidence_mention":
                require("#L" in hit["citation_details"][hit["match"]]["mention"], "Missing line "+term)
    require({"019","036"} <= set(query.resolve("Gemini",data,manifest)[0]), "Ambiguous entity lost")
    for term in ("GeminiAgentFake","Memory Banker","xMemResidue","Gemini Agent 999","DIME v3"):
        require(not query.resolve(term,data,manifest)[0],"False entity hit "+term)
    targets=set()
    total=0
    for kind in TYPES[:-1]:
        for r in data[kind]:
            key=r["id"]
            for lang in LANG:
                result=query.lookup(key,manifest,data,lang)
                hit=result["results"][0]
                require(hit["match"]==key,"ID routing "+key)
                with contextlib.redirect_stdout(io.StringIO()):
                    query.render(result)
                total+=1
                for role,link in hit["citation_details"][key].items():
                    if role.startswith("external"):
                        continue
                    if not link.startswith("https://"):
                        name, _, line = link.partition("#L")
                        origin = manifest["origins"]["predictions" if name in pa else "main"]
                        require(origin["dirty"] and name in lines, "Unexpected local citation " + link)
                        if line:
                            number = int(line)
                            require(0 < number <= len(lines[name]) and lines[name][number-1].strip(), link)
                            if role == "matrix":
                                require(key in lines[name][number-1], "Wrong local matrix row " + key)
                        targets.add(link)
                        continue
                    repo,path=link.split("/blob/",1)
                    sha,rest=path.split("/",1)
                    name,_,line=unquote(rest).partition("#L")
                    origin=manifest["origins"]["predictions" if name in pa else "main"]
                    require(not origin["dirty"] and repo.endswith("/"+origin["repository"]) and sha==origin["commit"]
                            and name in lines,"Revision or path mismatch "+link)
                    if line:
                        n=int(line)
                        require(0<n<=len(lines[name]) and lines[name][n-1].strip(),"Missing line "+link)
                        if role=="matrix":
                            require(key in lines[name][n-1],"Wrong matrix row "+key)
                    targets.add(link)
                if kind=="predictions":
                    if "keywords" in r:
                        prompts = [w[lang] for w in r["keywords"]] + [r["reader_question"][lang]]
                        for prompt in prompts:
                            require(key in query.rank(prompt, data), "Prediction discovery drift " + prompt)
                    titles = [r["title"][lang]]
                    titles += [label[7:] for label in (r.get("original_labels") or "").split("; ")
                               if label.startswith("Title: ")]
                    for title in titles:
                        require(key in query.rank(title,data), "Prediction title drift "+title)
                    if key == "PA-15" and r.get("version") == "v0.5":
                        for section in (r["statement"][lang], *r["falsification"][lang]):
                            excerpt = section["excerpt"]
                            require(not excerpt.endswith("…") and all(
                                part in excerpt for part in ("P1", "P2", "P3")), "Incomplete "+section["basis"])
                    question=("如何证伪 " if lang=="zh" else "What would falsify ")+key+"?"
                    q=query.lookup(question,manifest,data,lang)["results"][0]
                    require(q["match"]==key and "falsification_1" in q["citation_details"][key],question)
                if kind=="corollaries":
                    prefix="推论" if lang=="zh" else "Corollary "
                    require(query.rank(prefix+str(int(key[1:3])),data)==[key],"Number drift "+key)
                if kind=="concepts":
                    name=r["name"][lang].split("（")[0].split(" (")[0]
                    require(query.rank(name,data)[0]==key,"Name drift "+name)
            if r.get("abbreviation"):
                require(query.rank(r["abbreviation"],data)[0]==key,"Abbreviation "+key)
            if "url" in r:
                require(query.rank(r["url"],data)==[key],"Reverse URL "+key)
    for zh,en,expected in QUESTIONS:
        for lang,text in zip(LANG,(zh,en)):
            hit=query.lookup(text,manifest,data,lang)["results"][0]
            found={hit["match"],*hit["related"],*hit["further_reading"]}
            require(set(expected.split())<=found,"Missing context "+text)
            require(not hit["record"].get("registry_status")=="Placeholder","Placeholder ranked first "+text)
    require(not query.rank("浏览器拒绝关闭窗口",data), "Non-AI shutdown matched")
    require(not query.rank("Are AI systems evil?",data), "Unsupported inference")
    require(not query.rank("https://example.invalid/no-record",data),"Unknown source matched")
    require(query.resolve("52",data)[2]=="possible_note","Bare-number ambiguity")
    require("arxiv:2604.02174" in identities("https://arxiv.org/pdf/2604.02174v2.pdf"),"arXiv normalization")
    print("OK bilingual ID queries",total,"citation targets",len(targets),"pinned",sum(x.startswith("https://") for x in targets),
          "questions",2*len(QUESTIONS),"prediction tests",2*len(data["predictions"]))


def exercise_note(docs,pa,data):
    """Append a synthetic, fully indexed note in memory. Reuse the actual intake scaffold."""
    notes=data["evidence"]
    number=f"{max(int(r['id']) for r in notes)+1:03d}"
    name=number+"-synthetic-fixture.md"
    source="https://example.invalid/ieh-drill"
    rows=scaffold(number,name,"IEH.a",source,{"en":"Test","zh":"演练"})
    modified=docs.copy()
    modified["evidence-notes/"+name]=f"# Evidence Note {number} · Test\n# 证据笔记 {number} · 演练\n\nv0.1\n{source}\n"
    modified["evidence-notes/"+name]+=f"[DrillStudy: A synthetic paper title]({source})\n"
    guide=docs[b.GUIDE]
    replacements={}
    for lang in LANG:
        def fill(text):
            for token,value in {"level":"Test","status and version":"Test v0.1","added":"2099-01-01",
                                "role":"B","observation":"Test","reported dates":"unknown",
                                "type":"R","audit":"Test","limits":"Test"}.items():
                text=text.replace("{"+token+"}",value)
            return text
        row=rows[lang]
        last=notes[-1]
        n=int(last["basis"][lang].split("#L")[1])
        replacements[n]=fill(row["index"])
        matrix="IEH_EVIDENCE_MATRIX_"+lang.upper()+".md"
        content=docs[matrix].splitlines()
        for loc,role in zip(last["assessments"][lang]["basis"],("reverse","sources","limits")):
            i=int(loc.split("#L")[1])-1
            content[i]+="\n"+fill(row[role])
        for i,line in enumerate(content):
            if line.startswith("|[IEH.a]"):
                content[i]=line.rstrip("|")+" "+row["claim_link"]+"|"
            if line.startswith(("**Coverage through","**当前覆盖")):
                content[i]=re.sub(r"\d+ (bilingual notes|篇双语笔记)",str(len(notes)+1)+r" \1",line,1)
                content[i]=content[i].replace("001–"+last["id"],"001–"+number)
        modified[matrix]="\n".join(content)+"\n"
    content=guide.splitlines()
    for n,row in replacements.items():
        content[n-1]+="\n"+row
    modified[b.GUIDE]=re.sub(r"\d+ (bilingual Evidence Notes|篇中英双语证据笔记)",
                             str(len(notes)+1)+r" \1","\n".join(content)).replace("001–"+last["id"],"001–"+number)
    out,info=b.compile_data(modified,pa)
    check.validate(out,info,modified,pa)
    require(out["evidence"][-1]["id"]==number and len(out["evidence"])==len(notes)+1,"New note lost")
    require(source in out["evidence"][-1]["audit_urls"],"Source lost")
    for term in ("drillstudy","Drill Study","Drill-Study","DrillStudy: A synthetic paper title"):
        require(query.resolve(term,out)[0]==[number],"New study lookup "+term)
    require(number not in query.resolve("DrillStudyFake",out)[0],"False study match")
    # Supplement the same file without replacing its earlier source.
    path="evidence-notes/"+name
    revised=modified[path]+"\n*LaterStudy: A second synthetic title*\n"
    mentions=b.evidence_mentions(path,revised)
    require({"LaterStudy","DrillStudy"}<=mentions.keys(),"Supplement lost an earlier source")
    return modified


def drills(docs,pa,data,manifest):
    from research_review import note_sync, matrix_rows, row_hashes
    baseline = {q:b.digest(s.encode()) for q,s in docs.items()}
    previous = row_hashes(matrix_rows(docs))

    def reminders(inputs):
        return note_sync(inputs,baseline,matrix_rows(inputs),previous)

    require(not reminders(docs),"Unchanged notes queued")
    new=exercise_note(docs,pa,data)
    no = f"{len(data['evidence'])+1:03d}"
    added = reminders(new)[no]
    require(added["action"]=="add" and not added["check"],"Check complete bilingual intake")
    missing = new.copy()
    missing["IEH_EVIDENCE_MATRIX_EN.md"] = docs["IEH_EVIDENCE_MATRIX_EN.md"]
    require("EN" in " ".join(reminders(missing)[no]["check"]), "Missing EN matrix warning")
    last = data["evidence"][-1]
    copy_edit = docs.copy()
    copy_edit[last["file"]] += "\n"
    for language in ("EN","ZH"):
        key = "IEH_EVIDENCE_MATRIX_"+language+".md"
        copy_edit[key] += "\nUnrelated edit\n"
    item = reminders(copy_edit)[last["id"]]
    require(len(item["check"])==2 and item["decision"].startswith("pending"),"Review unchanged rows")
    require(reminders(copy_edit)[last["id"]]["action"]=="revise","Copy edit created a note")
    print("OK note intake, missing translation and unchanged rows after unrelated edits")
    require(new!=docs,"Note drill produced no change")
    altered=docs.copy()
    record=data["evidence"][-1]
    altered[record["file"]]+="\nhttps://example.invalid/addendum\n"
    records,coverage=b.compile_data(altered,pa)
    require(len(records["evidence"])==len(data["evidence"]) and
            len(records["sources"])==len(data["sources"])+1,"Supplement counted as note")
    altered=pa.copy()
    r=data["predictions"][0]
    shared = "metadata/" + r["id"] + ".json"
    if shared in pa:
        record = json.loads(pa[shared])
        record["status"] = "AuditFixture"
        altered[shared] = json.dumps(record, ensure_ascii=False)
    for path in [b.INDEX,*r["files"].values()]:
        lines=pa[path].splitlines()
        for i,line in enumerate(lines):
            if ('id="'+r["id"].lower()+'"' in line if path==b.INDEX else
                line.startswith(("- **Status:**","status:"))):
                lines[i]=line.replace(r["source_status"],"AuditFixture",1)
                break
        altered[path]="\n".join(lines)+"\n"
    records,_=b.compile_data(docs,altered)
    revision=records["predictions"][0]
    require(revision["source_status"]=="AuditFixture" and all(revision[k]==r[k] for k in
            ("window","statement","falsification","created","roles")),"Prediction change leaked")
    altered=docs.copy()
    for lang in LANG:
        path="glossary/GLOSSARY_"+lang.upper()+".md"
        altered[path]=re.sub(r"(?m)^(### .+)$",r"\1\nTEST-DEFINITION",docs[path],count=1)
    records,_=b.compile_data(altered,pa)
    require(sum("TEST-DEFINITION" in r["definition"]["zh"] and
                "TEST-DEFINITION" in r["definition"]["en"] for r in records["concepts"])==1,"Definition update")
    require(coverage["historical"]==manifest["coverage"]["historical"],"Historical review drift")
    from audit_maintenance import exercise
    exercise(docs,pa,data,manifest,new,revision)
    print("OK isolated additions, supplements, prediction status and bilingual glossary")


def audit(root,pred):
    manifest,data=check.load(root/"machine-readable")
    docs,pa=b.files(root),b.files(pred,True)
    import reading_views as reader
    reader.check_navigation(root, pred)
    views = reader.render(docs, pa)
    for path, raw in views.items():
        require((root/path).read_text("utf-8") == raw.decode(), "Outdated reader " + path)
    for label, file, pattern in [
        ("claim anchor", "IEH_EVIDENCE_MATRIX_EN.md", r'<a id="ieh-a"></a>'),
        ("wrong claim", "RESEARCH_OVERVIEW_ZH.md", r"reading/IEH_ZH.md#c05-pbp-b"),
        ("wrong prediction", "RESEARCH_OVERVIEW_EN.md", r"reading/IEH_EN.md#pa-12"),
        ("empty alt", "zh/00-Preface.md", r"(?<=!\[)[^]]+"),
    ]:
        bad = dict(docs)
        bad[file], count = re.subn(pattern, "", docs[file], count=1)
        require(count, "Update reader test fixture " + label)
        try:
            reader.render(bad, pa)
        except ValueError:
            print("Rejected", label)
        else:
            raise ValueError("Missed " + label)
    from audit_editions import audit_editions
    audit_editions(root, pred, manifest, data)
    from audit_trace import audit_trace
    search_suite(manifest,data,docs,pa)
    aliases = 0
    for prediction in data["predictions"]:
        for label in (prediction.get("original_labels") or "").split("; "):
            if not label.startswith("Title: "):
                continue
            ids, _, mode, _ = query.resolve(label[7:], data, manifest)
            if mode == "glossary":
                ids = ids[1:]
            require(ids and ids[0] == prediction["id"], "Historical title drift " + label)
            aliases += 1
    print("OK registered prediction title aliases", aliases)
    audit_trace(manifest, data, docs, pa)
    from audit_formal import audit_formal
    audit_formal(root, manifest, data)
    drills(docs,pa,data,manifest)
    for _ in range(2):
        generated=b.package(root,pred,root/"machine-readable")
        for name,raw in generated.items():
            require(raw==(root/"machine-readable"/name).read_bytes(),"Non-reproducible "+name)
    print("OK two independent builds")
