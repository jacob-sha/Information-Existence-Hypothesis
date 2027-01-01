"""Verify a complete IEH snapshot without a network. Optional PA checkout for replay."""
import argparse
import research_formal as formal
import build_research_index as source
import json
import re
import sys
from pathlib import Path
from build_research_index import (ROOT, DATA, PA, MAIN, TYPES, FORMAT, LANG, INDEX, GUIDE,
    require, files, digest, encode, git, CID, SUB, read_public)

RELATIONS = set(formal.REL) | set(("analysis_of theory_link mentions_term listed_for primary_claim original_corollary "
                 "primary_mapping supporting_mapping related_mapping research_context reference "
                 "audit_source shares_scope reports_event does_not_establish supports weakens "
                 "counterevidence_to prerequisite_for tests").split())


def verify_sources(data, coverage, docs, pa):
    """Check meaning-bearing fields against the authoritative files, not another summary."""
    graph = source.Graph()
    source.concepts(graph, docs)
    source.theory(graph, docs)
    archive = source.claim_tables(graph, docs)
    if pa is not None:
        source.predictions(graph, pa)
        source.review_scopes(graph, docs)
    else:
        # Only the archived PA fields are available offline. Check mappings against roles below.
        for record in data["predictions"]:
            graph.data["predictions"][record["id"]] = record
    cross = source.evidence(graph, docs, archive)
    require(source.datasets(graph, docs, cross)==coverage,"Coverage or codebook drift")
    for kind in TYPES:
        actual = {v["id"]:v for v in data[kind]}
        if kind=="relationships":
            actual = {k:v for k,v in actual.items() if v["relation"] not in formal.REL}
        if kind=="relationships" and pa is None:
            actual = {k:v for k,v in actual.items() if not v["relation"].endswith("_mapping")}
        expected = graph.data[kind]
        for key in actual.keys() | expected.keys():
            require(actual.get(key)==expected.get(key), "Source mismatch "+kind+" "+key)


