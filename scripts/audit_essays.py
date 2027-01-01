"""Offline public-essay regression checks. Run from the theory checkout."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import quote

import essay_lookup as e


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run():
    data = json.loads(e.OUT.read_text("utf8"))
    require(data == e.build(e.SOURCE, True), "stale catalog")
    subprocess.run([sys.executable,"-B","scripts/check_archive.py"], cwd=e.SOURCE, check=True)
    for r in data["works"]:
        for q in [r["id"],r["archive"],*r["title"].values(),*r["editions"].values()]:
            require(e.find(data,q)[0]["id"]==r["id"],q)
        if r["venue"] == "Medium":
            for url in r["editions"].values():
                for q in [url[-12:],quote(url,safe=":/@")]:
                    require(e.find(data,q)[0]["id"]==r["id"],q)
        if data["status"]=="local_preview":
            require(e.find(data,r["id"])[0]["archive_url"] is None, "false pin")
    for q in ("HIEN","PA-05","028","IEH-F01","Jacob Sha","IEH v1.1","10.5281/zenodo.25715447",""):
        require(not e.find(data,q),q)
    for q,key in (("v1.1","ESSAY-001"),("同伴保护","ESSAY-002"),("出版导读","ESSAY-003"),("阿米什人","ESSAY-004")):
        require(any(r["id"]==key for r in e.find(data,q,True)),q)
    for which in ("private","duplicate","version","url","language","path","author","evidence","snapshot"):
        bad=deepcopy(data)
        first, second=bad["works"][:2]
        if which=="private":first["visibility"]="unlisted"
        if which=="duplicate":first["id"]=second["id"]
        if which=="version":first["theory_context"]="latest"
        if which=="url":first["editions"]["en"]=second["editions"]["en"]
        if which=="language":first["editions"]["zh"]="https://example.org"
        if which=="path":first["archive"]="../notes.md"
        if which=="author":bad["author"]="?"
        if which=="evidence":bad["independent_evidence"]=True
        if which=="snapshot":bad["commit"]="main"
        try:
            e.find(bad,"ESSAY-001")
        except ValueError:
            continue
        raise ValueError("Accepted "+which)
    print("OK article titles, languages, links, history, ambiguity and 9 invalid records")


if __name__=="__main__":
    run()
