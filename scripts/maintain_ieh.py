"""Local IEH maintenance. Only refresh writes derived files. Read-only Git operations. No network."""
import sys
sys.dont_write_bytecode = True

import research_formal as formal
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import reading_views
import build_fulltext as full
import build_research_index as build
import check_research_index as verify
from build_research_index import ROOT, PA, LANG, TYPES, require, digest
from evidence_intake import inspect_notes, intake, inventory, matches

BOOKS = dict(zip(LANG, ("README.md", "README_EN.md")))
DATA = "machine-readable/"
MANIFEST = DATA+"ieh-manifest.json"
import research_metrics as metrics
OUTPUTS = [*metrics.VIEWS.values(), DATA+"metrics.json", *BOOKS.values(), *reading_views.VIEWS.values(), *(DATA+k+".json" for k in TYPES + formal.KINDS), MANIFEST]


def inputs(root, pred):
    """Snapshot only the inputs relevant to generation, including book front/back matter."""
    docs = build.files(root)
    archive = build.files(pred, True)
    other = {q:digest((root/q).read_bytes()) for q in
             [*BOOKS.values(), "CITATION.cff", DATA+"schema.json", DATA+"editions.json", DATA+"README.md", "scripts/build_fulltext.py"]}
    formal_root = root.parent/formal.REPO
    other["formalization_commit"] = build.git(formal_root, "rev-parse", "HEAD")
    for name in ["machine-readable/series.json", *[
            q for a in json.loads(build.read_public(formal_root, "machine-readable/series.json"))["articles"]
            for q in [a["record"], a["cff"], *a["documents"].values()]]]:
        other["formalization/"+name] = digest(build.read_public(formal_root,name).encode())
    return docs,archive,other


def report_changes(root, manifest, old, docs, archive):
    notes = inventory(root)
    for repo,texts in (("main",docs),("predictions",archive)):
        before = manifest["origins"][repo]["files"]
        for name in sorted(before.keys() | texts.keys()):
            if name in texts and before.get(name)==digest(texts[name].encode()):
                continue
            print(repo,"+" if name not in before else "-" if name not in texts else "~",name)
            if name.startswith("evidence-notes/") and name!=build.GUIDE and name in texts:
                hits=matches(notes,texts[name],old,name.split("/")[1][:3])
                if hits:
                    print("Review shared material / 核查同源",hits)
            elif name.startswith("PA-"):
                print("Review CN/EN, index status, window, tests and history / 复核两版、索引、窗口、判据和历史")
            elif name.startswith("glossary/"):
                print("Review term pair, abbreviations and chapter usage / 复核术语、缩写及章节用法")
            elif name.startswith(("zh/","en/")):
                print("Review paired chapter, navigation, glossary and matrix / 复核对译、导航、术语及矩阵")
    inspect_notes(root,old,docs)


def check_chapters(docs,previous):
    expected={f for _,_,items in full.GROUPS for _,f in items}
    changed=[]
    for lang in LANG:
        current={q.split("/",1)[1] for q in docs if q.startswith(lang+"/")}
        require(current==expected,"Review chapter order in build_fulltext.GROUPS / 复核章序 "+str(current^expected))
        old=previous["origins"]["main"]["files"]
        changed.append({q.split("/",1)[1] for q in docs if q.startswith(lang+"/")
                        and old.get(q)!=digest(docs[q].encode())})
    if changed[0]^changed[1]:
        print("Review one-language edit / 复核单语变动",sorted(changed[0]^changed[1]))


def run_repository(root):
    subprocess.run([sys.executable,"-B","scripts/check_repository.py"],cwd=root,check=True)


def subset_diff(old,new):
    """Summarize high-impact changes, omitting locator-only churn."""
    for kind,fields in (
        ("predictions",("source_status","window","original_window","stage","window_type","subwindows","review_scope","created","phase","roles","statement","falsification")),
        ("evidence",("version","claims","evidence_role","evidence_level","primary_claim","groups","audit_urls")),
        ("claims",("assessment","notes")),("concepts",("name","definition")),
        ("corollaries",("title","registry_status","chapter"))):
        prior={r["id"]:r for r in old[kind]}
        now={r["id"]:r for r in json.loads(new[DATA+kind+".json"])}
        for key in sorted(prior.keys() | now.keys()):
            if key not in prior or key not in now:
                print("Review / 复核",kind,key,"new" if key in now else "removed")
                continue
            changed=[field for field in fields if prior[key].get(field)!=now[key].get(field)]
            if changed:
                print("Review / 复核",key,", ".join(changed))


def generated_block(text):
    require(text.count(full.BEGIN)==text.count(full.END)==1 and
            text.index(full.BEGIN)<text.index(full.END),"Invalid generated chapter markers")
    return text.split(full.BEGIN,1)[1].split(full.END,1)[0]