def validate(data, coverage, docs=None, pa=None):
    by_id={}
    formal.validate_graph(data)
    for kind in data:
        require(data[kind], "Empty dataset "+kind)
        for row in data[kind]:
            key=row["id"]
            require(key and key not in by_id, "Duplicate or missing ID "+str(key))
            by_id[key]=row
            require(row["basis"],"Missing provenance "+key)
            for field in ("title","name","assessment","definition","assessments","test_and_limits","statement","falsification"):
                if field in row:
                    require(set(row[field])==set(LANG) and all(row[field].values()),key+" bilingual drift")
    for k in ("claims","predictions","evidence"):
        require(len(data[k])==coverage["current"][k],"Coverage mismatch "+k)
    require(coverage["historical"]["date"]<coverage["coverage_through"],"Historical snapshot presented as current")
    require(coverage["note_links"]==sum(len(c["notes"]) for c in data["claims"]),"Link count")
    require(coverage["items_without_note_links"]==sum(not c["notes"] for c in data["claims"]),"Empty count")
    for c in data["claims"]:
        require(re.fullmatch(SUB,c["id"]) and c["parent"] in by_id,c["id"])
        require(not re.search(r"active|confirmed by registration|已激活",str(c["assessment"]),re.I),"Active is not support")
        require(all(c["id"] in by_id[k]["claims"] for k in c["notes"]),"Reverse link "+c["id"])
    for r in data["relationships"]:
        require(r["source"] in by_id and r["target"] in by_id and r["relation"] in RELATIONS,r["id"])
        require(r["id"].startswith(r["source"]+"/"+r["relation"]+"/"+r["target"]), "Edge ID drift")
        if r["relation"] in {"supports","weakens","counterevidence_to","prerequisite_for","tests"}:
            require(r.get("reviewed_evidence") and r.get("limit") and r["basis"]!="Active","Unreviewed polarity")
    for n in data["evidence"]:
        require(re.fullmatch(r"\d{3}",n["id"]) and n["primary_claim"] in n["claims"],n["id"])
        require(set(n["source_ids"])<=by_id.keys() and len(set(n["source_ids"]))==len(n["source_ids"]),n["id"])
        require(all(n["id"] in by_id[k]["notes"] for k in n["claims"]),n["id"])
    for group in data["sources"]:
        if group["kind"]=="event":
            require(group["event_count"]==1 and len(set(group["reports"]))==len(group["reports"]),"Duplicate event")
        require(all(k in by_id for k in group["notes"]),group["id"])
    require(by_id["group:052"]["kind"]=="event" and
            set(by_id["group:052"]["reports"])==set(by_id["052"]["audit_urls"]),"052 incident drift")
    for claim in data["claims"]:
        for lang in LANG:
            loc=claim["basis"][lang]
            require(re.fullmatch("IEH_EVIDENCE_MATRIX_"+lang.upper()+r"\.md#L[1-9]\d*",loc),
                    "Invalid claim citation "+claim["id"])
    for ref in data["sources"]:
        if ref["kind"]=="reference":
            require(ref["id"]=="url:"+digest(ref["url"].encode())[:20], "URL identity drift")
            require(set(ref["basis"])==set(ref["notes"]), "Source locator drift")
    edges={(r["source"],r["relation"],r["target"]) for r in data["relationships"]}
    for n in data["evidence"]:
        key=n["id"]
        require(set(n["source_ids"])=={v["id"] for v in data["sources"]
                if v["kind"]=="reference" and key in v["notes"]}, "Source reverse index "+key)
        require(set(n["groups"])=={v["id"] for v in data["sources"]
                if v["kind"]!="reference" and key in v["notes"]}, "Shared scope drift "+key)
        require(set(n["audit_urls"])<={by_id[k]["url"] for k in n["source_ids"]},"Audit URL "+key)
        for k in n["source_ids"]:
            role="audit_source" if by_id[k]["url"] in n["audit_urls"] else "reference"
            require((key,role,k) in edges,"Source edge "+key)
    for r in data["predictions"]:
        for role in source.ROLE:
            require(set(r["roles"][role])=={dst for src,rel,dst in edges
                    if src==r["id"] and rel==role+"_mapping"},"Prediction mapping "+r["id"])
        require(len(r["falsification"]["zh"])==len(r["falsification"]["en"]), "Test count drift")
        require(r["declared_window"] in (None,r["window"]),"Prediction window drift")
    if docs is not None:
        verify_sources(data,coverage,docs,pa)
        for q in docs:
            if q==GUIDE or q.startswith(("IEH_EVIDENCE_MATRIX","RESEARCH_OVERVIEW")):
                ids=re.findall('<a id="([^"]+)"',docs[q])
                require(len(ids)==len(set(ids)),"Duplicate anchor "+q)
                anchors=("directory-guide repository-index shared-sources legacy-terms mapping-guide note-template cite-note"
                         if q==GUIDE else "claims predictions reverse sources snapshot" if "MATRIX" in q else "cite")
                require(set(anchors.split())<=set(ids),"Broken anchor "+q)
                if q.startswith("RESEARCH"):
                    for fragment in re.findall(r"\]\(#([^)]+)\)",docs[q]):
                        require(fragment in ids,"Broken question anchor "+fragment)
        for c in data["corollaries"]:
            if c["registry_status"]=="Active":
                for l in LANG:
                    require(c["chapter"][l].startswith(l+"/") and c["chapter"][l] in docs,c["id"])
        if pa is not None:
            for record in data["predictions"]:
                require('id="'+record["id"].lower()+'"' in pa[INDEX],"Broken PA anchor "+record["id"])
    require(not re.search(rb"(?i)(file:///|[a-z]:\\\\(?:users|github|desktop)\\\\|/users/[^/]+/|ghp_[a-z0-9]{30}|github_pat_|-----BEGIN PRIVATE KEY)",encode(data)),"Private data indicator")


def contract(folder,manifest,data):
    # The schema uses a small subset of JSON Schema. Check these constraints offline.
    specs=json.loads((folder/"schema.json").read_bytes())["$defs"]
    kinds={str:"string",dict:"object",list:"array",bool:"boolean",int:"integer",type(None):"null"}
    for name,rows in [("manifest",[manifest]),*data.items()]:
        spec=specs[name] if name=="manifest" else specs[name]["items"]
        for row in rows:
            require(set(spec["required"])<=row.keys(),"Missing fields "+name)
            for k,v in row.items():
                f=spec["properties"][k]
                types=f["type"]
                require(kinds[type(v)] in ([types] if isinstance(types,str) else types),name+"."+k)
                if "required" in f:require(set(f["required"])<=v.keys(),"Missing languages "+k)
                if "enum" in f:require(v in f["enum"],"Invalid "+k)
                if "minLength" in f:require(len(v)>=f["minLength"],"Empty "+k)
    require(manifest["author"]=="Jacob Sha" and manifest["languages"]==list(LANG),"Attribution or language drift")
    from research_identity import valid_orcid, validate_editions
    validate_editions(manifest["identity"]["editions"])
    info = manifest["identity"]
    require(valid_orcid(info["orcid"]), "Invalid ORCID")
    require(info["given"] + " " + info["family"] == manifest["author"], "Author mismatch")
    require(info["release"]["version"] == manifest["released_version"], "Release mismatch")
    for key,repo in [("main",MAIN),("predictions",PA),("formalization",formal.REPO)]:
        origin=manifest["origins"][key]
        require(origin["repository"]==repo and re.fullmatch("[a-f0-9]{40}",origin["commit"]),"Invalid origin")
    for paper in data["formalizations"]:
        require(paper["author"] == manifest["author"] and paper["orcid"] == info["orcid"], "Paper attribution")
    dirty=any(origin["dirty"] for origin in manifest["origins"].values())
    require(manifest["status"]==("local_preview" if dirty else "committed_inputs"),"Preview status mismatch")


