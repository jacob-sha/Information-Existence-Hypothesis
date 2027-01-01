"""Read-only impact reports and optional exclusive, outside-repository handoffs."""
from datetime import datetime, timezone
import json
from pathlib import Path
import re

import build_research_index as b
import research_formal as formal
from build_research_index import require, digest, encode, git

FORMAT = "ieh-maintenance/1"
BUCKETS = ("claims", "evidence", "predictions", "formalizations", "formalization-claims")
RULE = ("Review candidates only. Shared context is not evidence. Check original tests, dates, "
        "shared sources and falsifiers. Author approval required. No network or release authority. "
        "仅列复核候选，不调整评级。核对原始判据、日期、同源材料与反证。交接不授予操作权限。")


def tables(data):
    return {k:{r["id"]:r for r in data[k]} for k in BUCKETS}


def row_changes(old, new):
    # Adding a row can move every line locator without changing its research content.
    def clean(x):
        return re.sub(r"#L\d+", "#L", json.dumps(x, ensure_ascii=False, sort_keys=True))
    changes = {}
    for kind in BUCKETS:
        left, right = old[kind], new[kind]
        for key in sorted(left.keys() | right.keys()):
            if key not in left or key not in right:
                changes[key] = ["added" if key in right else "removed"]
            else:
                fields = [k for k in sorted(left[key].keys() | right[key].keys())
                          if clean(left[key].get(k)) != clean(right[key].get(k))]
                if fields:
                    changes[key] = fields
    return changes


def links(data, archive):
    # Read both languages. A pinned historical URL still needs its original context.
    result = {}
    for pa in data["predictions"]:
        for lang, name in pa["files"].items():
            for i, line in enumerate(archive.get(name, "").splitlines(), 1):
                for note in set(re.findall(r"evidence-notes/(\d{3})-[^)\s]+\.md",line)):
                    result.setdefault(note, {}).setdefault(pa["id"], []).append(f"{name}#L{i}")
    return result


def unlinked_notes(data, archive):
    """Flag possible plain IDs for human review, never infer an evidence edge."""
    known = {r["id"] for r in data["evidence"]}
    hits = {}
    for row in data["predictions"]:
        for name in row["files"].values():
            linked = set(re.findall(r"evidence-notes/(\d{3})-",archive.get(name,"")))
            active = False
            for n,line in enumerate(archive.get(name,"").splitlines(),1):
                if line.startswith("## "):
                    active = bool(re.match(r"## (七、|VII\.|7\.)",line))
                if not active:
                    continue
                plain = re.sub(r"\[[^]]*\]\([^)]*\)|https?://\S+", "",line)
                plain = re.sub(r"001\s*[—–-]\s*"+max(known,default="000"),"",plain)
                if re.search(r"笔记|\bnotes?\b|^\s*\|",plain,re.I):
                    ids = known.intersection(re.findall(r"(?<![\d.])\d{3}(?!\d)",plain))
                    for lo,hi in re.findall(r"(?<!\d)(\d{3})\s*[—–-]\s*(\d{3})(?!\d)",plain):
                        ids.update(k for k in known if lo <= k <= hi)
                    ids -= linked
                    if ids:
                        hits[f"{name}#L{n}"] = sorted(ids)
    return hits


