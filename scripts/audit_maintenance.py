"""Disposable maintenance rehearsals. Never modify source checkouts or register research."""
import json
from pathlib import Path
import re
import tempfile

import build_research_index as b
import check_research_index as check
import research_formal as formal
import research_review as review
from build_research_index import require


def rejected(label, fn):
    try:
        fn()
    except (ValueError, KeyError, FileExistsError, FileNotFoundError):
        print("Rejected", label)
        return
    raise ValueError("Unexpected acceptance " + label)


def register(docs, pa, data):
    # Duplicate a pair only in RAM, assigning fresh filenames, mappings and current counts.
    seed = data["predictions"][-1]
    old = seed["id"]
    key = "PA-%02d" % (1+max(int(x["id"][3:]) for x in data["predictions"]))
    def rename(text):
        return text.replace(old,key).replace(old.lower(),key.lower())
    archive = dict(pa)
    for path in ["metadata/"+old+".json",*seed["files"].values()]:
        archive[rename(path)] = (pa[path].replace(old,key,1) if path.endswith(".md")
                                 else rename(pa[path]))
    lines = []
    for line in pa[b.INDEX].splitlines():
        if line.startswith("| C") and "](" in line:
            link = f"[{old}](#{old.lower()})"
            line = line.replace(link,link+", "+rename(link))
        lines.append(line)
        if line.startswith(('| <a id="'+old.lower()+'"', '| ['+old+'](')):
            lines.append(rename(line))
    tail=pa[b.INDEX].split('<a id="progress-'+old.lower()+'"></a>')[-1]
    archive[b.INDEX]="\n".join(lines)+"\n\n"+'<a id="progress-'+key.lower()+'"></a>'+rename(tail)
    updated = docs.copy()
    size = len(data["predictions"])
    for lang in b.LANG:
        path = "IEH_EVIDENCE_MATRIX_"+lang.upper()+".md"
        updated[path]=re.sub(r"(?m)^(\*\*(?:Coverage through|当前覆盖).*?)\b"+str(size)+
                             r"(?= (?:predictions|项预测))",lambda m:m[1]+str(size+1),docs[path],count=1)
    rows, coverage=b.compile_data(updated,archive)
    check.validate(rows,coverage,updated,archive)
    require(len(rows["predictions"])==size+1 and key in {r["id"] for r in rows["predictions"]},
            "Prediction fixture lost")
    rejected("one missing language",lambda:b.compile_data(updated,{
        k:v for k,v in archive.items() if k!=rename(seed["files"]["en"])}))
    rejected("stale bilingual coverage",lambda:b.compile_data(docs,archive))
    print("OK disposable prediction",key,"and reverse mapping")


def paper(root, data, manifest, temp):
    # Read the real catalog through the normal adapter. Only copy its public inputs.
    for name in manifest["origins"]["formalization"]["files"]:
        path=temp/name
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes((root/name).read_bytes())
    catalog=temp/"machine-readable/series.json"
    series=json.loads(catalog.read_bytes())
    seed=series["articles"][-1]
    old=seed["id"][4:]
    key="F%02d" % (max(int(x["id"][5:]) for x in series["articles"])+1)
    def clone(item):
        return json.loads(json.dumps(item).replace(old,key))
    row=clone(seed)
    row["record"]="machine-readable/IEH-"+key+".json"
    row["cff"]="citations/IEH-"+key+".cff"
    row["documents"]={l:"formalization/IEH-"+key+"-"+l+".md" for l in ("ZH","EN")}
    doc=clone(json.loads((temp/seed["record"]).read_bytes()))
    doc["documents"]=row["documents"]
    for l,path in row["documents"].items():
        (temp/path).write_bytes((temp/seed["documents"][l]).read_bytes())
    (temp/row["cff"]).write_bytes((temp/seed["cff"]).read_bytes())
    record=temp/row["record"]
    record.write_bytes(b.encode(doc))
    series["articles"].append(row)
    catalog.write_bytes(b.encode(series))
    def project():
        return formal.project(temp,data,manifest["identity"])[1]
    projected=project()
    sample=dict(data,**projected)
    sample["relationships"]=[e for e in data["relationships"] if e["relation"] not in formal.REL]
    sample["relationships"].extend(formal.edges(sample))
    formal.validate_graph(sample)
    require(formal.route("IEH-"+key,sample)[0]==["IEH-"+key],"New paper not searchable")
    doc["orcid"]="wrong"
    record.write_bytes(b.encode(doc))
    rejected("wrong new paper ORCID",project)
    doc["orcid"]=manifest["identity"]["orcid"]
    next(iter(doc["claims"].values()))["sections"]=["missing"]
    record.write_bytes(b.encode(doc))
    rejected("missing section",project)
    print("OK disposable paper",key,"and section import")