def prepare(root,pred):
    require(not (root/".ieh-recovery").exists(),"Inspect incomplete refresh / 请先复核 .ieh-recovery")
    require(pred.is_dir(),"Missing prediction checkout / 预测仓不可用 "+str(pred))
    folder=root/"machine-readable"
    require(folder.resolve()==root.resolve()/"machine-readable","Linked output directory")
    for name in OUTPUTS:
        require((root/name).resolve()==root.resolve()/name,"Linked output "+name)
    manifest,old=verify.load(folder)
    state=inputs(root,pred)
    docs,archive,_=state
    report_changes(root,manifest,old,docs,archive)
    check_chapters(docs,manifest)
    original={name:(root/name).read_bytes() for name in OUTPUTS}
    new={DATA+k:v for k,v in build.package(root,pred,folder).items()}
    metric_data = json.loads(new[DATA+"metrics.json"])
    for lang,name in metrics.VIEWS.items():
        raw = metrics.render(metric_data,{"evidence":json.loads(new[DATA+"evidence.json"])},lang)
        new[name] = original[name] if original[name].replace(b"\r\n", b"\n") == raw else raw
    for name, raw in reading_views.render(docs, archive).items():
        new[name] = original[name] if original[name].replace(b"\r\n", b"\n") == raw else raw
    for lang,name in BOOKS.items():
        existing=original[name].decode("utf8").replace("\r\n","\n")
        generated_block(existing)
        rendered=full.render_fulltext(name,lang)
        new[name]=original[name] if rendered==existing else rendered.encode()
    subset_diff(old,new)
    projected=json.loads(new[MANIFEST])
    if projected["origins"] != manifest["origins"]:
        from research_review import report,summary
        summary(report(manifest,old,projected,
                       {k:json.loads(new[DATA+k+".json"]) for k in projected["datasets"]},archive))
    changes={k:new[k] for k in OUTPUTS if new[k]!=original[k]}
    print("Derived changes / 派生文件",len(changes),*changes)
    require(state==inputs(root,pred),"Sources changed during generation")
    if len(changes) and set(changes)=={MANIFEST}:
        print("Review source revisions and version labels / 请核对来源提交及版本标识")
    return original,changes,state,json.loads(new[MANIFEST])


def shadow_check(root,changes):
    """Validate the projected tree before publishing any output."""
    if not changes:
        run_repository(root)
        return
    with tempfile.TemporaryDirectory(prefix="ieh-review-") as folder:
        target=Path(folder)
        for path in root.rglob("*"):
            rel=path.relative_to(root)
            if any(part.startswith(".") or part=="__pycache__" for part in rel.parts):
                continue
            if not path.is_file() or path.suffix.lower() not in (
                    ".md",".py",".cff",".json",".png",".jpg",".jpeg",".svg",".webp",".gif",".pdf"):
                continue
            require(path.resolve()==root.resolve()/rel,"Linked input "+str(rel))
            out=target/rel
            out.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(path,out)
        for name,raw in changes.items():
            (target/name).write_bytes(raw)
        run_repository(target)
        verify.check(target,target/"machine-readable")


def publish(root,original,changes,after):
    """Replace changed files only, manifest last. Restore prior bytes on handled errors."""
    require(set(changes)<=set(OUTPUTS),"Unexpected write target")
    require(not (root/".ieh-recovery").exists(),"Inspect .ieh-recovery before retrying")
    if not changes:
        return
    backup=root/".ieh-recovery"
    backup.mkdir()
    installed=[]
    try:
        for name in changes:
            (backup/("old-"+Path(name).name)).write_bytes(original[name])
            (backup/("new-"+Path(name).name)).write_bytes(changes[name])
        for name in changes:
            dst=root/name
            require(dst.resolve()==root.resolve()/name and dst.read_bytes()==original[name],"Concurrent edit "+name)
            os.replace(backup/("new-"+dst.name),dst)
            installed.append(name)
        after()
    except BaseException:
        for name in reversed(installed):
            dst=root/name
            require(dst.read_bytes()==changes[name],"Concurrent edit. Inspect .ieh-recovery/"+name)
            os.replace(backup/("old-"+dst.name),dst)
        raise
    finally:
        if not installed or all((root/k).read_bytes()==original[k] for k in installed):
            shutil.rmtree(backup)
    if backup.exists():
        shutil.rmtree(backup)


