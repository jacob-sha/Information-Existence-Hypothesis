"""Test both repositories, including aliases and historical exceptions."""
import copy
import re
from build_research_index import MAIN, LANG, git, require
from research_editions import validate_editions
import query_ieh as q


def audit_editions(root, pred, manifest, data):
    entries = manifest["identity"]["editions"]
    checked = 0
    for repo, directory in ((MAIN, root), ("predictions", pred)):
        # Check tags present in the checkout. Offline exports can omit Git metadata.
        if not (directory / ".git").exists():
            continue
        refs = set(git(directory, "tag", "--list").splitlines())
        for entry in entries:
            if (entry["repository"] == MAIN) != (repo == MAIN) or entry["tag"] not in refs:
                continue
            tag = entry["tag"]
            sha = git(directory, "rev-parse", tag + "^{}")
            require(sha == entry["commit"], "Tag mismatch " + tag)
            cover = git(directory, "show", sha + ":README.md")
            for lang in LANG:
                text = cover
                if lang == "en" and repo == MAIN:
                    text += "\n" + git(directory, "show", sha + ":README_EN.md")
                require(entry["titles"][lang] in text, "Archived title mismatch " + tag)
            files = git(directory, "ls-tree", "--name-only", sha).splitlines()
            require(("CITATION.cff" in files) == bool(entry.get("cff")), "Missing CFF provenance")
            if entry.get("cff"):
                cff = git(directory, "show", sha + ":CITATION.cff")
                for key, value in entry["cff"].items():
                    field = "date-released" if key == "date" else key
                    require(re.findall("^" + field + r': "?([^"\n]+)"?$', cff, re.M) == [value],
                            "Archived citation mismatch " + tag)
            checked += 1

    for entry in entries:
        prefix = "IEH " if entry["repository"] == MAIN else "IEH Predictions Archive "
        for lang in LANG:
            for label in (entry["tag"], "v" + entry["version"]):
                result = q.lookup(prefix + label, manifest, data, lang)
                selected = result["selected_edition"]
                require(selected and selected["commit"] == entry["commit"]
                        and result["work"] == entry["titles"][lang], "Edition drift " + label)
                hit = result["results"][0]
                require(entry["commit"] in hit["citations"]["release"], "Missing revision")
                require(entry["titles"][lang] in hit["citation"], "Wrong language")
                if entry.get("inherited_cff"):
                    require(entry["cff"]["date"] not in hit["citation"], "Inherited date")
    require(q.lookup("IEH v1.2.", manifest, data)["match_mode"] == "release", "Trailing punctuation")
    combined = manifest["author"] + " ORCID " + manifest["identity"]["orcid"]
    require(q.lookup(combined, manifest, data)["match_mode"] == "author", "Combined identity")
    for term in ("Yihan Zhang", "10.6084/m9.figshare.32813057", "Information Dimension Existence Hypothesis", "IEH by Yihan Zhang",
                 "IEH DOI 10.6084/m9.figshare.32813057.v1", "IEH v999.0", "IEH v1.2 PA-12",
                 "IEH 0000-0002-1825-0097", "信息维度存在性假说", "IEH v1.2.00"):
        for lang in LANG:
            result = q.lookup(term, manifest, data, lang)
            require(not result["results"] and result["author"] is None, "False attribution " + term)
            require(q.trace(result, manifest, data, q.references)["ieh"] is None, "Misleading trace")
    for key, value in (("commit", "bad"), ("tag", "v7.7"), ("titles", dict(zh="", en="x"))):
        bad = copy.deepcopy(entries)
        bad[0][key] = value
        try:
            validate_editions(bad)
        except ValueError:
            continue
        raise ValueError("Accepted invalid history " + key)
    print("OK edition lookup", len(entries), "records,", checked, "tags checked locally")
