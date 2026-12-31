"""Declared paper-level mappings. No evidence ratings inferred from mathematics."""
import json
import re
from urllib.parse import quote
from build_research_index import MAIN, LANG, require, provenance, read_public

REPO = MAIN + "-Formalization"
KINDS = ("formalizations", "formalization-claims")
REL = ("has_entry", "cites_corollary", "references_claim", "related_prediction", "cites_paper")
WARNING = {"zh": "按论文版本、章节和条目性质引用。数学推导不等于实证验证，论文关联不逐条继承。",
           "en": "Cite the paper version, section and stated status. Paper links are contextual, not proof of empirical support."}


def pair(v):
    require(set(v) == {"ZH","EN"} and all(v.values()), "Incomplete formalization translation")
    return {k:v[k.upper()] for k in LANG}


def project(root, data, identity):
    files = {}

    def get(path):
        require(re.fullmatch(r"[\w./-]+", path) and not path.startswith("/") and ".." not in path,
                "Invalid paper path")
        files[path] = read_public(root, path)
        return files[path]

    catalog = json.loads(get("machine-readable/series.json"))
    who = {"author":"Jacob Sha", "orcid":identity["orcid"]}
    codes = {r["id"][:3]:r["id"] for r in data["corollaries"]}
    predictions = {r["id"]:r for r in data["predictions"]}
    papers, entries = [], []
    for item in catalog["articles"]:
        key, file = item["id"], item["record"]
        doc = json.loads(get(file))
        require(re.fullmatch(r"IEH-F\d{2,}", key) and all(
            doc[k] == item[k] for k in ("id","version","documents","title","peer_reviewed","ai_assisted")
        ), "Series mismatch " + key)
        require(all(doc[k] == catalog[k] == v for k,v in who.items()), "Author drift " + key)
        cff = get(item["cff"])
        require(all(v in cff for v in (who["orcid"], "family-names: Sha", "given-names: Jacob",
                                       "version: " + item["version"], item["title"]["EN"])), "CFF drift " + key)
        pa = item["prediction"]
        snapshot = doc.get("prediction") or doc["evidence"][pa]
        window = snapshot["window"]
        if isinstance(window, list):
            window = "–".join(map(str, window))
        require(pa in doc["sources"] and snapshot.get("id", pa) == pa and
                window == predictions[pa]["window"], "Check prediction window " + key)
        matrix = doc.get("evidence_ids", [k for k in doc.get("evidence", {}) if k != pa])
        cor = [codes[k] if len(k)==3 else k for k in doc["sources"] if re.fullmatch(r"C\d\d(?:-[A-Z0-9-]+)?", k)]
        cited = ["IEH-"+k for k in doc["sources"] if re.fullmatch(r"F\d{2,}", k)]
        papers.append(dict(id=key, version=item["version"], title=pair(item["title"]),
                           basis=pair(doc["documents"]), keywords=pair(item["keywords"]),
                           record=file, cff=item["cff"], peer_reviewed=item["peer_reviewed"],
                           ai_assisted=item["ai_assisted"], manuscript_type=doc["type"],
                           prediction=pa, prediction_snapshot=snapshot, matrix=matrix,
                           corollaries=cor, cited_papers=cited, entries=list(doc["claims"]), **who))
        texts = {l:get(q) for l,q in papers[-1]["basis"].items()}
        for field in ("history", "aliases", "search_terms", "display_order", "context_links"):
            papers[-1][field] = doc[field]
        for term in doc["search_terms"]:
            require(term["sections"] and all(t.count('id="'+anchor+'"') == 1
                    for t in texts.values() for anchor in term["sections"]), "Invalid topic anchor "+key)
        for code, row in doc["claims"].items():
            sections = row["sections"]
            require(re.fullmatch(key[4:]+r"-[MDC][1-9]\d*", code) and sections and
                    all(t.count('id="'+s+'"') == 1 for s in sections for t in texts.values()),
                    "Bad entry or section " + code)
            entries.append(dict(id=code, paper=key, sections=sections,
                                basis={l:q+"#"+sections[0] for l,q in papers[-1]["basis"].items()},
                                **{k:pair(v) for k,v in row.items() if k != "sections"}))
    return files, dict(zip(KINDS, (papers, entries)))


