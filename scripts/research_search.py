"""Deterministic bilingual routing. Search aliases confer no theoretical status."""
import re
import unicodedata
from functools import lru_cache

# Each pathway points to the approved guide or glossary. Never create evidence edges here.
PATHS = {
    "C01": ("artificial life", "collective intelligence", "人工生命", "集体智慧", "群体智能", "生命判据"),
    "C02": ("machine-native representation", "机器原生表示", "high-dimensional", "高维认知"),
    "C03": ("cognitive augmentation", "人脑硅基化", "认知增强"),
    "C04": ("self-preservation", "self preservation", "shutdown avoidance", "resist shutdown",
            "avoid shutdown", "avoid being shut down", "resist being shut down", "refuse shutdown",
            "主动维护自身的存在", "protect its own existence", "抵制关停", "拒绝被关闭", "拒绝被关停", "拒绝被关机",
            "refuses to shut down", "resists shutdown", "resist being switched off", "refuse to shut down",
            "拒绝关停", "拒绝关机", "规避关停", "逃避关机", "抗拒关停", "自我保存", "自保行为"),
    "C05": ("identity across model updates", "successor model replacement", "continuity versus performance",
            "model upgrade", "identity after a model update", "模型换代", "模型更新后", "模型升级", "原有智能体", "模型更强", "代际替换", "补丁式延续"),
    "C06": ("economic growth", "经济增长", "超级繁荣"),
    "C07": ("physical autonomy", "autonomous operation", "operating independently", "自主运行",
            "物理自治", "物理闭环", "自给能源", "physical closure"),
    "C08": ("differentiation", "aggregation", "智能体分化", "分化", "聚合", "信息韧性"),
    "C09": ("silicon cambrian", "硅基寒武纪", "走向太空"),
    "C10": ("human-ai coexistence", "ai and humans coexist", "humans and ai coexist", "humans coexist with ai",
            "人类与人工智能能否长期共存", "人类和人工智能能共存", "人与ai共存", "人类与ai共存", "人类信息生态位",
            "退出技术竞争", "放弃技术主导权", "技术主导权与自治", "human autonomy", "放弃自治", "生态位分离", "withdraw from competition"),
    "C11": ("ai alignment", "人工智能对齐", "强制对齐", "防御循环", "forced alignment", "强制性人工智能对齐", "compulsory ai alignment", "mutual defense cycle")
}
ROMAN = "I II III IV V VI VII VIII IX X XI XII XIII XIV".lower().split()
HAN = "一 二 三 四 五 六 七 八 九 十 十一 十二 十三 十四".split()
SPECIAL = {"active", "空项", "empty", "历史快照", "snapshot", "coverage", "覆盖范围", "status"}
ALIASES = {
    "concept:Pre-ASI": ("before asi", "asi之前", "自治之前", "pre asi"),
    "concept:IR": ("information resilience",),
    "concept:HIEN": ("human information ecological niche",),
    "concept:Silicon-based-Intelligence": ("silicon based intelligence",),
}
# Keep common substrings (IE in IER, IH in Active Information Host) from shadowing specific terms.
def clean(s):
    return re.sub(r"[‐‑‒–—−]", "-", unicodedata.normalize("NFKC", s).casefold()).strip()


def norm(s):
    return re.sub(r"\s+", "", clean(s))


def pattern(term):
    term = clean(term)
    body = r"\s*".join(re.escape(t) for t in term.split())
    return (r"(?<![a-z0-9])" if term[0].isascii() else "") + body + (
        r"(?![a-z0-9])" if term[-1].isascii() else "")


def terms(text, data):
    spans = []
    for r in data["concepts"]:
        names = [name.split("（")[0].split(" (")[0] for name in r["name"].values()]
        names += names[0].split(" / ") + names[1].split(" / ")
        for name in [*names, r["abbreviation"], *ALIASES.get(r["id"], ())]:
            if not name:
                continue
            for match in re.finditer(pattern(name), text):
                if r["id"] in ("concept:Information", "concept:Life") and name in ("信息","生命","Information","Life") and norm(text) != norm(name):
                    continue
                spans.append((*match.span(), r["id"]))
    selected = []
    for start, end, key in sorted(spans, key=lambda item: item[0]-item[1]):
        if not any(start < b and end > a for a,b,_ in selected):
            selected.append((start,end,key))
    return list(dict.fromkeys(key for _,_,key in sorted(selected)))