def exercise(docs,pa,data,manifest,added,revision):
    rows,coverage=b.compile_data(added,pa)
    rows.update({k:data[k] for k in formal.KINDS})
    import research_metrics as metrics
    import copy
    direct=metrics.pairs(data,pa)
    before=metrics.compute(data,manifest,direct)
    after=metrics.compute(rows,dict(manifest,coverage=coverage),metrics.pairs(rows,pa))
    require(after["counts"]["evidence"]==before["counts"]["evidence"]+1 and
            after["prediction_note_pairs"]==direct,"Note intake changed direct citations")
    delta_sources=review.channel_changes({"note_ids":["001"],"external_urls_vii":["old"]},
                                        {"note_ids":["001","002"],"external_urls_vii":["new"]})
    require(delta_sources["note_ids"]==dict(added=["002"],removed=[]) and
            delta_sources["external_urls_vii"]==dict(added=["new"],removed=["old"]),"Channel drift")
    bad=dict(pa)
    bad[b.INDEX]=bad[b.INDEX].replace("**Original** ","**Dropped** ",1)
    rejected("missing English progress",lambda:b.compile_data(docs,bad))
    bad=dict(pa)
    path=data["predictions"][0]["files"]["en"]
    bad[path]=bad[path].replace("## VII. ","## VII. [test](https://example.org/test) ",1)
    rejected("external reference mismatch",lambda:b.compile_data(docs,bad))
    print("OK metrics intake",after["counts"]["evidence"])
    rejected("duplicate prediction-note pair",lambda:metrics.compute(data,manifest,direct+direct[:1]))
    for case,collection,field,value in [
            ("mismatched assessment","claims","assessment",dict(zh="经验 · 有限",en="ungraded")),
            ("unknown note role","evidence","evidence_role","?"),
            ("lost source scope","evidence","groups",["group:unknown"])]:
        altered=copy.deepcopy(data)
        altered[collection][0][field]=value
        rejected(case,lambda:metrics.compute(altered,manifest,direct))
    missing=dict(pa)
    path=data["predictions"][0]["files"]["en"]
    missing[path]=missing[path]+"\nevidence-notes/"+rows["evidence"][-1]["id"]+"-test.md"
    if direct:
        rejected("one-language note citation",lambda:metrics.pairs(data,missing))
    delta=review.row_changes(review.tables(data),review.tables(rows))
    note=rows["evidence"][-1]["id"]
    require(delta.get(note)==["added"] and "IEH.a" in review.impact(rows,pa,[note])["matrix"],
            "New evidence not detected")
    updated=dict(data,predictions=[revision,*data["predictions"][1:]])
    changed=review.row_changes(review.tables(data),review.tables(updated))
    require("source_status" in changed[revision["id"]] and
            not {"window","statement","falsification"}.intersection(changed[revision["id"]]),
            "Prediction change classification")
    require(len(review.impact(data,pa,[],True)["predictions"])==len(data["predictions"]),
            "Incomplete quarterly review")
    require("PA-15" in review.impact(data,pa,["052"])["cited_in"]["052"],"Missing explicit citation")
    require("IEH-F02" in review.impact(data,pa,["024"])["papers"],"Missing mathematics route")
    register(docs,pa,data)
    with tempfile.TemporaryDirectory(prefix="ieh-maintenance-") as name:
        temp=Path(name)
        paper(b.ROOT.parent/formal.REPO,data,manifest,temp)
        rejected("write inside repository",lambda:review.save(temp/"blocked.json",[temp],{}))
        target=temp/"saved.json"
        review.save(target,[],{"test":True})
        rejected("overwrite handoff",lambda:review.save(target,[],{}))
        require(json.loads(target.read_bytes())=={"test":True},"Handoff changed")
    print("OK impact",note,"prediction change, quarterly queue and handoff")
