"""Read-only triage and paired Markdown scaffolding. No network or automatic ratings."""
from collections import defaultdict
from pathlib import Path
import re
from urllib.parse import urlsplit, parse_qsl, urlencode, unquote

from build_research_index import GUIDE, LANG, SUB, links, plain, rows, require

NOTE = re.compile(r"(\d{3})-[\w.-]+\.md")
URL = re.compile(r"https?://[^\s<>|\[\]()\x60\u3000-\u9fff]+", re.I)


def identities(value):
    """Only strong URL/DOI/arXiv matches. Never equate separate reports by domain."""
    result = set()
    text = unquote(value)
    for match in re.finditer(r"(?:arxiv[:/]\s*|arxiv\.org/(?:abs|pdf|html)/|arxiv\.)(\d{4}\.\d{4,5})(?:v\d+)?",text,re.I):
        result.add("arxiv:"+match[1])
    for code in re.findall(r"\b10\.\d{4,9}/[-._;()/:a-z0-9]+", text, re.I):
        result.add("doi:"+code.rstrip(".,;)").lower())
    for address in URL.findall(value):
        u=urlsplit(address.rstrip(".,;:*"))
        if u.netloc.lower()=="github.com" and u.path.lower().startswith("/jacob-sha/"):
            continue
        params=sorted((k,v) for k,v in parse_qsl(u.query,keep_blank_values=True)
                      if not k.lower().startswith("utm_") and k not in ("gclid","fbclid"))
        result.add(u.netloc.lower()+u.path.rstrip("/")+("?"+urlencode(params) if params else ""))
    return result


def inventory(root):
    notes={}
    for path in sorted((root/"evidence-notes").glob("*.md")):
        if path.name=="README.md":
            continue
        match=NOTE.fullmatch(path.name)
        if not match and not re.match(r"^\d",path.name):
            continue
        require(match and not path.is_symlink(),"Invalid note path "+path.name)
        number=match[1]
        require(int(number)>0 and number not in notes,"Duplicate or invalid note "+number)
        notes[number]=path
    missing=sorted(set(range(1,max(map(int,notes),default=0)+1))-set(map(int,notes)))
    require(not missing,"Review missing IDs before proceeding "+str(missing))
    return notes


def matches(notes, value, old, exclude=None):
    wanted=identities(value)
    hits=defaultdict(set)
    if not wanted:
        return {}
    for n,path in notes.items():
        if n!=exclude:
            hits[n].update(wanted & identities(path.read_text("utf-8-sig")))
    for ref in old["sources"]:
        if "url" in ref:
            for n in ref["notes"]:
                if n!=exclude:
                    hits[n].update(wanted & identities(ref["url"]))
    return {k:sorted(v) for k,v in sorted(hits.items()) if v}


def inspect_notes(root,old,docs):
    """Report omissions before parsing complex joins and show possible shared sources."""
    notes=inventory(root)
    indexed=defaultdict(list)
    for line,row in rows(docs[GUIDE]):
        if re.fullmatch(r"\d{3}",row[0]):
            indexed[row[0]].append(links(row[1]))
    issues=[]
    expected={r["id"]:r for r in old["evidence"]}
    for num in sorted(set(notes)|set(indexed)|set(expected)):
        if num not in notes:
            issues.append(num+" missing original / 缺少原档")
            continue
        path=notes[num]
        name="./"+path.name
        if indexed[num]!=[[name],[name]]:
            issues.append(num+" check both §18 rows / 核对双语索引 "+name)
        if num in expected and expected[num]["file"]!="evidence-notes/"+path.name:
            issues.append(num+" canonical path changed / 核对原档路径")
    for lang in LANG:
        matrix="IEH_EVIDENCE_MATRIX_"+lang.upper()+".md"
        seen=defaultdict(list)
        for line,row in rows(docs[matrix]):
            number=plain(row[0]).split(" ")[0]
            if re.fullmatch(r"\d{3}",number):
                seen[number].append("limits" if len(row)==3 else
                                    "reverse" if "evidence-notes/" in row[0] else "sources")
            if re.fullmatch(SUB,number):
                for n in re.findall(r"evidence-notes/(\d{3})-",row[-1]):
                    seen[n].append("claim")
        for n in notes:
            missing=[k for k in ("claim","reverse","sources","limits") if k not in seen[n]]
            if missing:
                issues.append(matrix+" "+n+" missing "+", ".join(missing))
    require(not issues,"\n".join(issues))
    for phrase in ("bilingual Evidence Notes","篇中英双语证据笔记"):
        pattern=rf"(?<!\d){len(notes)} {phrase} *[（(]001–{max(notes)}[）)]"
        # English uses a space before the parenthesis, Chinese does not.
        require(re.search(pattern,docs[GUIDE]),
                f"Update guide / 目录需同步 {len(notes)} {phrase} 001–{max(notes)}")


