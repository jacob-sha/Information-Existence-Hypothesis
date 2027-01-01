"""Independent, offline discovery of public essays. Never counted as research evidence."""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REPO = "Publications-and-Essays"
SOURCE = ROOT.parent / REPO
OUT = ROOT / "machine-readable/essays.json"
ORCID = "https://orcid.org/0009-0002-0142-2048"
BASE = "https://github.com/jacob-sha/" + REPO


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def validate(data):
    require(data["author"] == "Jacob Sha" and data["orcid"] == ORCID and
            data["role"] == "public_essays" and data["independent_evidence"] is False, "Essay identity")
    ids, urls, paths = set(), set(), set()
    for row in data["works"]:
        key, path = row["id"], row["archive"]
        require(key not in ids and re.fullmatch(r"ESSAY-\d{3,}", key), "Duplicate or invalid ID")
        ids.add(key)
        require(path not in paths and re.fullmatch(r"articles/\d{4}-\d\d-\d\d-[a-z0-9-]+\.md", path)
                and path[9:19] == date.fromisoformat(row["date"]).isoformat(), "Archive path or date")
        paths.add(path)
        require(row["visibility"] == "public" and row["title"] and
                set(row["title"]) == set(row["editions"]) <= set(row["sections"]) <= {"en","zh"}, "Edition mismatch")
        require(row["theory_context"] is None or re.fullmatch(r"v\d+(\.\d+)+", row["theory_context"]), "Version")
        for lang, url in row["editions"].items():
            require(row["title"][lang].strip() and url.startswith("https://"), "No title or public URL")
            token = url
            if row["venue"] == "Medium":
                require(re.fullmatch(r"https://medium\.com/@jacobsha_macro/[^/?#]+-[a-f0-9]{12}", url), "Invalid story")
                token = url[-12:]
            require(token not in urls, "Duplicate edition")
            urls.add(token)
    require(ids, "Empty catalog")


def build(repo, preview=False):
    def git(*args):
        return subprocess.check_output(["git", "--no-optional-locks", "-C", str(repo), *args], encoding="utf8").strip()
    require(git("remote","get-url","origin").removesuffix(".git") in
            (BASE,"git@github.com:jacob-sha/"+REPO), "Unexpected essay source")
    require(not (repo/"catalog.json").is_symlink(), "Linked catalog")
    data = json.loads((repo/"catalog.json").read_text("utf8"))
    validate(data)
    dirty = bool(git("status","--porcelain","--untracked-files=all"))
    require(not dirty or preview, "Uncommitted essay sources. Use --preview locally.")
    revision = None if dirty else git("rev-parse","HEAD")
    require({p.relative_to(repo).as_posix() for p in (repo/"articles").glob("*.md")} ==
            {row["archive"] for row in data["works"]}, "Unregistered archive")
    data.update(commit=revision, status="local_preview" if dirty else "committed_inputs")
    for row in data["works"]:
        path = repo/row["archive"]
        require(path.resolve() == path.absolute() and path.is_file(), "Missing or linked article")
        text = path.read_text("utf8")
        require(all(v in text for v in [*row["title"].values(), *row["editions"].values(), row["date"], "Jacob Sha"]), "Article mismatch")
        if revision:
            for name in ("catalog.json", row["archive"]):
                require(git("rev-parse", revision+":"+name) == git("hash-object", "--path="+name, name), "Unpinned input")
        row["sha256_lf"] = hashlib.sha256(text.encode()).hexdigest()
    return data


def norm(s):
    return re.sub(r"[\s“”‘’\"'？?！!：:，,。—–-]", "", unicodedata.normalize("NFKC",s).casefold())


def find(data, query, scoped=False):
    validate(data)
    rev = data["commit"]
    require((data["status"] == "local_preview" and rev is None) or
            (data["status"] == "committed_inputs" and isinstance(rev,str) and re.fullmatch("[a-f0-9]{40}",rev)), "Snapshot status")
    term = unquote(query.strip().split("?source=")[0])
    q = norm(term)
    result = []
    for row in data["works"]:
        exact = [row["id"], row["archive"], *row["title"].values()]
        if scoped:
            exact += row["keywords"] + [row["date"],row["theory_context"] or "",row["venue"]]
        url_hit = any(term == u or (row["venue"] == "Medium" and term == u[-12:]) for u in row["editions"].values())
        match = (q and not term.startswith("http") and any(norm(t)==q for t in exact))
        if scoped and term == "*":
            match = True
        if match or url_hit:
            result.append(dict(row,archive_url=BASE+"/blob/"+rev+"/"+row["archive"] if rev else None))
    return sorted(result,key=lambda r:r["date"],reverse=True)


def dispatch(args):
    term = args.query.strip()
    scoped = args.essays or term.lower().startswith(("essay:","文章:","文章："))
    if scoped:
        term = re.sub(r"^(essay:|文章[:：])", "", term, flags=re.I).strip()
    try:
        data = json.loads(OUT.read_text("utf8"))
        rows = find(data, term, scoped)
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        if scoped or term.upper().startswith("ESSAY-") or term.startswith("https://medium.com/"):
            raise
        import sys
        print("Essay catalog unavailable / 公开文章目录不可用", file=sys.stderr)
        return False
    if not rows and not (scoped or term.upper().startswith("ESSAY-") or term.startswith("https://medium.com/")):
        return False
    if not rows:
        raise SystemExit(2)
    result = {k:v for k,v in data.items() if k!="works"}
    result.update(results=rows[:args.limit], total=len(rows))
    if args.format != "text":
        print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print(data["author"], ORCID, data["status"], "公开文章，非独立证据 / Public essays, not independent evidence")
        for r in result["results"]:
            lang = args.lang if args.lang in r["title"] else next(iter(r["title"]))
            print(r["id"],r["date"],r["theory_context"] or "—",lang,r["title"][lang])
            print(r["editions"][lang])
            print((r["archive_url"] or r["archive"])+"#"+r["sections"].get(args.lang,r["sections"][lang]))
        if len(rows)>args.limit:
            print("Total / 合计",len(rows),"--limit",min(len(rows),10))
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--check", action="store_true")
    actions.add_argument("--build", action="store_true")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    data = build(SOURCE, args.preview or args.check)
    raw = json.dumps(data, ensure_ascii=False, indent=2)+"\n"
    if args.build:
        import tempfile
        with tempfile.NamedTemporaryFile("w", encoding="utf8", newline="\n", dir=OUT.parent, delete=False) as f:
            f.write(raw)
        Path(f.name).replace(OUT)
    require(OUT.read_text("utf8")==raw, "Stale essay snapshot")
    print(data["status"], len(data["works"]), "public essays")
