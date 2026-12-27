"""Verify a complete IEH snapshot without a network. Optional PA checkout for replay."""
import argparse
import json
import re
import sys
from pathlib import Path
from build_research_index import (ROOT, DATA, PA, MAIN, TYPES, FORMAT, LANG, INDEX, GUIDE,
    require, files, digest, encode, compile_data, git, CID, SUB, read_public)

RELATIONS = set(("analysis_of theory_link mentions_term listed_for primary_claim original_corollary "
                 "primary_mapping supporting_mapping related_mapping research_context reference "
                 "audit_source shares_scope reports_event does_not_establish supports weakens "
                 "counterevidence_to prerequisite_for tests").split())


def validate(data, coverage, docs=None, pa=None):
    by_id={}
    for kind in TYPES:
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
    if docs is not None:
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
    for key,repo in [("main",MAIN),("predictions",PA)]:
        origin=manifest["origins"][key]
        require(origin["repository"]==repo and re.fullmatch("[a-f0-9]{40}",origin["commit"]),"Invalid origin")
    dirty=any(origin["dirty"] for origin in manifest["origins"].values())
    require(manifest["status"]==("local_preview" if dirty else "committed_inputs"),"Preview status mismatch")


def load(folder=DATA):
    def obj(name):
        raw=(folder/name).read_bytes()
        return json.loads(raw),digest(raw)
    manifest,_=obj("ieh-manifest.json")
    require(manifest["format_version"]==FORMAT,"Unsupported format")
    require(obj("schema.json")[1]==manifest["schema_sha256"],"Schema changed")
    data={}
    for k in TYPES:
        spec=manifest["datasets"][k]
        require(spec["path"]==k+".json","Unexpected file path")
        data[k],sha=obj(spec["path"])
        require(spec["sha256"]==sha and spec["records"]==len(data[k]),"Checksum or count mismatch "+k)
    contract(folder,manifest,data)
    validate(data,manifest["coverage"])
    return manifest,data


def fresh(main, manifest, prediction=False):
    texts=files(main,prediction)
    expected=manifest["origins"]["predictions" if prediction else "main"]["files"]
    require({q:digest(s.encode()) for q,s in texts.items()}==expected,"Stale inputs "+str(main.name))
    return texts


def check(root,folder,pred=None):
    manifest,data=load(folder)
    docs=fresh(root,manifest)
    pa=fresh(pred,manifest,True) if pred else None
    validate(data,manifest["coverage"],docs,pa)
    if pa:
        require(git(pred,"rev-parse","HEAD")==manifest["origins"]["predictions"]["commit"],"Prediction SHA changed")
        actual,coverage=compile_data(docs,pa)
        require(actual==data and coverage==manifest["coverage"],"Replay mismatch")
    for l,name in zip(LANG,("README.md","README_EN.md")):
        text=read_public(root,name)
        for c in data["corollaries"]:
            if c["registry_status"]=="Active":
                require('id="'+c["id"].lower()+'"' in text,"Missing chapter anchor "+c["id"])
    print("OK",manifest["status"],manifest["coverage"]["current"],
          "PA replay" if pa else "offline PA snapshot; upstream freshness unknown",
          manifest["origins"]["predictions"]["commit"])


def self_test():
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
        if args.self_test:self_test()
    except Exception as e:
        print("Snapshot check failed:",e,file=sys.stderr)
        sys.exit(1)