def impact(data, archive, focus, quarterly=False):
    t = tables(data)
    notes, claims, predictions = set(), set(), set()
    papers, roles, context = set(), {}, {}
    refs = links(data,archive)
    for key in focus:
        if key in t["evidence"]:
            notes.add(key)
        if key in t["claims"]:
            claims.add(key)
        if key in t["predictions"]:
            predictions.add(key)
        if key in t["formalizations"]:
            papers.add(key)
        if key in t["formalization-claims"]:
            papers.add(t["formalization-claims"][key]["paper"])
    for paper in t["formalizations"].values():
        for entry, ctx in paper.get("context_links", {}).items():
            if entry in focus or paper["id"] in focus:
                claims.update(ctx["theory"])
                predictions.update(ctx["predictions"])
    for key in list(papers):
        paper = t["formalizations"][key]
        predictions.add(paper["prediction"])
        claims.update(paper["matrix"])
    # A PA review must still scan the full library. This is its citation shortlist.
    for n, pa in refs.items():
        if predictions.intersection(pa):
            notes.add(n)
    for note in list(notes):
        claims.update(t["evidence"].get(note,{}).get("claims",[]))
    guides = [e for e in data["relationships"] if e["relation"] == "research_context"]
    claims.update(e["source"] for e in guides if e["target"] in predictions)
    for e in guides:
        if e["source"] in claims:
            context.setdefault(e["source"],[]).append(e["target"])
    direct_notes = notes.copy()
    parents = {t["claims"][k]["parent"] for k in claims}
    for k in claims:
        notes.update(t["claims"][k]["notes"])
    for pa, r in t["predictions"].items():
        shared = {role:sorted(parents.intersection(ids)) for role,ids in r["roles"].items()}
        if any(shared.values()):
            roles[pa] = {role:ids for role,ids in shared.items() if ids}
    citations = {n:refs[n] for n in sorted(direct_notes) if n in refs}
    prediction_ids = predictions.copy()
    prediction_ids.update(k for v in context.values() for k in v)
    prediction_ids.update(k for v in citations.values() for k in v)
    primary = sorted(k for k, v in roles.items() if "primary" in v and k not in prediction_ids)
    prediction_ids.update(primary)
    roles = {k:v for k,v in roles.items() if k not in prediction_ids}
    if quarterly:
        prediction_ids.update(t["predictions"])
    for r in data["formalizations"]:
        linked = any(claims.intersection(ctx["theory"]) or predictions.intersection(ctx["predictions"])
                     for ctx in r.get("context_links", {}).values())
        if linked or r["prediction"] in predictions or claims.intersection(r["matrix"]):
            papers.add(r["id"])
    return dict(focus=sorted(focus), notes=sorted(direct_notes), related_notes=sorted(notes-direct_notes),
                matrix=sorted(claims), primary_corollary=primary,
                shared_scope={n:t["evidence"][n]["groups"] for n in sorted(notes)
                              if n in t["evidence"] and t["evidence"][n]["groups"]},
                cited_in=citations, guide_context=context, shared_corollary_only=roles,
                papers=sorted(papers), predictions=sorted(prediction_ids))


def changes(before, after):
    return {repo:[q for q in sorted(origin["files"].keys() | after[repo]["files"].keys())
                  if origin["files"].get(q) != after[repo]["files"].get(q)]
            for repo,origin in before.items()}


def channel_changes(previous, current):
    """Changes in source inventories are leads, never automatic support or refutation."""
    delta={}
    for name in ("note_ids","external_urls_vii"):
        old=set(previous.get(name,[]))
        new=set(current.get(name,[]))
        delta[name]=dict(added=sorted(new-old),removed=sorted(old-new))
    return delta


def report(manifest, old, current, data, archive, focus=(), quarterly=False):
    before, after = tables(old), tables(data)
    fields = row_changes(before, after)
    paths = changes(manifest["origins"],current["origins"])
    keys = set(focus) | set(fields)
    known = {k for t in (before,after) for rows in t.values() for k in rows}
    require(set(focus) <= known, "Unknown focus / 未知编号 "+str(sorted(set(focus)-known)))
    for path in paths["main"]:
        match = re.match(r"evidence-notes/(\d{3})-",path)
        if match:
            keys.add(match[1])
    for path in paths["predictions"]:
        match = re.match(r"(?:metadata/)?(PA-\d+)",path)
        if match:
            keys.add(match[1])
    for r in old["formalizations"] + data["formalizations"]:
        if set(paths["formalization"]) & {r["record"],r["cff"],*r["basis"].values()}:
            keys.add(r["id"])
    prior = impact(old, {}, keys)
    mapped = impact(data,archive,keys,quarterly)
    # Keep old roles and lost mappings visible. Do not silently transfer a rating.
    ids = sorted(set(prior["predictions"]) | set(mapped["predictions"]))
    queue = {}
    for key in ids:
        row = after["predictions"].get(key) or before["predictions"][key]
        queue[key] = {k:row[k] for k in ("created","window","stage","window_type","original_window","subwindows","review_scope","progress","updated","archive_state","evidence_status","version","files","review","title","keywords") if k in row}
        queue[key]["tests"] = {lang:dict(statement=row["statement"][lang]["basis"],
                                   falsifiers=[x["basis"] for x in row["falsification"][lang]]) for lang in b.LANG}
        queue[key]["current_record"] = key in after["predictions"]
        scope=row.get("review_scope",{}).get("en",{})
        queue[key]["review_tracks"]=[k for k in ("original","additional","conjecture") if k=="original" or scope.get(k)]
        queue[key]["scope_review_pending"]=not bool(scope)
        progress=row.get("progress",{})
        notes=set(progress.get("note_ids",[]))
        queue[key]["shared_scopes"]=[g["id"] for g in data["sources"] if notes.intersection(g.get("notes",[]))]
        queue[key]["boundary_notes"]=[r["id"] for r in data["evidence"] if r["id"] in notes and r["evidence_role"]=="N"]
        queue[key]["source_changes"]=channel_changes(before["predictions"].get(key,{}).get("progress",{}),
                                                    after["predictions"].get(key,{}).get("progress",{}))
    return dict(changed_files=paths, changed_fields=fields, current=mapped,
                previous_mapping=prior if fields or any(paths.values()) else None,
                review_queue=queue, possible_unlinked_notes=unlinked_notes(data,archive), scan="quarterly" if quarterly else "impact",
                coverage=current["coverage"]["current"], through=current["coverage"]["coverage_through"],
                snapshot=current["status"], rules=RULE)


