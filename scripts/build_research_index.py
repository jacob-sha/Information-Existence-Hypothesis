"""Build public IEH data from two local checkouts. No network or third-party packages."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "machine-readable"
MAIN = "Information-Existence-Hypothesis"
PA = "IEH-predictions"
INDEX = "Prediction Archive Index.md"
GUIDE = "evidence-notes/README.md"
REG = "COROLLARY_REGISTRY.md"
MAP = "THEORY_MAP.md"
LANG = ("zh", "en")
TYPES = ("concepts", "corollaries", "claims", "predictions", "evidence", "sources", "relationships")
CID = r"C\d{2}-[A-Z0-9-]+"
SUB = rf"(?:IEH|{CID})\.[a-z]"
ROLE = ("primary", "supporting", "related")
FORMAT = "1.4.0"


def require(test, message):
    if not test:
        raise ValueError(message)


def encode(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", str(root), *args],
                                   stderr=subprocess.PIPE).decode().strip()


def plain(text):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).replace("**", "").replace("<br>", "\n").strip()


def links(text):
    return re.findall(r"\]\(([^)]+)\)", text)


def rows(text):
    for n, raw in enumerate(text.splitlines(), 1):
        if raw.startswith("|"):
            yield n, [x.strip() for x in raw.strip().strip("|").split("|")]


def one(pattern, text, label):
    m = re.search(pattern, text, re.M)
    require(m, "Missing or unreadable " + label)
    return m[1].strip()


def pair(zh, en):
    return dict(zh=zh, en=en)


def unique(table, key, value):
    require(key not in table, f"Duplicate ID {key}")
    table[key] = value


def read_public(root, relative):
    p = root / relative
    require(p.resolve().is_relative_to(root.resolve()) and not p.is_symlink(), relative)
    return p.read_text("utf-8-sig").replace("\r\n", "\n")


def files(root, prediction=False):
    if prediction:
        paths = [INDEX, "PREDICTION_MAPPING_POLICY.md"] + [
            p.name for p in root.glob("PA-*.md") if re.fullmatch(r"PA-\d+-[\w.-]+-(?:CN|EN)\.md", p.name)]
        paths += ["metadata/" + p.name for p in (root / "metadata").glob("PA-*.json")]
        if (root / "identity.json").exists():
            paths.append("identity.json")
    else:
        paths = [REG, MAP, GUIDE, "glossary/ABBREVIATIONS.md"]
        for lang in LANG:
            paths += ["glossary/GLOSSARY_" + lang.upper() + ".md",
                      "RESEARCH_OVERVIEW_" + lang.upper() + ".md",
                      "IEH_EVIDENCE_MATRIX_" + lang.upper() + ".md"]
            paths += [lang + "/" + q.name for q in (root/lang).glob("[0-9][0-9]-*.md")]
        paths += ["evidence-notes/" + q.name for q in (root/"evidence-notes").glob("[0-9][0-9][0-9]-*.md")]
    return {p: read_public(root,p) for p in sorted(paths)}


def provenance(root, texts, repo):
    # Only the public inputs determine freshness. Unrelated release drafts are excluded.
    sha = git(root, "rev-parse", "HEAD")
    require(git(root, "remote", "get-url", "origin").removesuffix(".git").endswith(
        "jacob-sha/" + repo), "Unexpected repository " + repo)
    if repo == MAIN:
        sha = git(root, "log", "-1", "--format=%H", "--", *texts)
    require(re.fullmatch("[0-9a-f]{40}", sha), "Missing source revision")
    dirty=bool(git(root, "status", "--porcelain", "--untracked-files=all", "--", *texts))
    return {"repository":repo, "commit":sha, "dirty":dirty, "files":{q:digest(s.encode()) for q,s in texts.items()}}


class Graph:
    def __init__(self):
        self.data = {k:{} for k in TYPES}
        self.edges = self.data["relationships"]

    def add(self, typ, key, **fields):
        unique(self.data[typ], key, dict(id=key, **fields))

    def edge(self, src, kind, dst, basis, scope="current", **fields):
        key = f"{src}/{kind}/{dst}" + ("/"+basis if kind=="theory_link" else "")
        self.add("relationships",key, source=src, relation=kind, target=dst,
                 basis=basis, scope=scope, **fields)


def at(q,n):
    return f"{q}#L{n}"


def concepts(g, data):
    abbrev = {r[0] for n,r in rows(data["glossary/ABBREVIATIONS.md"]) if n>4 and len(r)==3}
    seen=set()
    for lang in LANG:
        q = f"glossary/GLOSSARY_{lang.upper()}.md"
        sections = list(re.finditer(r"^### (.+)$", data[q], re.M))
        for i,h in enumerate(sections):
            name=h[1].strip()
            en = name if lang=="en" else one(r"（(.+)）$",name,name)
            en = re.sub(r", ([\w -]+)$", r" (\1)",en)
            tag = en.split(" (")[-1].rstrip(")")
            abbr=tag if tag in abbrev else None
            key="concept:"+(abbr or en).replace(" ","-")
            if lang=="zh":
                g.add("concepts",key, abbreviation=abbr, name={}, definition={}, basis={})
            require(key in g.data["concepts"], "Glossary drift "+name)
            entity=g.data["concepts"][key]
            unique(entity["name"],lang,name)
            if abbr:seen.add(abbr)
            stop=sections[i+1].start() if i+1<len(sections) else len(data[q])
            block=re.split(r"(?m)^## |^---|^<a |^\[←",data[q][h.end():stop])[0].strip()
            require(block,"Empty definition "+key)
            entity["definition"][lang]=plain(block)
            entity["basis"][lang]=at(q,data[q][:h.start()].count("\n")+1)
    require(abbrev==seen, "Unmatched abbreviations "+str(sorted(abbrev-seen)))
    for row in g.data["concepts"].values():
        require(set(row["name"])==set(LANG),row["id"])


def theory(g,data):
    for n,r in rows(data[REG]):
        if len(r)==8 and re.fullmatch(CID,r[0]):
            require(r[7] in ("Active","Placeholder"),"Registry status "+str(r))
            g.add("corollaries",r[0], title=pair(plain(r[4]),plain(r[3])), registry_status=r[7],
                  layer=r[5],basis=at(REG,n),chapter={},navigation={},questions={},overview={},terms={})
    for lang in LANG:
        q=f"RESEARCH_OVERVIEW_{lang.upper()}.md"
        s=data[q]
        for k,part in re.findall(r'(?ms)^<a id="q(\d+)"></a>\s*### (.*?)(?=^<a id=|^## |\Z)',s):
            code=one(r"^\[("+CID+r")\]",part,q)
            require(code.startswith("C"+k),code+" question mismatch")
            entry=g.data["corollaries"][code]
            require(entry["registry_status"]=="Active",code)
            loc=at(q,s[:s.index('<a id="q'+k+'"')].count("\n")+1)
            entry["navigation"][lang]=loc
            entry["terms"][lang]=one(r"\[([^\]\n]+)\]\(#q"+k+r"\)",s,q)
            unique(entry["questions"],lang,part.splitlines()[0])
            entry["overview"][lang]=part.split("\n\n")[1]
            claim=one(r"\[("+SUB+r")\]",part,code)
            require(claim.startswith(code+"."),claim)
            require(entry.setdefault("example",claim)==claim,claim)
            require(entry.setdefault("reading_links",re.findall(r"\[(PA-[0-9]{2})\]",part))==re.findall(r"\[(PA-[0-9]{2})\]",part),code)
    for k,v in g.data["corollaries"].items():
        if v["registry_status"]=="Active":
            require(set(v["questions"])==set(LANG),k)
    for n,r in rows(data[MAP]):
        if len(r)==4 and '#c' in r[0] and '#c' in r[2]:
            ids=re.findall(CID,r[0])
            if "#thesis" in r[0]:ids.insert(0,"concept:IEH")
            if len(ids)>1:
                for dst in ids[1:]:
                    g.edge(ids[0],"theory_link",dst,at(MAP,n),interpretation=pair(r[3],r[1]))


def claim_tables(g,data):
    archive={}
    ratings={}
    for lang in LANG:
        q=f"IEH_EVIDENCE_MATRIX_{lang.upper()}.md"
        s=data[q]
        raw, rev, audit, extra = {},{},{},{}
        for n,r in rows(s):
            label=plain(r[0]).split(" ")[0]
            if re.fullmatch(SUB,label):
                require(len(r)==4 and links(r[0]),label)
                cid=label.split(".")[0]
                chapter=links(r[0])[0]
                ids=re.findall(r"evidence-notes/(\d{3})-",r[3])
                require(len(ids)==len(set(ids)) and chapter in data,label)
                unique(raw,label,(r,n))
                if lang=="zh":
                    g.add("claims",label,parent=cid if cid!="IEH" else "concept:IEH",
                          assessment={},test_and_limits={},notes=ids,basis={},chapter={})
                e=g.data["claims"][label]
                require(ids==e["notes"],"Bilingual note links "+label)
                e["basis"][lang]=at(q,n)
                e["chapter"][lang]=chapter
                e["assessment"][lang]=r[1]
                e["test_and_limits"][lang]=plain(r[2])
                if cid!="IEH":
                    parent=g.data["corollaries"][cid]
                    require(parent["registry_status"] in r[0],label)
                    parent["chapter"][lang]=chapter
            elif re.fullmatch(r"\d{3}",label) and r[0].startswith("["):
                if len(r)==3:unique(extra,label,(r,at(q,n)))
                elif len(r)==4:
                    unique(rev if "evidence-notes/" in r[0] else audit,label,(r,at(q,n)))
        require(rev.keys()==audit.keys()==extra.keys(),f"Source indexes disagree {lang} {rev.keys()^audit.keys()} {rev.keys()^extra.keys()}")
        require(raw.keys()==g.data["claims"].keys(),"Missing bilingual claim")
        archive[lang]=(rev,audit,extra)
    for key,row in g.data["claims"].items():
        zh,en=row["assessment"].values()
        require(ratings.setdefault(zh,en)==en and "Active" not in zh+en,"Assessment drift "+key)
        g.edge(key,"analysis_of",row["parent"],row["basis"])
        for id_ in row["notes"]:
            g.edge(id_,"listed_for",key,row["basis"],limit="association_only")
    require(len(set(ratings.values()))==len(ratings),"Inconsistent assessment translation")
    for code,b in g.data["corollaries"].items():
        if "example" not in b:continue
        for lang in LANG:
            line=next(x for x in data[b["navigation"][lang].split("#")[0]].splitlines() if x.startswith("["+code+"]"))
            e=g.data["claims"][b["example"]]
            require(e["assessment"][lang] in line and set(re.findall(r"evidence-notes/(\d{3})-",line))<=set(e["notes"]),code+" overview stale")
    for k,c in g.data["concepts"].items():
        for code,b in g.data["corollaries"].items():
            if not b["chapter"]:continue
            used={l:at(b["chapter"][l],i) for l in LANG for i,line in reversed(list(enumerate(data[b["chapter"][l]].splitlines(),1)))
                  if c["name"][l].split("（")[0].split(" (")[0].casefold() in line.casefold()}
            if len(used)==2:g.edge(code,"mentions_term",k,used,limit="lexical_match_only")
    return archive



def prediction_fields(s, q, key, record=None):
    """Read the two archive conventions, retaining the precision of original dates."""
    yaml=s.startswith("---\n")
    top=s.split("\n---",1)[0] if yaml else s.split("## Metadata",1)[-1].split("\n## ",1)[0]
    def field(a,b):
        pat=rf"^{a}:[ \t]*(.*)$" if yaml else rf"^- \*\*(?:{b}):\*\*[ \t]*(.*)$"
        match=re.search(pat,top,re.M|re.I)
        return (match[1].strip(' " ') or None) if match else None
    if not record or yaml:
        require(field("prediction_id","Prediction ID|ID")==key or (not yaml and s.startswith("# "+key)),q+" ID")
    roles={}
    for role in ROLE:
        pat=rf"^{role}_corollaries:" if yaml else rf"^- \*\*{role} (?:IEH )?Corollaries:\*\*"
        match=re.search(pat+r"[^\n]*(?:\n[ \t]+-[^\n]*)*",top,re.M|re.I)
        roles[role]=re.findall(CID,match[0]) if match else []
    meta=dict(created=field("created","Date Created|Created"), updated=field("last_updated","Date Updated|Updated"),
              source_status=field("status","Status"), legacy_phase=field("legacy_phase","Legacy Phase"),
              phase=field("phase","Phase"), declared_window=field("window","Estimated Verification Window"))
    if record:
        source = record.get("source_fields", {})
        shared = dict(created=record["created"], updated=record["updated"],
                      source_status=record["status"], legacy_phase=record["history"].get("legacy_phase"),
                      phase=source.get("phase", record.get("stage")), declared_window=source.get("window"))
        if yaml:
            require(meta == shared and roles == record["roles"], "Conflicting prediction sources " + q)
        else:
            require(s.startswith("# " + key), "Missing prediction heading " + q)
            marker = re.search(r"(?m)^## (?:一、|I\. )", s)
            require(marker, "Missing first section " + q)
            body = re.sub(r'<a id="(?:a3-core|a3-history|a3-evidence)"></a>\n\n', '', s[marker.start():])
            language = "zh" if q.endswith("-CN.md") else "en"
            require(digest(body.encode()) == record["languages"][language]["body_sha256"],
                    "Unreviewed body change " + q)
        meta, roles = shared, record["roles"]
    require(meta["created"] and meta["source_status"],q+" missing status or creation")
    headings=list(re.finditer(r"(?m)^#{2,3} (.+)$",s))
    # Article-style records put the predictions after the introduction.
    core = next((h for h in headings if h[0].startswith("## ") and
                 re.fullmatch(r"(?:[一二三四五六七八九十]+、核心预测|[IVX]+\. Core Predictions)",h[1])), None)
    def snippet(h):
        # Preserve block quotes (often the prediction itself) and stop at sibling headings.
        depth = len(h[0].split()[0])
        end = next((t.start() for t in headings if t.start()>h.start()
                    and len(t[0].split()[0])<=depth),len(s))
        lines = s[h.end():end].splitlines()
        if core:
            # Keep P1–P3 and the full falsification table, excluding legacy anchor tags.
            lines = [v.removeprefix("### ") for v in lines if not v.startswith('<a id="')]
        block = "\n".join(plain(v.lstrip("> ")) for v in lines
                           if v.strip() and not v.startswith(("#","---","|---","```"))).strip()
        if not core and len(block)>1600:
            cut=block.rfind("\n",0,1600)
            block=block[:cut if cut>0 else 1600]+"…"
        return {"excerpt":block,
                "basis":at(q,1+s.count("\n",0,h.start()))}
    start=core or next(h for h in headings if h[1].startswith("1. "))
    tests=[snippet(h) for h in headings if re.search("falsif|证伪",h[1],re.I) and
           (h[0].startswith("## ") or key=="PA-06")]
    require(tests and all(t["excerpt"] for t in tests),q+" test location")
    return meta,roles,snippet(start),tests


def progress_index(text, records, pa):
    """Keep editorial observations separate from status and derive source inventories."""
    marker = '<a id="progress"></a>'
    require(text.count(marker)==1,"Missing progress index")
    parts = re.split(r'(?m)^<a id="progress-(pa-\d+)"></a>$',text.split(marker)[1])
    require([k.upper() for k in parts[1::2]]==sorted(records),"Progress IDs differ")
    for raw, block in zip(parts[1::2],parts[2::2]):
        key=raw.upper()
        row=records[key]
        match=re.fullmatch(r'\n### \[(PA-\d+)\]\(#(pa-\d+)\) · (AC|A|C|—)\n([^\n]+)\n\n'
                           r'\*\*原始预测\*\* ([^\n]+)\n\n\*\*Original\*\* ([^\n]+)\n+',block)
        require(match and match[1]==key and match[2]==raw and match[4].startswith(row["updated"]+" · ")
                and re.search("[一-龥]",match[5]) and not re.search("[一-龥]",match[6]),"Progress pair "+key)
        original=pair(match[5],match[6])
        notes=set()
        external=None
        basis={}
        for lang,name in row["files"].items():
            require(name+"#a3-evidence" in match[4],"Progress target "+key)
            doc=pa[name]
            notes.update(re.findall(r"evidence-notes/(\d{3})-[^)\s]+\.md",doc))
            anchor='<a id="a3-evidence"></a>'
            require(doc.count(anchor)==1,"Section VII anchor "+name)
            head,tail=doc.split(anchor)
            section=re.split(r"(?m)^## ",tail)
            require(len(section)>=3 and section[1].startswith(("七、","VII. ","7. ")),"Section VII "+name)
            basis[lang]=at(name,head.count("\n")+1)
            urls=sorted(set(re.findall(r'\]\((https?://(?!github\.com/jacob-sha/)[^\s)]+)',section[1])))
            require(external is None or external==urls,"Bilingual external links "+key)
            external=urls
        require(match[4].endswith(f"笔记 / Notes {len(notes)} · 外链 / URLs {len(external)}"),"Progress counts "+key)
        row["progress"]=dict(original=original,scope_code=match[3],note_ids=sorted(notes),
                             external_urls_vii=external,evidence_sections=basis,
                             index=at(INDEX,text[:text.index('<a id="progress-'+raw+'"></a>')].count("\n")+1))


def predictions(g,pa):
    text=pa[INDEX]
    shared = {}
    identity = json.loads(pa["identity.json"]) if "identity.json" in pa else None
    for filename in pa:
        if not filename.startswith("metadata/"):
            continue
        record = json.loads(pa[filename])
        key = record["id"]
        require(identity and identity["author"] == "Jacob Sha" and
                identity["orcid"] == "https://orcid.org/0009-0002-0142-2048", "Archive attribution")
        require(filename == "metadata/" + key + ".json" and set(record["languages"]) == set(LANG),
                "Unexpected prediction metadata " + filename)
        unique(shared, key, record)
    maps,reverse,legacy={},{},{}
    files_seen=set()
    for n,r in rows(text):
        key=plain(r[0])
        if re.fullmatch("PA-[0-9]+",key):
            if len(r)==4:
                unique(maps,key,(dict(zip(ROLE,[re.findall(CID,v) for v in r[1:]])),at(INDEX,n)))
            elif len(r)==2:unique(legacy,key,r[1])
        if re.fullmatch(CID,key) and len(r)==5:
            unique(reverse,key,[re.findall(r"PA-\d+",plain(v)) for v in r[2:]])
    for n,r in rows(text):
        if not r[0].startswith('<a id="pa-'):continue
        key=r[0].split("</a>")[-1]
        ids,basis=maps[key]
        record = shared.get(key)
        review=[(i,plain(s)) for i,s in enumerate(text.splitlines(),1) if s.startswith("- ["+key+"]")]
        state=r[4]
        paths,statements,tests={},{},{}
        common=None
        for lang,col,tag in zip(LANG,(1,2),("CN","EN")):
            q=links(r[col])[0].removeprefix("./")
            require(q.startswith(key+"-") and q.endswith("-"+tag+".md"),key+" filename")
            if record:
                edition = record["languages"][lang]
                require(edition["file"] == q and edition["title"] == plain(r[col]), "Edition drift " + q)
                if not pa[q].startswith("---\n"):
                    require(identity["orcid"] in pa[q] and identity["theory"][lang] in pa[q],
                            "Attribution drift " + q)
            files_seen.add(q)
            meta,roles,statements[lang],tests[lang]=prediction_fields(pa[q],q,key,record)
            require(common in (None,meta),f"Metadata drift {q} {meta} {common}")
            common=meta
            require(roles==ids,f"Mapping drift {q} {roles} {ids}")
            paths[lang]=q
        require(common["source_status"] in state,key+" status drift")
        require(common["declared_window"] in (None,r[3]),key+" window drift")
        pieces=state.split(" · ")
        if record:
            require(record["version"] == pieces[0] and record["window"] == (None if r[3]=="—" else r[3]),
                    "Version or window drift " + key)
            label = record["evidence"]
            expected = record["version"] + " · " + record["status"]
            if label == "unverified":
                expected += " / unverified · " + record["editorial"].lower()
            elif label:
                expected += " — " + label
            require(state == expected, "Evidence status drift " + key)
        discovery = {}
        if record and ("keywords" in record or "reader_question" in record):
            words = record.get("keywords")
            question = record.get("reader_question")
            require(isinstance(words, list) and 4 <= len(words) <= 6, "Keyword count " + key)
            for item in [*words, question]:
                require(isinstance(item, dict) and set(item) == set(LANG) and
                        all(isinstance(v,str) and v.strip() and v == v.strip() and
                            not re.search(r"[\r\n|<>\[\]*]",v) for v in item.values()) and
                        re.search("[一-龥]",item["zh"]) and re.search("[a-zA-Z]",item["en"]) and
                        not re.search("[一-龥]",item["en"]), "Invalid discovery pair " + key)
            for lang in LANG:
                labels = [w[lang] for w in words]
                require(len(set(v.casefold() for v in labels)) == len(labels), "Duplicate keyword " + key)
                line = ("**关键词**　" + "、".join(labels) if lang == "zh" else
                        "**Keywords**　" + ", ".join(labels))
                require(line in pa[paths[lang]].splitlines(), "Keyword drift " + key)
            discovery = dict(keywords=words, reader_question=question)
        g.add("predictions",key,**common,**discovery,roles=ids,archive_state=state,
              window_type=(record or {}).get("window_type"), stage=(record or {}).get("stage"),
              original_window=(record or {}).get("original_window"),
              subwindows=(record or {}).get("source_fields",{}).get("subwindows") or [],
              administrative_status=common["source_status"].split(" — ")[0],
              evidence_status=record["evidence"] if record else (state.split(" — ")[1] if " — " in state else
                               "unverified" if "unverified" in state else None),
              editorial_status=record["editorial"].lower() if record else pieces[-1] if len(pieces)>1 else None,
              version=pieces[0] if pieces[0].startswith("v") else None,
              window=None if r[3]=="—" else r[3],
              review=[dict(record=v,basis=at(INDEX,i)) for i,v in review],
              original_labels=legacy.get(key), title=pair(plain(r[1]),plain(r[2])),
              files=paths,statement=statements,falsification=tests,basis=at(INDEX,n))
        for role,cs in ids.items():
            for code in cs:
                g.edge(key,role+"_mapping",code,basis,limit="research_role_only")
    require(set(shared) <= set(maps), "Unindexed prediction metadata")
    auxiliary = {"metadata/" + k + ".json" for k in shared} | {"identity.json"}
    require(files_seen==set(pa)-auxiliary-{INDEX,"PREDICTION_MAPPING_POLICY.md"},"Unindexed PA file")
    require(set(maps)==set(g.data["predictions"]),"PA index mismatch")
    progress_index(text,g.data["predictions"],pa)
    for key in g.data["corollaries"]:
        for i,role in enumerate(ROLE):
            expected={p for p,(a,b) in maps.items() if key in a[role]}
            require(expected==set(reverse[key][i]),"Reverse mapping "+key)


# Index only visible occurrences. No hard-coded note numbers or evidence edges.
_ENTITY_NAMES = (
    "Gemini", "Gemini Agent", "Gemini Enterprise Agent Platform", "Memory Bank",
    "Kimi K3", "Skill-Alpha", "DIME", "Continuity Kernel", "EIM-1", "SMAT",
    "Anthrobots", "Xenobots", "iLands", "Deep Rest", "Feynman-0", "JEPA",
    "PlanFence", "MemResidue", "Mimir", "Freehand", "Model Collapse",
)
_ENTITY = re.compile(r"(?<![a-z0-9])(?:" +
                     "|".join(map(re.escape,sorted(_ENTITY_NAMES,key=len,reverse=True))) +
                     r")(?![a-z0-9])", re.I)


def evidence_mentions(path, body):
    """Navigation only. Keep a source line, preferring an explicit citation to prose."""
    terms={}
    for i,line in enumerate(body.splitlines(),1):
        titles=re.findall(r"\[([^\[\]]{5,250})\]\(https?://",line)
        prose=re.sub(r"\b(?:PA-\d+|IEH-F\d+)\s*\(\*[^*]+\*\)","",line)
        titles+=re.findall(r"(?<!\*)\*([A-Z][^*]{11,249})\*(?!\*)",prose)
        head=re.match(r"^# (?:Evidence Note|证据笔记)\s+\d+\s*[:：·]\s*(.+)",line)
        if head:
            terms.setdefault(head[1].strip(),at(path,i))
        for title in titles:
            title=title.strip(" *")
            if len(title.split())>=4 and not re.search(
                    r"https?://|github\.com| / |^(?:original |versioned |full text|official report|technical report)",title,re.I):
                terms.setdefault(title,at(path,i))
                prefix=re.split(r"[:：]",title,1)[0]
                if prefix!=title and re.fullmatch(r"[A-Za-z](?:[\w-]{3,39}|\d[A-Za-z])",prefix) and not prefix.islower():
                    terms.setdefault(prefix,at(path,i))
    for i,line in enumerate(body.splitlines(),1):
        visible=re.sub(r"https?://[^\s)]+|\]\([^)]*\)"," ",line)
        for name in re.findall(r"(?<![A-Za-z0-9])[A-Z][a-z]+[A-Z][A-Za-z0-9]+(?![A-Za-z0-9])",visible):
            terms.setdefault(name,at(path,i))
        for match in _ENTITY.finditer(visible):
            name = match[0]
            terms.setdefault(name, at(path,i))
            if name.casefold().startswith("gemini "):
                terms.setdefault(name[:6], at(path,i))
    return terms


def evidence(g,data,archive):
    entries=collections.defaultdict(list)
    groups={}
    cross={}
    guide=data[GUIDE]
    tracking=set(re.findall(r"\[(\d{3})[^\]]*\]\(",guide.split('id="follow-up"')[1].split('id="topics"')[0]))
    for n,r in rows(guide):
        if re.fullmatch(r"\d{3}",r[0]):
            entries[r[0]].append((r,at(GUIDE,n)))
        elif r[0].startswith("[") and len(r)==3:
            ids=re.findall(r"\[(\d{3})\]",r[0])
            if not ids:continue
            if re.fullmatch(SUB,r[-1]):
                for no in ids:unique(cross,no,(r[1],r[2],at(GUIDE,n)))
            elif 'id="shared-sources"' in "\n".join(guide.splitlines()[:n]) and 'id="legacy-terms"' not in "\n".join(guide.splitlines()[:n]):
                unique(groups,"group:"+"-".join(ids),dict(notes=ids, description=pair(r[2],r[1]),basis=at(GUIDE,n)))
    require(entries.keys()==archive["en"][0].keys()==archive["zh"][0].keys(),"Note index mismatch")
    found=set()
    source_records={}
    for no,items in entries.items():
        require(len(items)==2,"Missing or duplicate bilingual note "+no)
        (en,ep),(zh,zp)=items
        q="evidence-notes/"+links(en[1])[0].removeprefix("./")
        require(links(en[1])==links(zh[1]) and q.startswith("evidence-notes/"+no+"-"),no)
        found.add(q)
        s=data[q]
        head="\n".join(s.splitlines()[:32])
        version=one(r"\b(v0\.\d+|v[1-9]\d*\.\d+)\b",en[3],no)
        require(version in zh[3] and version==one(r"\b(v\d+\.\d+)\b",head,no),no+" version")
        record=dict(title=pair(plain(zh[1]),plain(en[1])),version=version, editorial_status=pair(zh[3],en[3]),
                    evidence_level=pair(zh[2],en[2]), file=q,basis=pair(zp,ep),tracking=no in tracking,
                    source_ids=[],assessments={},claims=[],dates={},original_corollaries=[])
        for lang in LANG:
            rev,audit,extra=(t[no] for t in archive[lang])
            (r,rl),(a,al),(e,el)=rev,audit,extra
            require(q in links(r[0]),"Note path "+no)
            claim,role=map(str.strip,r[1].split("·"))
            require(record.setdefault("primary_claim",claim)==claim and record.setdefault("evidence_role",role)==role,no)
            require(record.setdefault("source_type",a[2])==a[2] and re.fullmatch(r"[APRTX](?: \+ [APRTX])?",a[2]),"Source type "+no)
            require(record.setdefault("added",plain(r[0]).split()[-1])==plain(r[0]).split()[-1],no)
            record["assessments"][lang]=dict(observation=plain(r[2]),audit=plain(a[3]),limits=plain(e[2]),
                                             reported_dates=plain(a[1]),basis=[rl,al,el])
        for k,v in g.data["claims"].items():
            if no in v["notes"]:record["claims"].append(k)
        require(claim in record["claims"],"Reverse mapping "+no)
        g.edge(no,"primary_claim",claim,pair(*(record["assessments"][l]["basis"][0] for l in LANG)))
        orig=re.search(r"(?im)^.*?primary (?:related |IEH )?corollar(?:y|ies).*",head)
        if orig:
            codes=re.findall(CID,plain(orig[0]).replace("------"," "))
            record["original_corollaries"]=codes
            for code in codes:
                g.edge(no,"original_corollary",code,at(q,head.count("\n",0,orig.start())+1),scope="as_recorded")
        if no in cross:
            a,b,loc=cross[no]
            require(a in record["original_corollaries"] and b==claim,"Crosswalk "+no)
            record["crosswalk"]=loc
        elif record["original_corollaries"]:
            require(claim.split(".")[0] in record["original_corollaries"],"Review mapping-guide for "+no)
        date_lines=[plain(x).strip("\\") for x in head.splitlines() if re.search(r"202\d-\d\d-\d\d",x) and
                    re.search(r"(?i)date|revis|updated|verified|日期|更新|· v\d|Jacob Sha",x)]
        record["date_labels"]=date_lines[:3]
        updated=re.search(r"(?i)(?:updated|revised|last revision|修订日期|最近更新)[*：: ]+(\d{4}-\d\d-\d\d)",head)
        record["updated"]=updated[1] if updated else None
        # Dates qualified by a source label; never equate submission and public availability.
        if no in ("014","027","046"):
            dt=one(r"(\d{4}-\d\d-\d\d)",plain(audit[0][1]),no)
            record["dates"]={"first_submission":dt,"first_public":None}
            if no=="027":
                record["dates"]["pdf_created"]=one(r"(\d{4}-\d\d-\d\d) 10:52:05",s,no)
            if no=="046":
                record["dates"]["v3"]=one(r"v3 \((\d{4}-\d\d-\d\d)\)",audit[0][3],no)
        sources={}
        for l in LANG:
            for tab in archive[l]:
                row,loc=tab[no]
                for url in links("|".join(row)):
                    if url.startswith("https://") and "github.com/jacob-sha/" not in url:
                        sources.setdefault(url,loc)
        record["audit_urls"]=links(audit[0][0])
        for i,line in enumerate(s.splitlines(),1):
            for url in re.findall(r'https?://[^\s<>|\[\]()"‘’\x60\u3000-\u9fff]+',line):
                url=url.rstrip(".,;:*")
                if "github.com/jacob-sha/" not in url and re.match(r"https?://[\w.-]+\.[a-z]+/",url):
                    sources.setdefault(url,at(q,i))
        record["identifiers"]=sorted(set(x.rstrip(".,;") for x in re.findall(
            r"(?i)(?:\b10\.\d{4,9}/[-._;()/:a-z0-9]+|(?<=arxiv:)\d{4}\.\d{4,5}(?:v\d+)?)",s)))
        for url,loc in sorted(sources.items()):
            sid="url:"+digest(url.encode())[:20]
            record["source_ids"].append(sid)
            obj=source_records.setdefault(sid,dict(url=url,notes=[],basis={},kind="reference"))
            require(url==obj["url"],sid)
            obj["notes"].append(no)
            obj["basis"][no]=loc
            role="audit_source" if url in record["audit_urls"] else "reference"
            g.edge(no,role,sid,loc,limit="link_not_independent_validation")
        record["groups"]=[k for k,v in groups.items() if no in v["notes"]]
        record["mentions"]=evidence_mentions(q,s)
        g.add("evidence",no,**record)
    require(found=={q for q in data if q.startswith("evidence-notes/") and q!=GUIDE},"Unindexed note")
    for sid,obj in source_records.items():g.add("sources",sid,**obj)
    for key,obj in groups.items():
        g.add("sources",key,kind="shared_scope",**obj)
        for no in obj["notes"]:g.edge(no,"shares_scope",key,obj["basis"],limit="only_the_described_material")
    note=g.data["evidence"]["052"]
    require(len(note["audit_urls"])==2 and "group:052" in note["groups"],"EIM-1 source scope")
    group=g.data["sources"]["group:052"]
    group.update(kind="event",reports=note["audit_urls"],event_count=1)
    for url in group["reports"]:
        g.edge("url:"+digest(url.encode())[:20],"reports_event","group:052",group["basis"])
    # Curated limits are tied to explicit passages. No polarity from keyword matches.
    for no,key in [("052","C05-PBP.b"),("050","C01-IER.a"),("055","C04-AI-IER.c")]:
        c=g.data["claims"][key]
        require(no in c["notes"],no+" needs review")
        g.edge(no,"does_not_establish",key,c["basis"],limit="see_claim_and_note_limits")
    return len(cross)


def datasets(g, main, cross):
    for code,c in g.data["corollaries"].items():
        if c["registry_status"]!="Active":continue
        for pa in c["reading_links"]:
            g.edge(c["example"],"research_context",pa,c["navigation"],limit="guide_not_a_prediction_outcome")
    coverage={}
    for lang in LANG:
        q="IEH_EVIDENCE_MATRIX_"+lang.upper()+".md"
        s=main[q]
        baseline=one(r"(?m)^.*? · (\d{4}-\d\d-\d\d · \[[0-9a-f]+\])\(https://github.com/[^)]+/commit/",s,q+" baseline")
        require(coverage.setdefault("baseline_ref",baseline)==baseline,"Bilingual review baseline drift")
        current=next(l for l in s.splitlines() if l.startswith(("**Coverage through","**当前覆盖")))
        cutoff=one(r"(\d{4}-\d\d-\d\d)",current,q)
        counts=[int(v) for v in re.findall(r"\d+",re.sub(r"\(\d+–\d+\)|（\d+–\d+）","",current.split(cutoff)[1]))]
        size=[len(g.data[k]) for k in ("claims","evidence","predictions")]
        require(counts[:3]==size and len(counts)==6,"Matrix coverage is stale "+q)
        require(coverage.setdefault("through",cutoff)==cutoff,"Coverage date drift")
        require(coverage.setdefault("baseline",counts[3:])==counts[3:],"Historical coverage drift")
        coverage[lang]=plain(current)
    keys=("claims","evidence","predictions")
    legends={}
    for lang in LANG:
        q="IEH_EVIDENCE_MATRIX_"+lang.upper()+".md"
        legends[lang]={}
        for name,prefix in [("source_type","A "),("evidence_role","日期为路径" if lang=="zh" else "Dates mark first Git")]:
            matches=[(n,line) for n,line in enumerate(main[q].splitlines(),1)
                     if line.startswith(prefix) and (name!="source_type" or all(c+" " in line for c in "PRXT"))]
            require(len(matches)==1,q+" review "+name+" legend")
            n,line=matches[0]
            legends[lang][name]=dict(text=line,basis=at(q,n))
    return dict(legends=legends,coverage_through=coverage["through"],
                current={k:len(g.data[k]) for k in keys},
                historical=dict(date=baseline.split()[0],matrix_snapshot=baseline.split()[-1].strip("[]"),
                                **dict(zip(keys,coverage["baseline"]))),
                original_mapping_differences=cross,
                note_links=sum(len(c["notes"]) for c in g.data["claims"].values()),
                items_without_note_links=sum(not c["notes"] for c in g.data["claims"].values()),
                source_statements=pair(coverage["zh"],coverage["en"]))


def review_scopes(graph, docs):
    """Read the bilingual review once. Unreviewed new predictions have no scope yet."""
    seen = {}
    for lang, labels in (("zh", ("原始预测", "新增预测", "理论猜测")),
                         ("en", ("Original", "Additional", "Conjecture"))):
        path = f"IEH_EVIDENCE_MATRIX_{lang.upper()}.md"
        parts = re.split(r'(?m)^<a id="review-(pa-\d+)"></a>$', docs[path])
        for raw, block in zip(parts[1::2], parts[2::2]):
            key = raw.upper()
            row = graph.data["predictions"].get(key)
            require(row and block.startswith("\n### "+key+" · ["), "Review ID "+key)
            values = re.findall(r"(?m)^- \*\*([^*]+)\*\* (.+)$", block)
            require(tuple(k for k,v in values)==labels and values[0][1]!="—", "Review labels "+key)
            entry = dict(zip(("original","additional","conjecture"), (None if v=="—" else v for k,v in values)))
            entry["source"] = path+"#review-"+raw
            unique(seen.setdefault(key, {}), lang, entry)
    for key, pair in seen.items():
        require(set(pair)==set(LANG) and all(bool(v)==bool(pair["en"][k]) for k,v in pair["zh"].items()),
                "Review language mismatch "+key)
        row=graph.data["predictions"][key]
        code=("A" if pair["zh"]["additional"] else "")+("C" if pair["zh"]["conjecture"] else "")
        require(row["progress"]["scope_code"]==(code or "—"),"Review class mismatch "+key)
        row["review_scope"] = pair


def compile_data(main,pa):
    graph=Graph()
    concepts(graph,main)
    theory(graph,main)
    archive=claim_tables(graph,main)
    predictions(graph,pa)
    review_scopes(graph,main)
    cross=evidence(graph,main,archive)
    info=datasets(graph,main,cross)
    return {k:[v[i] for i in sorted(v)] for k,v in graph.data.items()},info


def versions(main,docs,reader=read_public):
    """Report only the release declared in the citation file. Never set a release date."""
    cff=reader(main,"CITATION.cff")
    released=one(r'^version: *"?([0-9]+(?:\.[0-9]+)+)"? *$',cff,"CITATION.cff version")
    matrix={one(r"^# .*? V([0-9.]+) ",docs["IEH_EVIDENCE_MATRIX_"+l.upper()+".md"],"matrix version") for l in LANG}
    require(len(matrix)==1,"Matrix version drift")
    pending=[]
    for book,label in (("README.md","（准备中）"),("README_EN.md"," (in preparation)")):
        text=reader(main,book)
        matches=re.findall(r"(?m)^- \*\*IEH v([0-9.]+)"+re.escape(label),text)
        require(len(matches)<=1,"Multiple pending releases "+book)
        pending.append(matches)
    require(pending[0]==pending[1],"Bilingual preparation version drift")
    require(released not in pending[0],"Released version marked as pending")
    return dict(matrix_version=matrix.pop(),released_version=released,
                preparation=pending[0][0]+" (unreleased)" if pending[0] else "none")


def package(main, pred, contract):
    docs,pa=files(main),files(pred,True)
    primary=provenance(main,docs,MAIN)
    archive=provenance(pred,pa,PA)
    data,info=compile_data(docs,pa)
    from check_research_index import validate
    import research_formal as formal
    from research_identity import metadata
    labels = metadata(main, docs)
    maths, extra = formal.extract(main.parent/formal.REPO, data, labels["identity"])
    data.update(extra)
    data["relationships"].extend(formal.edges(data))
    validate(data,info,docs,pa)
    output={k+".json":encode(v) for k,v in data.items()}
    # Pin the book and citation to the same revision as the theory sources.
    # The author-supplied iD is local metadata, not a claim about earlier commits.
    paths = ["CITATION.cff", "README.md", "README_EN.md"]
    primary["commit"] = git(main, "log", "-1", "--format=%H", "--", *docs, *paths)
    if git(main, "status", "--porcelain", "--", *paths):
        primary["dirty"] = True
    manifest=dict(format_version=FORMAT, languages=list(LANG), **labels,
                  theory_status="hypothesis",
                  status="local_preview" if primary["dirty"] or archive["dirty"] or maths["dirty"] else "committed_inputs",
                  origins={"main":primary,"predictions":archive,"formalization":maths}, coverage=info,
                  build="python scripts/build_research_index.py", schema="schema.json",
                  schema_sha256=digest((contract/"schema.json").read_bytes()),
                  datasets={k:dict(path=k+".json",sha256=digest(output[k+".json"]),records=len(data[k])) for k in data},
                  null_policy="Unknown or unspecified. See original record. No imputation.",
                  limits="Active is an administrative status. Associations do not establish support. Do not count notes or URLs as independent studies.")
    import research_metrics as metrics
    output["metrics.json"]=encode(metrics.compute(data,manifest,metrics.pairs(data,pa)))
    manifest["metrics"]=dict(path="metrics.json",sha256=digest(output["metrics.json"]))
    from check_research_index import contract as validate_contract
    validate_contract(contract,manifest,data)
    output["ieh-manifest.json"]=encode(manifest)
    return output


def install(output,target):
    # Stage the entire directory beside the destination. Restore it if switching fails.
    require(not target.is_symlink(),"Refusing a linked output directory")
    preserved = ["essays.json", "README.md", "schema.json", "editions.json", "publications.json", "publications.sha256"]
    if any((target/q).exists() for q in preserved[-2:]):
        from publication_lookup import catalog
        catalog(target/"publications.json")
    require(all(p.name in {*output,*preserved} and p.is_file() and not p.is_symlink()
                for p in target.iterdir()),"Unexpected file in output directory")
    backup=target.with_name(".ieh-previous")
    require(not backup.exists(),"Inspect interrupted backup .ieh-previous before refreshing")
    temp=target.parent/(".ieh-next-"+uuid.uuid4().hex)
    temp.mkdir()  # Inherit the repository ACL on Windows.
    try:
        for q in preserved:
            if (target/q).is_file():
                shutil.copyfile(target/q,temp/q)
        for name,buf in output.items():
            (temp/name).write_bytes(buf)
            require((temp/name).read_bytes()==buf,"Staging error")
        target.rename(backup)
        try:temp.rename(target)
        except BaseException:
            backup.rename(target)
            raise
        shutil.rmtree(backup)
    finally:
        if temp.exists():shutil.rmtree(temp)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions-repo",type=Path,default=ROOT.parent/PA)
    parser.add_argument("--preview",action="store_true",help="Allow dirty public inputs, mark the snapshot local only")
    parser.add_argument("--dry-run",action="store_true")
    args=parser.parse_args()
    output=package(ROOT,args.predictions_repo.resolve(),DATA)
    m=json.loads(output["ieh-manifest.json"])
    require(m["status"]=="committed_inputs" or args.preview,"Dirty research inputs. Review before using --preview.")
    if not args.dry_run:install(output,DATA)
    print("Validated",m["status"],m["coverage"]["current"],m["origins"]["predictions"]["commit"])


if __name__=="__main__":
    try:main()
    except (ValueError,KeyError,IndexError,StopIteration,OSError,subprocess.SubprocessError) as err:
        print(f"Refresh failed: {err}. Check public sources and prediction checkout. Verify the last snapshot before use.",file=sys.stderr)
        sys.exit(1)