def load(folder=DATA):
    def obj(name):
        raw=(folder/name).read_bytes()
        return json.loads(raw),digest(raw)
    manifest,_=obj("ieh-manifest.json")
    require(manifest["format_version"]==FORMAT,"Unsupported format")
    # Only the audited additive migration may read the preceding snapshot.
    schema_hash = obj("schema.json")[1]
    migration = (manifest["schema_sha256"], schema_hash) == (
        "1a7cdf6c23d8f1d5eb01e557f9e68a59c125e3ee169ad0465040c1edefb853cd",
        "882b3fd7535926abc570f3bb6768de2f24127582d38cba2cdb4351fe557fc527")
    # Optional, line-addressed evidence mentions. No other schema drift is allowed.
    migration = migration or (manifest["schema_sha256"], schema_hash) == (
        "882b3fd7535926abc570f3bb6768de2f24127582d38cba2cdb4351fe557fc527",
        "a9af6e57776ccb75735a930e62941dd1bf4a062fa02d2d7658621576364b46fb")
    require(schema_hash == manifest["schema_sha256"] or migration, "Schema changed")
    data={}
    for k in TYPES + formal.KINDS:
        spec=manifest["datasets"][k]
        require(spec["path"]==k+".json","Unexpected file path")
        data[k],sha=obj(spec["path"])
        require(spec["sha256"]==sha and spec["records"]==len(data[k]),"Checksum or count mismatch "+k)
    contract(folder,manifest,data)
    validate(data,manifest["coverage"])
    import research_metrics
    research_metrics.verify(folder,manifest,data)
    return manifest,data


def fresh(main, manifest, prediction=False):
    from research_identity import verify_metadata
    texts=files(main,prediction)
    if not prediction:
        verify_metadata(main, manifest, texts)
    expected=manifest["origins"]["predictions" if prediction else "main"]["files"]
    require({q:digest(s.encode()) for q,s in texts.items()}==expected,"Stale inputs "+str(main.name))
    return texts


def check(root,folder,pred=None):
    manifest,data=load(folder)
    docs=fresh(root,manifest)
    pa=fresh(pred,manifest,True) if pred else None
    validate(data,manifest["coverage"],docs,pa)
    import research_metrics as metrics
    saved=metrics.verify(folder,manifest,data,pa)
    for lang,name in metrics.VIEWS.items():
        require((root/name).read_bytes().replace(b"\r\n",b"\n")==metrics.render(saved,data,lang),"Metrics view drift "+name)
    if pa:
        formal.replay(root.parent/formal.REPO, manifest, data)
        require(git(pred,"rev-parse","HEAD")==manifest["origins"]["predictions"]["commit"],"Prediction SHA changed")

    for l,name in zip(LANG,("README.md","README_EN.md")):
        text=read_public(root,name)
        for c in data["corollaries"]:
            if c["registry_status"]=="Active":
                require('id="'+c["id"].lower()+'"' in text,"Missing chapter anchor "+c["id"])
    print("OK",manifest["status"],manifest["coverage"]["current"],
          "PA + formalization replay" if pa else "offline PA + formalization snapshots; upstream freshness unknown",
          manifest["origins"]["predictions"]["commit"])