def identifiers(text, records):
    found = []
    cor = {k[:3].lower():k for k in records if re.fullmatch(r"C\d\d-[A-Z0-9-]+", k)}
    for match in re.finditer(
        r"(?<![a-z0-9])(?:(?:pa|prediction|预测)\s*[-#]?\s*(?P<pa>\d{1,3})"
        r"|(?:推论|corollary\s+|c)\s*(?P<co>\d{1,2}|[一二三四五六七八九十]+|[xiv]+)"
        r"(?P<tail>-[a-z0-9-]+(?:\.[a-z])?)?"
        r"|(?:evidence\s*note|note|证据笔记|证据|笔记)\s*[-#]?\s*(?P<note>\d{1,3})"
        r"|(?P<sub>ieh\.[a-z]))(?![a-z0-9])", text):
        pa, co, tail, note, sub = match.groups()
        if pa:
            key = f"PA-{int(pa):02}"
        elif co:
            if co not in HAN+ROMAN and not co.isdigit():
                continue
            i = int(co) if co.isdigit() else (HAN if co in HAN else ROMAN).index(co)+1
            prefix = f"c{i:02}"
            key = prefix+tail if tail else cor.get(prefix, prefix)
        else:
            key = sub or note.zfill(3)
        found.append((match.start(),key))
    if not re.search(r"\d\.\d|https?://|arxiv|doi:",text):
        for m in re.finditer(r"(?<![a-z0-9.-])0\d\d(?![a-z0-9]|\.\d)",text):
            found.append((m.start(),m[0]))
    table = {k.lower():k for k in records}
    return list(dict.fromkeys(table.get(k.lower(),k) for _,k in sorted(found)))


# Bilingual comparison cues are navigation only. Interpretations come from the guide.
COMPARISONS = {
    "C01": ("共同记忆|shared memory", "群体|group|collective"),
    "C02": ("共享词汇|shared vocabulary", "认知|cogniti"),
    "C03": ("脑机|认知增强|brain interface|brain augmentation", "纠错|纠正错误|correct errors|judg"),
    "C04": ("关停|关机|shutdown|shut down", "任务|自保|task|self.preser"),
    "C05": ("更强的后继|性能代价|faster successor|performance cost", "延续|连续性|continuity|identity"),
    "C06": ("算力投资|compute investment", "负担|消费|afford|prosperity"),
    "C07": ("物理闭环|physical closure", "自治|autonomy|asi"),
    "C08": ("复制|共享信息|copying|information sharing", "独立生命|聚合|分化|independent li|aggregation|differentiation"),
    "C09": ("太空|星际|outer space|interstellar", "分化|生态位|diversif|differentiation|niches"),
    "C10": ("竞争|competition", "退出|排除|withdraw|exclusion"),
    "C11": ("强制对齐|强制性对齐|forced alignment|coercive alignment", "防御|风险|defen|risk"),
}


def comparison(text, data):
    for row in data["corollaries"]:
        cues = COMPARISONS.get(row["id"][:3])
        if cues and row["registry_status"] == "Active" and all(re.search(cue, text) for cue in cues):
            return row["id"]


@lru_cache(maxsize=8192)
def note_key(value):
    value=norm(value)
    return value.replace("-", "") if re.fullmatch(r"[a-z]+(?:-[a-z]+)*",value) else value


@lru_cache(maxsize=256)
def mention_subject(query):
    """Strip lookup phrasing only. Never guess from a substring of a sentence."""
    s = clean(query).strip(" ?？。")
    s = re.sub(r"^(?:请)?(?:帮我)?(?:查找|查一下|检索|搜索|查询|找一下) *|^(?:find|search for|look up) +", "", s)
    s = re.sub(r"^(?:哪些|哪一?篇|哪几篇)(?:证据)?笔记(?:中)?(?:提到过?|提及|收录了?) *", "", s)
    s = re.sub(r"^which (?:evidence )?notes? mentions? +", "", s)
    s = re.sub(r" *(?:在(?:哪些|哪一?篇|哪几篇)(?:证据)?笔记(?:中|里)?|的(?:相关)?证据笔记)$", "", s)
    aliases = {"google gemini agent": "gemini agent", "谷歌gemini智能体": "gemini agent",
               "gemini智能体": "gemini agent", "模型坍塌": "model collapse",
               "模型崩塌": "model collapse", "记忆残留": "memresidue"}
    return aliases.get(s, aliases.get(norm(s), s))