def summary(r):
    a = r["current"]
    for name,title in (("focus","Review / 复核"),("matrix","Matrix / 命题"),
                       ("papers","Formalizations / 数学论文"),("notes","Notes / 笔记")):
        if a[name]:
            print(title,*a[name])
    for n, matches in a["cited_in"].items():
        print("Direct references / 直接引用",n,*matches)
    if a["guide_context"]:
        print("Guide / 导览",a["guide_context"])
    if a["primary_corollary"]:
        print("Primary mapping only / 仅主推论映射",*a["primary_corollary"])
    if a["shared_corollary_only"]:
        print("Shared corollary only / 仅共享推论",*a["shared_corollary_only"])
    if r["review_queue"]:
        print("Candidates / 候选",*r["review_queue"])
    for ref, ids in r.get("possible_unlinked_notes",{}).items():
        print("Check plain IDs / 核对裸编号",ref,*ids)
    print(RULE)


def state(root):
    # Include staged/unstaged and untracked content, even when filenames are unchanged.
    def paths(*args):
        raw = git(root,*args)
        return sorted(filter(None,raw.split("\0")))
    work = paths("diff","--name-only","-z","HEAD") + paths("ls-files","--others","--exclude-standard","-z")
    hashes = {}
    for path in set(work):
        item = root/path
        require(not item.is_symlink() and item.resolve().is_relative_to(root.resolve()),"Linked worktree path")
        hashes[path] = digest(item.read_bytes()) if item.is_file() else "absent"
    return dict(head=git(root,"rev-parse","HEAD"),branch=git(root,"rev-parse","--abbrev-ref","HEAD"),
                staged=paths("diff","--cached","--name-only","-z"),
                index_digest=digest(git(root,"ls-files","--stage","-z").encode()),work=hashes)


def save(path, roots, result):
    dest=Path(path).resolve()
    require(dest.suffix.lower()==".json" and not any(dest.is_relative_to(q.resolve()) for q in roots)
            and not any((a/".git").exists() for a in dest.parents),"Choose a JSON path outside Git repositories")
    with dest.open("xb") as out:
        out.write(encode(result))


def matrix_rows(docs):
    index = {}
    for lang in ("ZH", "EN"):
        file = "IEH_EVIDENCE_MATRIX_"+lang+".md"
        for n, row in b.rows(docs[file]):
            for no in set(re.findall(r"\[(\d{3})\]\(", "|".join(row))):
                index.setdefault(no, {}).setdefault(lang, []).append((n, row))
    return index


def row_hashes(index):
    return {no: {lang: digest(encode([row for _, row in entries]))
                 for lang, entries in pair.items()} for no, pair in index.items()}