def scaffold(number,name,claim,source,headings):
    """Return lines to review. Braces mark required human judgments, never inferred."""
    require(NOTE.fullmatch(name) and name.startswith(number+"-"),"Check draft filename "+name)
    require(re.fullmatch(SUB,claim),"Invalid claim ID")
    require(re.fullmatch(r"https?://[^\s|()<>]+",source),"Provide a canonical report URL")
    path="evidence-notes/"+name
    local=f"[{number}]({path})"
    external=f"[{number}]({source})"
    result={}
    for lang in LANG:
        title=headings.get(lang) or "{title}"
        require(not re.search(r"[\n|]",title),"Escape table delimiters")
        result[lang]=dict(
            index=f"| {number} | [{title}](./{name}) | {{level}} | {{status and version}} |",
            claim_link=local,
            reverse=f"|{local} {{added}}|{claim} · {{role}}|{{observation}}|[S1]({source})|",
            sources=f"|{external}|{{reported dates}}|{{type}}|{{audit}}|",
            limits=f"|{local}|[S1]({source})|{{limits}}|")
    return result


def intake(root,old,draft=None,sources=(),claim=None):
    notes=inventory(root)
    next_id=f"{max(map(int,notes),default=0)+1:03d}"
    existing={r["id"]:r for r in old["evidence"]}
    print("Next candidate / 下一候选号",next_id,"(not reserved / 未占用)")
    headings={}
    text=""
    number=None
    if draft:
        draft=Path(draft)
        text=draft.read_text("utf-8-sig")
        match=NOTE.fullmatch(draft.name)
        require(match,"Expected NNN-slug.md")
        number=match[1]
        if number in notes:
            require(notes[number].name==draft.name,"ID already used / 编号已占用 "+number)
        else:
            require(number==next_id,"Check sequence / 编号不连续 "+number)
        for l,label in (("en","Evidence Note"),("zh","证据笔记")):
            title=re.search(r"(?im)^#\s*"+label+r"\s*(\d{3})\s*[·:：—-]?\s*(.*)$",text)
            if title:
                require(title[1]==number,"Header ID mismatch "+l)
                headings[l]=title[2].strip()
        missing=set(LANG)-headings.keys()
        if missing:
            print("Check bilingual headings manually / 请核对双语标题",sorted(missing))
        print("Review existing note / 复核原笔记" if number in existing else
              "New draft / 新草稿",number,"titles",sorted(headings))
    if sources or draft:
        value="\n".join([text,*sources])
        hits=matches(notes,value,old,number)
        print("Review overlaps / 请核查同源与增量",hits or "No exact hit / 未命中不等于独立")
        for n in hits:
            if n in existing:
                print(n,existing[n]["title"]["zh"],existing[n]["claims"],existing[n]["groups"])
        print("Compare question, sample, event and incremental finding (§2A). / 核对研究问题、样本、事件与内容增量。")
    if claim:
        by_id={r["id"]:r for r in old["claims"]}
        require(claim in by_id,"Unknown matrix claim "+claim)
        print("Existing matrix links / 已有关联",claim,by_id[claim]["notes"])
        if draft and sources:
            if number in existing:
                print("Update rows in place / 更新原有行，勿重复插入")
            else:
                print("Projected count / 拟增至",len(existing)+1,"notes",f"001–{number}")
            print("Review only / 仅供审阅。另核对同源表、主题索引、日期和覆盖数字。")
            for l,items in scaffold(number,draft.name,claim,sources[0],headings).items():
                print(l,"§18 / "+claim+" / reverse / sources / limits")
                print(*items.values(),sep="\n")
            if len(sources)>1:
                print("Add secondary sources after review / 模板仅列 S1，其余来源请分别核对。")
