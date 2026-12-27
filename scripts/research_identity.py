"""Publication identity. Keep release metadata separate from current book titles."""
import datetime
import re

from build_research_index import LANG, digest, one, pair, read_public, require, versions

PROFILE = "machine-readable/README.md"
BOOKS = ("README.md", "README_EN.md")


def valid_orcid(uri):
    if not re.fullmatch(r"https://orcid.org/(?:\d{4}-){3}\d{3}[\dX]", uri):
        return False
    number = uri.rsplit("/", 1)[1].replace("-", "")
    total = 0
    for digit in number[:-1]:
        total = (total + int(digit)) * 2 % 11
    return number[-1] == "0123456789X"[(12 - total) % 11]


def metadata(root, docs, reader=read_public):
    files = {path: reader(root, path) for path in (*BOOKS, "CITATION.cff", PROFILE)}
    cff = files["CITATION.cff"]
    # Parse the project's single-author top-level CFF, never a nested reference.
    def field(key, text=cff):
        values = re.findall(r"^" + key + r':[ \t]*(.+)$', text, re.M)
        require(len(values) == 1, "Missing or ambiguous citation field " + key)
        return values[0].strip().strip("\"'")

    authors = one(r"^authors:\s*\n((?:[ \t]+[^\n]+\n)+)", cff, "authors")
    family = field(r"- family-names", authors)
    given = field(r"    given-names", authors)
    author = given + " " + family
    account = field("repository-code").split("/")[-2]
    require(account == "jacob-sha", "Unexpected repository owner")
    uri = field("ORCID", files[PROFILE])
    require(valid_orcid(uri), "Invalid ORCID URI or check digit")
    if re.search(r"^    orcid:", authors, re.M):
        require(field("    orcid", authors) == uri, "ORCID attribution drift")
    release = dict(title=field("title"), date=datetime.date.fromisoformat(field("date-released")).isoformat(),
                   version=field("version"))
    titles, short = {}, {}
    for lang, path in zip(LANG, BOOKS):
        book = files[path]
        short[lang] = one(r"^# (.+)$", book, path)
        subtitle = one(r"^### (.+)$", book, path)
        titles[lang] = short[lang] + ("" if lang == "zh" else ": ") + subtitle
        require(f"**{author}**" in book.splitlines(), "Author drift " + path)
    theory = one(r"^\*\*Theoretical Framework: (.+?) \(IEH\)\*\*$", files[BOOKS[1]], "framework")
    zh = one(r"^\*\*理论基础：(.+?)（" + re.escape(theory) + r"，IEH）\*\*$", files[BOOKS[0]], "理论基础")
    if release["title"] != titles["en"]:
        require("(in preparation)" in files[BOOKS[1]], "Current book has no matching release or draft")
    for lang in LANG:
        path = "RESEARCH_OVERVIEW_" + lang.upper() + ".md"
        lines = [line.replace("<br>", "").strip("* ") for line in docs[path].splitlines()]
        require(all(t in lines for t in titles.values()) and
                any(line.startswith("**" + author + "** ·") for line in docs[path].splitlines()),
                "Bilingual attribution drift " + path)
    labels = versions(root, docs, lambda _, path: files[path])
    require(release["version"] == labels["released_version"], "Release version mismatch")
    return dict(author=author, theory=theory, titles=titles, **labels,
                identity=dict(orcid=uri, account=account, given=given, family=family,
                              orcid_source="author_supplied", short_titles=short,
                              theory_names=pair(zh, theory), release=release,
                              sources={"CITATION.cff": digest(cff.encode()), PROFILE: digest(uri.encode()),
                                       **{path: digest((author + "\n" + titles[l]).encode())
                                          for l, path in zip(LANG, BOOKS)}}))


def verify_metadata(root, manifest, docs):
    for key, value in metadata(root, docs).items():
        require(manifest.get(key) == value, "Stale or incorrect attribution: " + key)


def publication(text, manifest):
    """Resolve a bibliographic query only. Explicit item IDs are handled first."""
    from research_search import clean
    info = manifest["identity"]
    release = info["release"]
    person = [manifest["author"], info["family"] + ", " + info["given"], info["account"],
              info["orcid"], info["orcid"].split("/")[-1]]
    names = [*manifest["titles"].values(), *info["short_titles"].values()]
    if text in map(clean, person) or text in ("orcid: " + person[-1], "orcid " + person[-1]):
        return "author"
    historical = clean(release["title"]) in text
    if text == clean(release["title"]):
        return "release"
    current = any(clean(name) in text for name in names)
    if not current and any(clean(name) in text for name in person[:3]) and re.search(
            r"作品|书名|著作|books?|works?|publications?", text):
        return "work"
    if not historical and not current and not re.search(r"\bieh\b|信息存在性假说|information existence hypothesis", text, re.I|re.ASCII):
        return None
    if re.search(r"\bieh by ", text, re.ASCII) and not any(clean(n) in text for n in person[:3]):
        return "unknown_author"
    version = re.search(r"(?:\bv|版本\s*|version\s+)(\d+(?:\.\d+)+)", text, re.ASCII)
    if version:
        if version[1] == release["version"]:
            return "release" if not current or release["title"] in names else "unknown_version"
        if historical or version[1] != manifest["preparation"].split()[0]:
            return "unknown_version"
        return "work"
    if historical or re.search(r"正式版|已发布|released version|latest release", text):
        return "release"
    if re.search(r"谁提出|作者|谁是|who (?:proposed|wrote|developed)|author|by " + re.escape(clean(person[0])), text):
        return "author"
    if current or re.search(r"引用|书名|cite|citation|orcid|title of|版本", text):
        return "work"


def citation(manifest, key, lang):
    info = manifest["identity"]
    released = info["release"]
    if key == "release" or manifest["preparation"] == "none":
        return f'{manifest["author"]}. {released["title"]}. v{released["version"]}, {released["date"]}.'
    state = manifest["preparation"]
    if lang == "zh":
        state = state.replace("(unreleased)", "（尚未发布）")
    return f'{manifest["author"]}. {manifest["titles"][lang]}. v{state}.'