def note_sync(docs, baseline, index, previous):
    """Compare note-specific rows, even if an unrelated matrix entry changed."""
    result = {}
    pattern = re.compile(r"evidence-notes/(\d{3})-.*\.md$")
    ids = {m[1] for path in set(baseline) | set(docs)
           if (m := pattern.fullmatch(path)) and
           baseline.get(path) != (digest(docs[path].encode()) if path in docs else None)}
    hashes = row_hashes(index)
    for no in sorted(ids):
        paths = [p for p in docs if p.startswith("evidence-notes/"+no+"-")]
        if len(paths) != 1:
            result[no] = dict(action="check_path", paths=paths)
            continue
        path = paths[0]
        added = not any(p.startswith("evidence-notes/"+no+"-") for p in baseline)
        item = dict(action="add" if added else "revise", path=path,
                    check=[], matrices={}, decision="pending human review")
        rows = [n for n,r in b.rows(docs[b.GUIDE]) if r[0]==no]
        item["directory_rows"] = rows
        if len(rows)!=2:
            item["check"].append("bilingual directory / 双语目录")
        for lang in ("ZH","EN"):
            file = "IEH_EVIDENCE_MATRIX_"+lang+".md"
            relevant = index.get(no, {}).get(lang, [])
            claims = [r[1] for i,r in relevant if r[0].startswith("["+no+"](evidence-notes/") and " · " in r[1]]
            item["matrices"][lang] = dict(file=file, lines=[n for n,r in relevant], mapping=claims)
            if len(claims)!=1 or len(relevant)<4:
                item["check"].append(lang+" check links, reverse, sources and limits / 核对正逆索引、来源及限制")
            if previous.get(no, {}).get(lang) == hashes.get(no, {}).get(lang) or baseline.get(file)==digest(docs[file].encode()):
                item["check"].append(lang+" matrix unchanged / 矩阵未变")
        if item["matrices"]["ZH"]["mapping"] != item["matrices"]["EN"]["mapping"]:
            item["check"].append("mapping mismatch / 双语映射不一致")
        result[no]=item
    return result


def print_sync(items):
    for no,item in items.items():
        print("Note sync / 笔记同步",no,item["action"],*item.get("check",[]))
        for lang,entry in item.get("matrices",{}).items():
            print(entry["file"],*entry["mapping"],"lines",*entry["lines"])
        print("Record sync or explain unchanged rows in review_log / 逐项记录已同步或无需修改的理由，核实两版摘要、反证与同源关系。")

