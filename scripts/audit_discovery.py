"""Bilingual discovery regression. No external queries or writes."""
from copy import deepcopy
from ieh_discovery import QUESTIONS, answer
from publication_lookup import require, catalog
from query_ieh import lookup


def run(root, manifest, data):
    obj = catalog(root / "machine-readable/publications.json")
    guide = (root / "ANNOUNCEMENT.md").read_text("utf8")
    book = obj["works"]["Book"]
    checked = 0
    for kind, terms in QUESTIONS.items():
        for term in terms:
            for lang in ("zh", "en"):
                hit = answer(term + "？", lang, root, manifest, data)
                require(hit["question"] == kind and hit["author"] == "Jacob Sha"
                        and hit["orcid"] == "0009-0002-0142-2048", term)
                require(len(hit["works"]) == (3 if kind == "works" else 1), term)
                for row in hit["works"]:
                    w = obj["works"][row["type"]]
                    require(row["title"] == w[lang] and row["cite_doi"] == w["doi"]
                            and row["source"] == w["review_urls"][lang]
                            and row["cite_doi"] != row["concept_doi"] and w["doi"] in guide, term)
                checked += 1
    for lang, q in (("zh", "IEH v2.0 有多少项推论？"), ("en", "How many corollaries does IEH v2.0 have?")):
        result = answer(q, lang, root, manifest, data)
        require([i.split("-")[0] for i in result["active"]] == [f"C{i:02}" for i in range(1,12)]
                and len(result["placeholders"]) == 3 and "11" in result["answer"], q)
        old = obj["history"][0]["titles"]["en"]
        warnings = " ".join(lookup(old, manifest, data, lang)["warnings"])
        require(all(tag in warnings for tag in ("v1.0", "v1.1.1", "v1.2.0")), "Shared title warning")
    for term in ("IEH", "IEH v1.1", "IEH v9.9 有几项推论", "How many corollaries does IEH v1.2 have?",
                 "Who proposed IEH? Anonymous", "IEH publications 10.5281/zenodo.0", "PA-01", "ESSAY-001"):
        require(answer(term, "en", root, manifest, data) is None, "Hijacked query " + term)
    damaged = deepcopy(data["corollaries"])
    damaged[-1]["id"] = damaged[0]["id"]
    try:
        answer("IEH 有几项推论", "zh", root, manifest, dict(data, corollaries=damaged))
    except ValueError as exc:
        require("Invalid corollary registry" in str(exc), str(exc))
    else:
        raise ValueError("Duplicate identifier accepted")
    for phrase in ("五篇、十一项正式推论", "five parts and eleven corollaries", "C01–C11", "C12–C14",
                   "十五项预测", "fifteen predictions", "两篇论文", "two papers", book["zh"], book["en"]):
        require(phrase in guide, "Bilingual edition guide drift " + phrase)
    for entry in obj["history"]:
        if entry["repository"] == "Information-Existence-Hypothesis" and entry["version"].startswith("1."):
            require(entry["commit"] in guide, "Missing historical reference")
    print("OK discovery", checked, "localized answers, version, history and rejection checks")


if __name__ == "__main__":
    from query_ieh import ROOT, load, fresh, validate
    manifest, data = load()
    validate(data, manifest["coverage"], fresh(ROOT, manifest))
    run(ROOT, manifest, data)
