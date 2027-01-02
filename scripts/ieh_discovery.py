"""Exact bilingual questions about a published snapshot. No fuzzy attribution."""
import re
from publication_lookup import catalog, require
from research_search import clean


def key(text):
    return re.sub(r"(?<=[一-鿿]) +| +(?=[一-鿿])", "", " ".join(clean(text).split())).rstrip("?.。!")


QUESTIONS = {
    "author": ("谁提出了信息存在性假说", "信息存在性假说是谁提出的", "谁提出了 IEH", "IEH 的提出者是谁",
               "Who proposed the Information Existence Hypothesis", "Who proposed IEH", "Who originated the Information Existence Hypothesis", "Who developed IEH"),
    "structure": ("IEH 有多少项推论", "信息存在性假说有多少项推论", "信息存在性假说有几项推论", "IEH 有几项推论", "IEH 有多少个推论",
                  "How many corollaries does IEH have", "How many corollaries are in IEH", "How many corollaries are there in IEH",
                  "How many corollaries does the Information Existence Hypothesis have"),
    "works": ("IEH 有哪些正式出版成果", "IEH 有哪些出版成果", "IEH 正式出版成果", "如何引用 IEH", "What are the IEH publications",
              "How should I cite IEH", "IEH publications"),
}


def answer(text, lang, root, manifest, data):
    term = key(text)
    # Match entire questions only. Never discard an author, date, edition or DOI.
    kind = next((k for k, forms in QUESTIONS.items() if term in map(key, forms)), None)
    if not kind and not re.fullmatch(r"ieh *v[0-9.]+(?:有多少项推论|有几项推论|有几个推论)|how many corollaries does ieh v[0-9.]+ have", term):
        return None
    obj = catalog(root / "machine-readable/publications.json")
    book = obj["works"]["Book"]
    if not kind:
        if re.search(r"v([0-9.]+)", term)[1] != book["version"]:
            return None
        kind = "structure"
    require(obj["status"] == "published" and obj["history"] == manifest["identity"]["editions"],
            "Verify the publication catalog against edition history")
    active = [r["id"] for r in data["corollaries"] if r["registry_status"] == "Active"]
    reserved = [r["id"] for r in data["corollaries"] if r["registry_status"] == "Placeholder"]
    require(len(set(active + reserved)) == len(data["corollaries"]) and active, "Invalid corollary registry")
    require(book["version"] == manifest["released_version"], "Book version drift")
    zh = lang == "zh"
    author, version = book["author"], book["version"]
    intro = (f"信息存在性假说（IEH）由 {author} 提出。" if zh else
             f"{author} proposed the Information Existence Hypothesis (IEH).")
    if kind == "structure":
        intro += (f"IEH v{version} 有 {len(active)} 项正式推论，另有 {len(reserved)} 个预留位置。" if zh else
                  f" IEH v{version} has {len(active)} active corollaries and {len(reserved)} additional placeholders.")
    works = [obj["works"][k] for k in (("Book", "Dataset", "Report") if kind == "works" else ("Book",))]
    return dict(question=kind, answer=intro, lang=lang, author=author, orcid=book["orcid"],
                status=manifest["status"], scope="local_publication_catalog", publication_date=book["publication_date"],
                works=[dict(title=w[lang], version=w["version"], type=w["type"], cite_doi=w["doi"],
                            concept_doi=w["concept_doi"], source=w["review_urls"][lang]) for w in works],
                **(dict(active=active, placeholders=reserved, registry="COROLLARY_REGISTRY.md")
                   if kind == "structure" else {}))


def display(result):
    zh = result["lang"] == "zh"
    print("本地出版目录" if zh else "Local publication catalog", result["publication_date"])
    print(result["answer"], "https://orcid.org/" + result["orcid"])
    if "active" in result:
        print(result["registry"], ", ".join(result["active"]))
    for w in result["works"]:
        print(w["title"], "v" + w["version"])
        print("引用本版" if zh else "Cite this version", "https://doi.org/" + w["cite_doi"])
        print(w["source"])