def review(root, pred, args):
    import check_research_index as check
    folder=root/"machine-readable"
    repos={"main":root,"predictions":pred,"formalization":root.parent/formal.REPO}
    def snapshot():
        return {k:state(d) for k,d in repos.items()}
    start=snapshot()
    manifest,old=check.load(folder)
    prior=None
    if args.resume:
        prior=json.loads(Path(args.resume).read_bytes())
        require(prior["format"]==FORMAT and set(prior["repos"])==set(repos),"Wrong handoff format")
    docs = b.files(root)
    baseline = manifest["origins"]["main"]["files"]
    index = matrix_rows(docs)
    before = {}
    if any(path.startswith("evidence-notes/") and path != b.GUIDE
           and baseline.get(path) != (digest(docs[path].encode()) if path in docs else None)
           for path in set(baseline) | set(docs)):
        origin = manifest["origins"]["main"]
        revision = origin["commit"]
        require(re.fullmatch("[0-9a-f]{40}",revision), "Bad evidence baseline")
        saved = {file:git(root,"show",revision+":"+file) for file in docs
                 if file.startswith("IEH_EVIDENCE_MATRIX_")}
        before = row_hashes(matrix_rows(saved))
    sync = note_sync(docs,baseline,index,before)
    if prior and "source_files" in prior:
        delta = note_sync(docs,prior["source_files"]["main"]["files"],index,
                          prior.get("matrix_row_hashes",{}))
        for no, item in delta.items():
            if no in sync:
                sync[no] = item
            else:
                sync[no]["since_handoff"] = item.get("check",[])
                sync[no]["check"] = sorted(set(sync[no].get("check",[])+item.get("check",[])))
    if not args.json:
        print_sync(sync)
    try:
        output=b.package(root,pred,folder)
    except (ValueError, AssertionError, RuntimeError, KeyError, IndexError):
        if args.json and sync:
            import sys
            print(json.dumps({"note_sync":sync}, ensure_ascii=False),file=sys.stderr)
        raise
    current=json.loads(output["ieh-manifest.json"])
    data={k:json.loads(output[k+".json"]) for k in current["datasets"]}
    focus=list(args.focus)
    if prior:
        available={x["id"] for source in (data,old) for kind in BUCKETS for x in source[kind]}
        focus.extend(key for key in prior["current"]["focus"] if key in available)
    quarterly=args.quarterly or bool(prior and prior["scan"]=="quarterly")
    since={}
    if prior and "source_files" in prior:
        since=changes(prior["source_files"],current["origins"])
        # An intervening refresh may have cleared the normal snapshot diff.
        for path in since["main"]:
            match=re.match(r"evidence-notes/(\d{3})-",path)
            if match and match[1] in available:
                focus.append(match[1])
        for path in since["predictions"]:
            match=re.match(r"(?:metadata/)?(PA-\d+)",path)
            if match and match[1] in available:
                focus.append(match[1])
        for paper in data["formalizations"]:
            if set(since["formalization"]) & {paper["record"],paper["cff"],*paper["basis"].values()}:
                focus.append(paper["id"])
    result=report(manifest,old,current,data,b.files(pred,True),focus,quarterly)
    result["source_files"]={k:{"files":v["files"]} for k,v in current["origins"].items()}
    result["matrix_row_hashes"] = row_hashes(index)
    result["note_sync"] = sync
    result["previous_note_sync"] = prior.get("note_sync",{}) if prior else {}
    result["changed_since_handoff"]=since
    result.update(format=FORMAT,created_utc=datetime.now(timezone.utc).isoformat(),repos=start,
                  origins={k:v["commit"] for k,v in current["origins"].items()},
                  pending=args.pending, external_search="not performed", author=manifest["author"],
                  orcid=manifest["identity"]["orcid"],
                  derived_changes=[q for q,v in output.items() if not (folder/q).exists() or (folder/q).read_bytes()!=v])
    drift=[]
    if prior:
        drift=[k for k in start if start[k]!=prior["repos"][k] or since.get(k)]
        result["drift"]=drift
        for key, row in result["review_queue"].items():
            baseline=prior["review_queue"].get(key,{}).get("progress")
            row["since_handoff"] = (channel_changes(baseline,row.get("progress",{}))
                                    if baseline is not None and row["current_record"] else None)
        result["pending"]=list(dict.fromkeys(prior["pending"]+args.pending))
        result["previous_candidates"]=sorted(set(prior["review_queue"])|set(prior.get("previous_candidates",[])))
    result["review_log"] = prior.get("review_log",[]) if prior else []
    if sync:
        result["pending"] = list(dict.fromkeys(result["pending"] + [
            no+" review both matrices and explain edits or unchanged rows / 核对两版矩阵并说明同步或免改理由"
            for no in sync]))
    result["steps"] = [
        "Verify repository state and scope / 复核三仓与授权边界",
        "Read all notes and both matrices before a PA review / 预测初审须通读全部证据笔记与双语矩阵",
        "Separate baseline, new evidence, contrary evidence and later conjectures / 分列基线、新证、反证和新增猜测",
        "Record gaps and obtain author decisions / 记录缺口，等待作者裁定",
        "After authorization, synchronize sources then rebuild and audit / 获准后先同步原仓，再重建验收"]
    result["verification"] = {"projection":"built","full_audit":"not run by review",
                              "network":"offline","release_authority":False}
    result["quarterly_sources"] = ["original publication or data","correction or retraction",
                                   "independent replication","negative results or alternative mechanisms"]
    result["review_fields"] = ["PA", "original_or_later", "test_id", "review_date", "effective_criteria_date", "source_channel", "note_id", "observation_date", "first_public_date",
                               "original_author", "source_url", "shared_scope", "support_or_counterevidence",
                               "alternative_explanation", "remaining_gaps", "author_decision"]
    require(snapshot()==start,"Repository changed during review")
    if args.save:
        save(args.save,repos.values(),result)
    if args.json:
        print(encode(result).decode())
    else:
        summary(result)
        print("Coverage / 覆盖",result["coverage"],result["through"])
        for name,paths in (since or result["changed_files"]).items():
            if paths:
                print("Source changes / 原档变化",name,*paths)
        for key,r in result["review_queue"].items():
            print(key,r["version"],r["window"] or r.get("stage") or "see original / 见原档",r["title"]["zh"],r["title"]["en"])
            print("Tracks / 分项",*r["review_tracks"],"Notes / 笔记",len(r.get("progress",{}).get("note_ids",[])),
                  "External URLs VII / 第七节外链",len(r.get("progress",{}).get("external_urls_vii",[])))
        print("Prior candidates / 前次候选",*result.get("previous_candidates",[]))
        print("Pending / 待办",*result["pending"])
        print("Derived changes / 索引变化",*result["derived_changes"])
        for repo,info in start.items():
            print(repo,info["branch"],info["head"][:10],"staged",len(info["staged"]),"working",len(info["work"]))
        print("External search not performed / 未联网，外部研究待人工复核")
        if prior:
            print("Recheck changed repositories / 重新核对变化仓库",*drift)
    if drift:
        raise SystemExit(3)
