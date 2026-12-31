"""Read-only replay of formalization records, bilingual routes and citation boundaries."""
import copy
import contextlib
import io
from urllib.parse import unquote

import query_ieh as query
import research_formal as formal
from build_research_index import require, LANG, read_public


def audit_formal(root, manifest, data):
    checkout = root.parent/formal.REPO
    formal.replay(checkout, manifest, data)
    table = formal.records(data)
    origin = manifest["origins"]["formalization"]
    prefix = "" if origin["dirty"] else f"https://github.com/jacob-sha/{formal.REPO}/blob/{origin['commit']}/"
    targets = set()
    count = 0
    for key, row in table.items():
        parent = table[row.get("paper", key)]
        for lang in LANG:
            answer = query.lookup(key, manifest, data, lang)
            with contextlib.redirect_stdout(io.StringIO()):
                query.render(answer)
            trace = query.trace(answer, manifest, data, query.references)
            nodes = trace["records"]
            require(trace["matches"] == [key], "Misrouted " + key)
            paper = nodes[parent["id"]]
            require(paper["title"] == parent["title"][lang] and paper["version"] == parent["version"]
                    and paper["author"] == manifest["author"] and paper["orcid"] == manifest["identity"]["orcid"],
                    "Citation attribution " + key)
            require(parent["prediction"] in nodes and set(parent["matrix"]) <= nodes.keys(), "Context " + key)
            if "paper" in row:
                for field in ("claim","status","counterevidence"):
                    if field in row:
                        require(nodes[key][field] == row[field][lang], "Entry translation " + key)
                require(set(nodes[key]["references"]) == set(row["sections"]), "Lost sections")
            else:
                require(query.rank(row["title"][lang],data,manifest)[0] == key, "Title " + key)
                for target in [row["prediction"], *row["matrix"], *row["corollaries"]]:
                    reverse = query.lookup(target, manifest, data, lang)["results"][0]
                    require(key in reverse["related"], "Missing reverse link " + target)
            for link in nodes[key]["references"].values():
                require(link.startswith(prefix), "Wrong revision " + link)
                path, _, anchor = unquote(link[len(prefix):]).partition("#")
                require(path in (parent["basis"][lang], parent["cff"], parent["record"]), "Source " + path)
                if anchor:
                    require(path == parent["basis"][lang] and
                            read_public(checkout,path).count('id="'+anchor+'"') == 1, "Anchor " + link)
                targets.add(link)
            count += 1

    for paper in data[formal.KINDS[0]]:
        for topic in paper.get("search_terms", []):
            for lang, prefix in (("zh", "数学推演 "), ("en", "Mathematical analysis: ")):
                text = prefix + topic[lang.upper()]
                results = query.lookup(text, manifest, data, lang, limit=len(table))
                keys = topic["related_ids"] or [paper["id"]]
                require([hit["match"] for hit in results["results"]] == keys, "Topic "+text)
                trace = query.trace(results, manifest, data, query.references)
                for key in keys:
                    require(set(topic["sections"]) <= trace["records"][key]["references"].keys(),
                            "Topic anchor "+text)
        alias = paper.get("aliases", {})
        if not alias:
            continue
        cases = {alias["version"]: [*alias["title"].values(), alias["bibtex_key"]]}
        for path in alias["documents"].values():
            if path not in paper["basis"].values():
                cases[alias["version"]].extend((path, path.split("/")[-1]))
        for version, draft in alias.get("earlier", {}).items():
            path = draft["document"]
            cases[version] = [draft["title"], path, path.split("/")[-1]]
        for version, names in cases.items():
            pinned = paper["history"][version]
            urls = {pinned} if isinstance(pinned, str) else set(pinned.values())
            for name in names:
                for lang in LANG:
                    answer = query.lookup(name, manifest, data, lang)
                    require(answer["match_mode"] == "formalization_alias" and
                            answer["results"][0]["match"] == paper["id"], "Lost alias "+name)
                    trace = query.trace(answer, manifest, data, query.references)
                    refs = trace["records"][paper["id"]]["references"]
                    require({v for k,v in refs.items() if k.startswith("historical_")} == urls,
                            "Wrong historical edition "+name)
    for row in data[formal.KINDS[1]]:
        parent = table[row["paper"]]
        if "context_links" not in parent:
            continue
        ctx = parent["context_links"][row["id"]]
        entry_targets = set(ctx["theory"] + ctx["predictions"])
        for lang in LANG:
            answer = query.lookup(row["id"], manifest, data, lang)
            node = query.trace(answer, manifest, data, query.references)["records"][row["id"]]
            require(node["entry_context"] == ctx and node.get("scope") == row.get("scope", {}).get(lang)
                    and node.get("display_order") == parent["display_order"].get(row["id"]), "Entry fields")
            actual = {e["target"] for e in answer["results"][0]["formalization_links"]
                      if e["scope"] == "entry" and e["source"] == row["id"]}
            require(actual == entry_targets, "Entry targets "+row["id"])
        for target in entry_targets:
            reverse = query.lookup(target, manifest, data)["results"][0]
            require(row["id"] in reverse["related"], "Missing entry backlink "+target)
    invalid = ("F99-C3", "F01-C999", "IEH-F02 v99.9", "F01-C3 by John Doe",
               "IEH-F02 0000-0000-0000-0000", "IEH-F01 doi:10.1234/unknown")
    for q in invalid:
        require(not query.lookup(q, manifest, data)["results"], "False positive " + q)
    for phrase, expected in (("硅基寒武纪的数学推导","IEH-F01"),
                              ("Mathematical derivation: Economic growth","IEH-F02")):
        require(query.rank(phrase,data,manifest)[0] == expected, "Keyword route " + phrase)
    for phrase in ("F01-C3 PA-01", "F02-C5 C06-SPP.a"):
        mix = query.lookup(phrase,manifest,data)
        require(mix["requested_context"] == phrase.split(), "Mixed identifiers " + phrase)
    require(query.rank("C3",data,manifest)[0]=="C03-BS", "Legacy C3")
    for label, mutate in [
        ("orphan entry", lambda d: d["formalization-claims"][0].update(paper="IEH-F99")),
        ("lost translation", lambda d: d["formalization-claims"][0]["claim"].pop("en")),
        ("inferred support", lambda d: d["relationships"][-1].update(relation="supports")),
        ("lost relation", lambda d: d["relationships"].pop()),
    ]:
        changed = copy.deepcopy(data)
        mutate(changed)
        try:
            formal.validate_graph(changed)
        except (ValueError,KeyError):
            continue
        raise ValueError("Accepted " + label)
    print("OK formalization queries",count,"targets",len(targets),"pinned",0 if origin["dirty"] else len(targets),
          "invalid searches rejected",len(invalid),"mutations rejected",4)