def extract(root, data, identity):
    files, records = project(root, data, identity)
    return provenance(root, files, REPO), records


def edges(data):
    for paper in data[KINDS[0]]:
        for relation, targets in zip(REL, (paper["entries"], paper["corollaries"], paper["matrix"],
                                          [paper["prediction"]], paper["cited_papers"])):
            for target in targets:
                yield dict(id="/".join((paper["id"], relation, target)), source=paper["id"],
                           target=target, relation=relation, limit="paper_context_only_no_empirical_support",
                           scope="paper", basis=paper["record"])


        for code, ctx in sorted(paper.get("context_links", {}).items()):
            for kind, relation in (("theory", "references_claim"), ("predictions", "related_prediction")):
                for target in ctx[kind]:
                    yield dict(id="/".join((code, relation, target)), source=code, target=target,
                               relation=relation, scope="entry", basis=paper["record"],
                               limit="related_only_no_empirical_support")


def validate_graph(data):
    if KINDS[0] not in data:
        require(not any(e["relation"] in REL for e in data["relationships"]), "Missing paper dataset")
        return
    rows = {r["id"]:r for name in data if name != "relationships" for r in data[name]}
    for paper in data[KINDS[0]]:
        if "context_links" not in paper:  # frozen pre-migration snapshot
            require(not {"aliases","history","search_terms","display_order"}.intersection(paper),
                    "Missing entry mappings")
            continue
        codes = set(paper["entries"])
        require(set(paper["context_links"]) == codes, "Incomplete entry mappings")
        for code, ctx in paper["context_links"].items():
            require(ctx["role"] in ("historical_only", "related_only") and
                    (ctx["role"] == "historical_only") == (not ctx["theory"] and not ctx["predictions"]),
                    "Invalid entry context "+code)
        numbers = paper["display_order"]
        if numbers:
            require(set(numbers) == {k for k in codes if "-M" in k} and
                    sorted(numbers.values()) == list(range(1,len(numbers)+1)), "Invalid display order")
        for t in paper["search_terms"]:
            require(all(t[lang.upper()].strip() for lang in LANG) and t["sections"]
                    and set(t["related_ids"]) <= codes and all(
                    paper["context_links"][k]["role"] == "related_only" for k in t["related_ids"]),
                    "Invalid topic mapping")
    expected = list(edges(data))
    require([e for e in data["relationships"] if e["relation"] in REL] == expected,
            "Formalization relationship drift")
    require(len(set(e["id"] for e in expected)) == len(expected), "Duplicate formalization edge")
    for e in expected:
        target = rows[e["target"]]
        require(("paper" in target and target["paper"] == e["source"]) if e["relation"] == "has_entry"
                else {"references_claim":"assessment","related_prediction":"roles",
                      "cites_corollary":"registry_status","cites_paper":"entries"}[e["relation"]] in target,
                "Invalid formalization target " + e["id"])
    for row in data[KINDS[1]]:
        parent = rows[row["paper"]]
        require(row["id"] in parent["entries"] and row["sections"] and
                row["id"].startswith(parent["id"][4:]+"-") and
                row["basis"] == {l:q+"#"+row["sections"][0] for l,q in parent["basis"].items()},
                "Orphan entry or stale citation")
        for field in ("claim","status","counterevidence","scope"):
            if field in row:
                require(set(row[field]) == set(LANG) and all(row[field].values()), "Missing translation")


def replay(root, manifest, data):
    origin, projected = extract(root, data, manifest["identity"])
    require(origin == manifest["origins"]["formalization"], "Formalization checkout changed")
    require(all(data[k] == projected[k] for k in KINDS), "Formalization source mismatch")


def records(data):
    return {r["id"]:r for k in KINDS for r in data.get(k, [])}