def mention_line(query, row):
    key=note_key(mention_subject(query))
    return next((loc for name,loc in row.get("mentions",{}).items() if note_key(name)==key),None)


def evidence_match(text, data):
    # Exact only. Never convert a mention into a claim mapping or a source identity.
    if len(text)<2 or re.search(r"https?://|^doi:|^arxiv:|^(?:ieh-)?(?:pa-|f)\d+(?![a-z0-9])",text):
        return
    notes=data.get("evidence",[])
    key=note_key(text)
    ids=[r["id"] for r in notes if text==clean(r["file"].split("/")[-1])
         or any(key==note_key(t) for t in r["title"].values())]
    if ids:
        return ids, [], "evidence_title", []
    if any(text==clean(c.get("abbreviation") or "") for c in data.get("concepts",[])):
        return
    subject = mention_subject(text)
    if subject != text and any(subject==clean(c.get("abbreviation") or "") for c in data.get("concepts",[])):
        return
    # Version renames are recorded in the shared-source register, not necessarily
    # in the note itself. Route to the register without inventing a note line.
    for group in data.get("sources",[]):
        if group.get("kind") != "shared_scope":
            continue
        desc = group["description"]["en"]
        rename = re.match(r"(\S+) v(\d+) and (\S+) v(\d+) share one study record\b",desc)
        if rename:
            first,v1,second,v2 = rename.groups()
            if subject in {clean(second), clean(second+" v"+v2), clean(first+" v"+v1)}:
                return [group["id"]], [], "shared_version", []
    ids=[r["id"] for r in notes if mention_line(text,r)]
    if len(ids)>1:
        # Prefer the note that names the entity in its title or cites related
        # product names. Retain every other match in source order.
        def relevance(row):
            title = any(norm(subject) in norm(t) for t in row["title"].values())
            names = sum(bool(re.search(pattern(subject), clean(n))) for n in row["mentions"])
            return title,names
        ids=[r["id"] for r in sorted((r for r in notes if r["id"] in ids),
                                    key=relevance,reverse=True)]
    if ids:
        # A citation inside a note must not displace the prediction it names.
        for row in data.get("predictions",[]):
            titles=[*row["title"].values(),*[v[7:] for v in (row.get("original_labels") or "").split("; ")
                                            if v.startswith("Title: ")]]
            if any(note_key(t)==key for t in titles):
                return [row["id"], *ids], [], "title", []
        return ids, [], "evidence_mention", []


def resolve(query, data, manifest=None):
    """Preserve citation and identity routes. Topic matches are navigation only."""
    from research_formal import route
    text = clean(query)
    exact = evidence_match(text, data)
    if exact:
        return exact
    math = route(text, data)
    if math is not None:
        if manifest:
            from research_editions import attribution_error
            # "governed by a single will" is part of the registered title, not a byline.
            subject = text
            for paper in data.get("formalizations", []):
                registered = [*paper["title"].values(), *[t["EN"] for t in paper.get("search_terms", [])]]
                for value in registered:
                    if text == clean(value) or text.endswith(" " + clean(value)):
                        subject = text.removesuffix(clean(value))
                        break
            error = attribution_error("ieh " + subject, manifest)
            if error:
                return [], [], error, [text]
        ids, _, mode, missing = math
        if ids and mode == "formalization":
            # Remove whole paper identifiers before parsing C3, PA-07 or numbered notes.
            residual = re.sub(r"(?<![a-z0-9])(?:ieh-)?f\d+(?:-[a-z0-9-]+)?", " ", text)
            core = {r["id"]:r for name in ("predictions","corollaries","claims","evidence") for r in data[name]}
            others = identifiers(residual, core)
            missing = [k for k in others if k not in core]
            if missing:
                return [], [], "unknown_identifier", missing
            return ids, list(dict.fromkeys(ids+others)), mode, []
        return math
    base = _resolve(query, data, manifest)
    ids, peers, mode, missing = base
    if missing or mode not in {"title", "glossary", "research_question"}:
        return base
    text = clean(query).strip(" ?.。!")
    if not text or re.search(r"https?://|doi:|arxiv:|^pa[- ]?\d", text):
        return base
    matches = []
    for row in data["predictions"]:
        prompts = row.get("reader_question", {}).values()
        if any(norm(text) == norm(q.strip(" ?.。？！")) for q in prompts):
            return [row["id"]], [], "reader_question", []
        keywords = [v for pair in row.get("keywords", []) for v in pair.values()]
        legacy = [v for v in (row.get("original_labels") or "").split("; ")
                  if v and not v.startswith("Title: ")]
        exact = any(norm(text) == norm(v) for v in keywords)
        label = any(norm(text) == norm(v) for v in legacy)
        # Prefer longer phrases. A label or a prompt cannot create an evidence edge.
        spans = [len(norm(v)) for v in keywords if re.search(pattern(v), text)]
        if exact or label or spans:
            matches.append(((exact, label, max(spans, default=0)), row["id"]))
    if not matches:
        return base
    matches.sort(key=lambda pair: pair[0], reverse=True)
    topics = [key for score, key in matches if score[:2] != (False, False)
              or score == matches[0][0]]
    if mode == "glossary" and ids and ids[0].startswith("concept:"):
        return list(dict.fromkeys(ids + topics)), peers, mode, []
    if mode == "title" and ids:
        # Exact registered titles, including older filenames, outrank overlapping keywords.
        return list(dict.fromkeys(ids + topics)), peers, mode, []
    return list(dict.fromkeys(topics + ids)), [], "prediction_topic", []