def refresh(root,pred,preview):
    original,changes,state,manifest=prepare(root,pred)
    require(preview or manifest["status"]=="committed_inputs",
            "Uncommitted research inputs. Use plan or refresh --preview / 有未提交的研究输入")
    if not changes:
        run_repository(root)
        print("No writes / 无需写入")
        return
    require(not build.git(root,"diff","--cached","--name-only","--",*changes),"Staged output / 已暂存的派生文件")
    for name in BOOKS.values():
        if name not in changes:
            continue
        baseline=build.git(root,"show","HEAD:"+name).replace("\r\n","\n")
        current=original[name].decode("utf8").replace("\r\n","\n")
        require(generated_block(baseline)==generated_block(current),
                "Uncommitted generated chapters / 请先复核全文生成区 "+name)
    shadow_check(root,changes)
    require(state==inputs(root,pred),"Source drift after checks")
    require(all((root/q).read_bytes()==v for q,v in original.items()),"Output drift")
    def confirm():
        verify.check(root,root/"machine-readable",pred)
        require(all((root/q).read_bytes()==v for q,v in original.items() if q not in changes),"Concurrent edit")
        require(all((root/q).read_bytes()==v for q,v in changes.items()),"Write verification")
    require(not build.git(root,"diff","--cached","--name-only","--",*changes),"Staged during preview")
    publish(root,original,changes,confirm)
    print("Updated / 已更新",manifest["status"],*changes)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest="action",required=True)
    review=commands.add_parser("review",help="Read-only impact review / 复核及交接")
    review.add_argument("--predictions-repo",type=Path,default=ROOT.parent/PA)
    review.add_argument("--focus",action="append",default=[],help="Note, claim, PA or paper ID (repeatable)")
    review.add_argument("--quarterly",action="store_true",help="Queue all predictions, no external search")
    review.add_argument("--json",action="store_true")
    review.add_argument("--save",type=Path,help="Create a new handoff JSON outside repositories")
    review.add_argument("--resume",type=Path,help="Compare an earlier handoff with live worktrees")
    review.add_argument("--pending",action="append",default=[],help="Carry a human review reminder")
    note=commands.add_parser("note",help="Suggest the next ID and check local source overlaps")
    note.add_argument("--draft",type=Path)
    note.add_argument("--source",action="append",default=[])
    note.add_argument("--claim")
    for action in ("check","plan","refresh","audit"):
        p=commands.add_parser(action)
        p.add_argument("--predictions-repo",type=Path,default=ROOT.parent/PA)
        if action in ("refresh", "audit"):
            p.add_argument("--preview",action="store_true",help="Allow local-only dirty snapshots")
        if action=="check":
            p.add_argument("--offline",action="store_true",help="Verify the saved prediction snapshot only")
    args=parser.parse_args()
    if args.action=="review":
        from research_review import review
        review(ROOT,args.predictions_repo.resolve(),args)
        return
    if args.action=="note":
        manifest,old=verify.load()
        if manifest["origins"]["main"]["files"]!={q:digest(s.encode()) for q,s in build.files(ROOT).items()}:
            print("Inputs changed. Check current files alongside saved mappings. / 原档已变，映射取自上次快照。")
        intake(ROOT,old,args.draft,args.source,args.claim)
        if args.claim:
            from research_review import impact
            candidates=impact(old,{},[args.claim])
            print("Saved matrix candidates / 已存矩阵候选",*candidates["predictions"],*candidates["papers"])
            print("Full review required / 仍需全库复核")
        return
    pred=args.predictions_repo.resolve()
    if args.action=="refresh":
        refresh(ROOT,pred,args.preview)
        return
    if getattr(args,"offline",False):
        manifest,old=verify.load()
        docs=verify.fresh(ROOT,manifest)
        inspect_notes(ROOT,old,docs)
        check_chapters(docs,manifest)
        require(all(manifest[k]==v for k,v in build.versions(ROOT,docs).items()),"Stale version metadata")
        verify.check(ROOT,ROOT/"machine-readable")
        run_repository(ROOT)
        return
    original,changes,state,manifest=prepare(ROOT,pred)
    shadow_check(ROOT,changes)
    if args.action=="plan":
        print("Read only / 只读",manifest["status"])
        return
    require(not changes,"Stale output. Review plan / 派生文件需要更新")
    if manifest["status"] != "committed_inputs":
        require(args.action == "audit" and args.preview, "Unreleased local preview / 本地预览")
        print("LOCAL PREVIEW ONLY / 仅限本地预览，不可发布")
    verify.check(ROOT,ROOT/"machine-readable",pred)
    if args.action=="audit":
        verify.self_test(pred)
        from audit_ieh import audit
        audit(ROOT,pred)
        import essay_lookup
        if essay_lookup.SOURCE.is_dir():
            from audit_essays import run as audit_essays
            audit_essays()
        else:
            print("Public archive checkout absent. Cross-check skipped / 未核对第四仓")
        # Run only the documented read-only checks. Do not call prediction --write.
        maths=ROOT.parent/formal.REPO
        for repo,script in [(pred,"maintain_predictions.py"),(maths,"check_repository.py"),
                            (maths,"verify.py"),(maths,"verify_f02.py")]:
            subprocess.run([sys.executable,"-I","-S","-B","-X","utf8","-X","faulthandler",
                            "scripts/"+script],cwd=repo,check=True)
    print("OK",args.action,manifest["status"])


if __name__=="__main__":
    try:
        main()
    except Exception as e:
        print("STOP / 已停止:",str(e) or type(e).__name__,file=sys.stderr)
        sys.exit(1)