def self_test(pred=None):
    """Inject faults in memory. Leave the public snapshot and both repositories intact."""
    import copy
    import tempfile
    manifest,data=load()
    docs=fresh(ROOT,manifest)
    def reject(case,fn):
        try:
            fn()
        except (KeyError,ValueError,FileNotFoundError):
            print("Rejected",case)
            return
        raise ValueError("Fault not detected: "+case)
    for case,mutate in [
        ("missing ID",lambda d:d["concepts"][0].pop("id")),
        ("duplicate ID",lambda d:d["concepts"].append(d["concepts"][0])),
        ("broken relationship",lambda d:d["relationships"][0].update(target="missing")),
        ("event counted twice",lambda d:next(v for v in d["sources"] if v["id"]=="group:052").update(event_count=2)),
        ("registration as evidence",lambda d:d["claims"][0]["assessment"].update(en="Active")),
        ("bilingual mismatch",lambda d:d["concepts"][0]["definition"].pop("en"))]:
        changed=copy.deepcopy(data)
        mutate(changed)
        reject(case,lambda:validate(changed,manifest["coverage"],docs))
    def by_id(dataset,key):
        return next(r for r in changed[dataset] if r["id"]==key)
    for case,mutate in [
        ("wrong English definition",lambda:by_id("concepts","concept:IE")["definition"].update(
            en=by_id("concepts","concept:IER")["definition"]["en"])),
        ("lost source",lambda:by_id("evidence","052").update(source_ids=[])),
        ("lost shared scope",lambda:by_id("evidence","054").update(groups=[])),
        ("changed reference",lambda:next(r for r in changed["sources"] if r["kind"]=="reference").update(
            url="https://example.org/changed")),
        ("wrong matrix citation",lambda:by_id("claims","C05-PBP.b")["basis"].update(
            zh="IEH_EVIDENCE_MATRIX_ZH.md#L1"))]:
        changed=copy.deepcopy(data)
        mutate()
        reject(case,lambda:validate(changed,manifest["coverage"],docs))
    if pred is not None:
        pa=files(pred,True)
        changed=copy.deepcopy(data)
        by_id("predictions","PA-12")["window"]="invalid"
        reject("altered window",lambda:validate(changed,manifest["coverage"],docs,pa))
        for key, field, value in (("PA-08","stage",None),("PA-11","original_window","2026–2035"),
                                  ("PA-06","subwindows",[]),("PA-04","review_scope",{})):
            changed=copy.deepcopy(data)
            by_id("predictions",key)[field]=value
            reject("altered "+field,lambda:validate(changed,manifest["coverage"],docs,pa))
    from research_search import resolve
    for concept in data["concepts"]:
        for lang,prefix in zip(LANG,("什么是","What is ")):
            name=concept["name"][lang].split("（")[0].split(" (")[0]
            require(resolve(prefix+name+"?",data)[0][:1]==[concept["id"]],"Term routing "+name)
    for question,expected in [("信息存在性与信息存在权有什么区别？","concept:IE"),
                              ("What would falsify PA-12?","PA-12"),("证据笔记052","052"),
                              ("Corollary V","C05-PBP"),("什么是 ASI？","concept:ASI")]:
        require(resolve(question,data)[0][:1]==[expected],"Search routing "+question)
    from query_ieh import lookup
    for row in data["corollaries"]:
        if row["registry_status"] == "Active":
            for lang in LANG:
                hit = lookup(row["questions"][lang], manifest, data, lang)
                require(hit["results"][0]["match"] == row["id"], "Guide question drift " + row["id"])
    info = manifest["identity"]
    for term, expected in [
            (manifest["author"], "author"), (info["account"], "author"),
            (info["orcid"], "author"), (info["orcid"].split("/")[-1], "author"),
            ("谁提出了信息存在性假说？", "author"), ("Who proposed IEH?", "author"),
            ("IEH v" + manifest["released_version"], "release"),
            ("Jacob Sha PA-12", "identifier"), ("IR spectroscopy", "external_context"),
            ("artificial superintelligence", "not_equivalent"), ("人工超级智能", "not_equivalent")]:
        require(lookup(term, manifest, data)["match_mode"] == expected, "Identity routing " + term)
    for lang in LANG:
        for label in (manifest["titles"][lang], info["short_titles"][lang]):
            result = lookup(label, manifest, data, lang)
            require(result["match_mode"] in ("work", "release"), "Book routing " + label)
    for bad_query in ("IEH v999.999", "IEH by Unknown Author", "0000-0000-0000-0000"):
        require(not lookup(bad_query, manifest, data)["results"], "False attribution " + bad_query)
    release = info["release"]
    cited = lookup("IEH v" + release["version"], manifest, data, "en")
    require(cited["work"] == release["title"] and cited["selected_edition"]["version"] == release["version"], "Release drift")
    for field in ("titles", "released_version", "preparation", "author", "identity"):
        altered = copy.deepcopy(manifest)
        altered[field] = "invalid"
        reject("changed " + field, lambda: fresh(ROOT, altered))
    for field in ("orcid", "release", "account", "theory_names"):
        altered = copy.deepcopy(manifest)
        altered["identity"][field] = "invalid"
        reject("changed identity " + field, lambda: fresh(ROOT, altered))
    stale=copy.deepcopy(manifest["coverage"])
    stale["current"]=stale["historical"]
    reject("historical baseline as current",lambda:validate(data,stale,docs))
    bad=dict(docs)
    bad[GUIDE]=bad[GUIDE].replace('id="repository-index"','id="bad"')
    reject("broken anchor",lambda:validate(data,manifest["coverage"],bad))
    with tempfile.TemporaryDirectory() as tmp:
        reject("missing prediction input",lambda:files(Path(tmp),True))
        reject("no snapshot",lambda:load(Path(tmp)))
    require(load()==(manifest,data),"Snapshot changed during checks")
    print("OK self-test")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--predictions-repo",type=Path)
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    try:
        check(ROOT,DATA,args.predictions_repo)
        if args.self_test:self_test(args.predictions_repo)
    except Exception as e:
        print("Snapshot check failed:",e,file=sys.stderr)
        sys.exit(1)