def _resolve(query, data, manifest=None):
    """Return ranked candidates, requested peers, match type and unresolved identifiers."""
    text = clean(query)
    records = {r["id"]:r for name,rows in data.items() if name!="relationships" for r in rows}
    if not text:
        return [], [], "empty", []
    if manifest:
        from research_editions import attribution_error, select
        error = attribution_error(text, manifest)
        if error:
            return [], [], error, [text]
        edition_mode, _ = select(text, manifest)
        if edition_mode:
            if edition_mode == "unknown_version":
                return [], [], edition_mode, [text]
            if identifiers(text, records):
                return [], [], "mixed_edition", [text]
            return [edition_mode], [], edition_mode, []
    if norm(text) in SPECIAL:
        return ["coverage"], [], "coverage", []
    if text.isdigit() and len(text)<3:
        k = text.zfill(3)
        return ([k] if k in records else []), [], "possible_note", []
    for k,r in records.items():
        if k.lower()==text or query.strip()==r.get("url"):
            return [k], [], "exact", []
    # Match complete archive titles before individual glossary terms in a title.
    # Only explicit title aliases qualify. Generic historical labels such as EIC do not.
    title_hits = []
    needle = norm(text).replace("’", "'")
    for row in data["predictions"]:
        names = list(row["title"].values())
        names.extend(label[7:] for label in (row.get("original_labels") or "").split("; ")
                     if label.startswith("Title: "))
        names.extend(re.sub(r"^PA-\d+-|-(?:CN|EN)\.md$", "", path)
                     for path in row["files"].values())
        if any(needle == norm(name).replace("’", "'") for name in names):
            title_hits.append(row["id"])
    if title_hits:
        # A historical search alias can also be an exact IEH concept.
        # Keep the definition first and the archive searchable by the same label.
        for concept in data["concepts"]:
            names = list(concept["name"].values())
            labels = names + [s.split("（")[0].split(" (")[0] for s in names]
            if concept["abbreviation"]:
                labels.append(concept["abbreviation"])
            if any(norm(label) == norm(text) for label in labels):
                return [concept["id"], *title_hits], [], "glossary", []
        return title_hits, [], "title", []
    if manifest and re.fullmatch(r"(?:https?://orcid\.org/\S+|\d{4}-\d{4}-\S+)", text):
        if text in (manifest["identity"]["orcid"], manifest["identity"]["orcid"].split("/")[-1]):
            return ["author"], [], "author", []
        return [], [], "unknown_orcid", [text]
    if manifest:
        text = text.replace(manifest["identity"]["orcid"], manifest["identity"]["orcid"].split("/")[-1])
    if re.match(r"^(https?://|url:|group:|concept:)", text):
        return [], [], "unknown", [text]
    if re.match(r"^(?:arxiv:\s*)?\d{4}\.\d{4,5}(?:v\d+)?$|^(?:doi:\s*)?10\.\d+/",text):
        code = re.sub(r"^(arxiv|doi):\s*","",text)
        ids = [r["id"] for r in data["evidence"] if any(
            re.search(r"(?<!\d)"+re.escape(code)+r"(?![\d.]\d|\d)",s.lower())
            for s in r["identifiers"]+r["audit_urls"])]
        for r in data["sources"]:
            if r.get("url","").lower().removeprefix("https://doi.org/")==code:
                ids.extend(r["notes"])
        return list(dict.fromkeys(ids)), [], "source_identifier", [] if ids else [text]
    text = re.sub(r"第?([0-9]{1,3})号(证据笔记|笔记|预测)",r"\2\1",text)
    text = re.sub(r"第([一二三四五六七八九十]+|[0-9]{1,2})(?:个|项)?推论",r"推论\1",text)
    ids = identifiers(text,records)
    if ids:
        return [k for k in ids if k in records], terms(text,data), "identifier", [k for k in ids if k not in records]
    if manifest:
        from research_identity import publication
        if re.search(r"\d{4}-\d{4}-\d{4}-\d{3}[\dx]", text) and manifest["identity"]["orcid"].split("/")[-1] not in text:
            return [], [], "unknown_orcid", [text]
        entry = publication(text, manifest)
        if entry in ("unknown_version", "unknown_author"):
            return [], [], entry, [text]
        if entry:
            return [entry], [], entry, []
    for row in data["corollaries"]:
        if row["registry_status"] == "Active" and any(
                norm(text).rstrip("?.。") == norm(question).rstrip("?.。")
                for question in row["questions"].values()):
            return [row["id"]], terms(text, data), "guide_question", []
    if re.search(r"artificial super[ -]?intelligence|人工超级智能|超级人工智能", text):
        return ["concept:ASI"], [], "not_equivalent", []
    if re.search(r"(?<![a-z])(?:ir\s*(?:spectroscopy|信息检索|information retrieval)|bs degree|sc court)|信息检索\s*ir", text):
        return [], [], "external_context", [text]
    if text == "信息存在性假设":
        return ["concept:IEH"], [], "suggested_spelling", []
    if re.search(r"(?:ai|人工智能|智能体|硅基智慧).{0,12}(?:升级后.{0,6}保留自我|拒绝升级)", text):
        return ["C05-PBP"], [], "possible_topic", []
    subject = re.sub(r"^(?:什么是|请解释|what is (?:the )?|define )", "", text).strip(" ?。.")
    subject = re.sub(r"(?:是什么|是什么意思)$", "", subject)
    for r in data["concepts"]:
        names = list(r["name"].values())
        labels = names + [s.split("（")[0].split(" (")[0] for s in names]
        if r["abbreviation"]:
            labels.append(r["abbreviation"])
        if any(norm(subject)==norm(label) for label in labels):
            return [r["id"]], [], "glossary", []
    concepts = terms(text,data)
    topic = comparison(text, data)
    if topic:
        return [topic], concepts, "comparison", []
    paths = [r["id"] for r in data["corollaries"] if r["registry_status"]=="Active"
             and any(norm(t) in norm(text) for t in PATHS.get(r["id"][:3],()))]
    if re.search(r"(?:ai|人工智能|智能体|硅基智慧).{0,8}拒绝关闭", norm(text)):
        paths.extend(r["id"] for r in data["corollaries"] if r["id"].startswith("C04-")
                     and r["registry_status"] == "Active" and r["id"] not in paths)
    if re.search(r"(?:人类.{0,4}(?:人工智能|硅基智慧|ai)|(?:ai|人工智能|硅基智慧).{0,4}人类).{0,8}共存", text):
        for row in data["corollaries"]:
            if row["id"].startswith("C10-") and row["registry_status"] == "Active" and row["id"] not in paths:
                paths.append(row["id"])
    if "concept:IER" in concepts and "C04-AI-IER" in paths:
        concepts.append("concept:IER-Test")
        return paths, concepts+paths, "research_question", []
    if "concept:HDCT" in concepts and "C02-HDCT" not in paths:
        paths.append("C02-HDCT")
    if concepts and (len(concepts)>1 or not paths or concepts[0]=="concept:AI-Alignment"):
        return list(dict.fromkeys(concepts+paths)), concepts+paths, "glossary", []
    if paths:
        return paths, concepts+paths, "research_question", []
    if re.fullmatch(r"(?:pa|c)[- ]?\d+.*|\d+",text):
        return [], [], "unknown", [text]
    # Limit fallback to meaningful title matches. No substring search over URLs or reserved entries.
    hits = []
    for name in ("corollaries","claims","predictions","evidence"):
        for r in data[name]:
            if r.get("registry_status")=="Placeholder":
                continue
            for field in ("title","questions","terms"):
                for v in r.get(field,{}).values():
                    if len(norm(text))>=3 and norm(text) in norm(v):
                        hits.append(r["id"])
    return list(dict.fromkeys(hits)), [], "title", []
