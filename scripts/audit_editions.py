"""Test three repositories, including aliases and historical exceptions."""
import copy
import re
from build_research_index import MAIN, LANG, git, require
from research_editions import validate_editions, FORMAL, PA
import query_ieh as q


def audit_publications(root, manifest, data):
    from publication_lookup import catalog, query
    catalog_data = catalog(root / "machine-readable/publications.json")
    require(catalog_data["history"] == manifest["identity"]["editions"], "Publication history drift")
    works = catalog_data["works"]
    book = works["Book"]
    for lang, name in (("zh", "README.md"), ("en", "README_EN.md")):
        overview = root / ("RESEARCH_OVERVIEW_" + lang.upper() + ".md")
        for page in (root / name, overview):
            text = page.read_text(encoding="utf-8")
            require(all(x in text for x in (book["author"], book["orcid"], book["doi"],
                                            "v" + book["version"], "ANNOUNCEMENT.md")), "Stale front matter " + name)
        for work in works.values():
            if work.get("release_tag"):
                repo = work["release_url"].split("/")[4]
                tag_hit = query(catalog_data, repo + " " + work["release_tag"])
                require(tag_hit["work"]["doi"] == work["doi"], "Current tag returned as historical")
                label = work[lang] if lang == "zh" else {"Book": "IEH", "Dataset": "IEH Predictions Archive",
                                                        "Report": "IEH Mathematical Formalization Series"}[work["type"]]
                if lang == "zh" and work["type"] == "Book":
                    label = "信息存在性假说"
                term = label + ("最新发布" if lang == "zh" else " latest release")
                row = q.lookup(term, manifest, data, lang)["selected_edition"]
                require(row and row["commit"] == work["release_commit"], "Latest edition drift " + term)
            for field in ("doi", "concept_doi"):
                result = query(catalog_data, "https://doi.org/" + work[field].upper())
                require(result["work"]["doi"] == work["doi"] and
                        result["matched_by"] == ("concept_doi" if field == "concept_doi" else "version_doi"),
                        "Wrong DOI scope")
            require(query(catalog_data, work[lang])["work"]["doi"] == work["doi"], "Title drift")
    for code, item in catalog_data["components"].items():
        for work in works.values():
            for field in ("doi", "concept_doi"):
                try:
                    hit = query(catalog_data, work[field] + " " + code)
                except ValueError as error:
                    require(item["owner"] != work["type"] and str(error) == "wrong collection", "Lost component")
                else:
                    require(item["owner"] == work["type"] and hit["component_id"] == code, "Misattributed component")
    # Use an in-memory fixture only. Never invent tags in the publication catalog.
    test = copy.deepcopy(manifest)
    entries = test["identity"]["editions"]
    entries.append(dict(repository=FORMAL, tag="v9999.0.0", version="9999.0", commit="a"*40,
                        published_at=None, titles=dict(zh="模拟版本", en="Test edition")))
    validate_editions(entries)
    for lang, title in (("zh","数学形式化研究系列"), ("en","IEH Mathematical Formalization Series")):
        for version in ("v9999.0", "v9999.0.0"):
            row = q.lookup(title + " " + version, test, data, lang)["selected_edition"]
            require(row and row["repository"] == FORMAL and row["commit"] == "a"*40, "Formal edition mismatch")
    print("OK publication identifiers, component ownership and simulated formal edition")


def audit_editions(root, pred, manifest, data):
    audit_publications(root, manifest, data)
    from audit_discovery import run
    run(root, manifest, data)
    entries = manifest["identity"]["editions"]
    checked = 0
    for repo, directory in ((MAIN, root), (PA, pred), (FORMAL, root.parent / FORMAL)):
        # Check tags present in the checkout. Offline exports can omit Git metadata.
        if not (directory / ".git").exists():
            continue
        refs = set(git(directory, "tag", "--list").splitlines())
        for entry in entries:
            if entry["repository"] != repo or entry["tag"] not in refs:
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
        prefix = {MAIN:"IEH ", PA:"IEH Predictions Archive ", FORMAL:"IEH Mathematical Formalization Series "}[entry["repository"]]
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