def topic_match(text, paper):
    from research_search import clean
    topic = re.sub(r"数学推导|数学推演|数学形式化|formalization|mathematical (?:derivation|analysis)",
                   "", clean(text), flags=re.I)
    term = topic.strip(" :：?？的")
    for item in paper.get("search_terms", []):
        if any(term == clean(item[l.upper()]) or
               (topic != clean(text) and len(term) >= 4 and item[l.upper()].startswith(term))
               for l in LANG):
            return item


def former_version(text, paper):
    """Resolve only exact former identifiers. Reused paths refer to the current paper."""
    from research_search import clean
    alias = paper.get("aliases", {})
    names = [*alias.get("title", {}).values(), alias.get("bibtex_key", "")]
    for path in alias.get("documents", {}).values():
        if path not in paper["basis"].values():
            names.extend((path, path.split("/")[-1]))
    key = clean(text)
    if any(key == clean(name) for name in names if name):
        return alias["version"]
    for version, draft in alias.get("earlier", {}).items():
        path = draft["document"]
        if key in (clean(draft["title"]), clean(path), clean(path.split("/")[-1])):
            return version


def route(query, data):
    from research_search import clean
    text = query.strip()
    table = records(data)
    for paper in data.get(KINDS[0], []):
        if clean(text) in [clean(t) for t in paper["title"].values()]:
            return [paper["id"]], [], "formalization", []
        if clean(text) in [clean(q.split("/")[-1]) for q in paper["basis"].values()]:
            return [paper["id"]], [], "formalization", []
        if former_version(text, paper):
            return [paper["id"]], [], "formalization_alias", []
    tokens = re.findall(r"(?<![a-z0-9])(?:IEH-)?F\d+(?:-[a-z0-9-]+)?(?![a-z0-9])", text, re.I)
    if not tokens:
        # Keywords suggest papers only when the reader explicitly asks for mathematics.
        topic = re.sub(r"数学推导|数学推演|数学形式化|formalization|mathematical (?:derivation|analysis)", "", text, flags=re.I)
        if topic != text:
            term = topic.strip(" :：?？的")
            hits = [r["id"] for r in data.get(KINDS[0], []) if any(
                term.casefold() == v.casefold() for terms in r["keywords"].values() for v in terms)]
            if hits:
                return hits, [], "formalization_topic", []
        if topic == text and any(clean(text) == clean(v) for r in data.get("predictions", [])
                                 for kw in r.get("keywords", []) for v in kw.values()):
            return None
        for paper in data.get(KINDS[0], []):
            item = topic_match(text, paper)
            if item:
                return item["related_ids"] or [paper["id"]], [], "formalization_topic", []
        return None
    keys = []
    for token in tokens:
        raw = token.upper().removeprefix("IEH-")
        keys.append(raw if "-" in raw else "IEH-"+raw)
    missing = [k for k in keys if k not in table]
    if missing:
        return [], [], "unknown_formalization", missing
    versions = re.findall(r"(?<![a-z])v\d+(?:\.\d+)+", text, re.I)
    for key in keys:
        paper = table[table[key].get("paper", key)]
        if any(v.lower() != paper["version"].lower() for v in versions):
            return [], [], "unknown_version", versions
    return list(dict.fromkeys(keys)), [], "formalization", []


def citations(manifest, row, lang):
    origin = manifest["origins"]["formalization"]
    def link(loc):
        path = loc.split("#")[0]
        require(path in origin["files"], "Unknown formalization citation")
        if origin["dirty"]:
            return loc
        return f"https://github.com/jacob-sha/{REPO}/blob/{origin['commit']}/"+quote(loc,safe="/#")
    if "paper" in row:
        return {s:link(row["basis"][lang].split("#")[0]+"#"+s) for s in row["sections"]}
    return {"paper":link(row["basis"][lang]), "cff":link(row["cff"]), "metadata":link(row["record"])}


def context(key, row, edges):
    targets = {key, *row.get("claims", [])}
    return [e for e in edges if e["relation"] in REL and
            (e["target"] in targets or e["source"] == row.get("paper", key)
             or e["source"] == key)]
