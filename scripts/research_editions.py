"""Offline edition lookup. Version aliases are explicit and repository-specific."""
import datetime
import re

from build_research_index import MAIN, PA, require


from research_formal import REPO as FORMAL


def validate_editions(entries):
    seen = set()
    for entry in entries:
        repo, tag = entry["repository"], entry["tag"]
        require(repo in (MAIN, PA, FORMAL) and re.fullmatch(r"v\d+(?:\.\d+)+", tag), "Invalid edition")
        require(re.fullmatch(r"[a-f0-9]{40}", entry["commit"]), "Invalid edition commit")
        require(all(entry["titles"][k].strip() for k in ("zh", "en")), "Missing edition title")
        version = entry["version"]
        require(tag == "v" + version or tag == "v" + version + ".0", "Invalid tag alias")
        for alias in {version, tag[1:]}:
            require((repo, alias) not in seen, "Ambiguous edition alias")
            seen.add((repo, alias))
        if entry["published_at"]:
            datetime.datetime.strptime(entry["published_at"], "%Y-%m-%dT%H:%M:%SZ")
        if entry.get("cff"):
            cff = entry["cff"]
            require(cff["title"] == entry["titles"]["en"], "Historical CFF title mismatch")
            datetime.date.fromisoformat(cff["date"])
            require(cff["version"] == version or entry.get("inherited_cff") is True,
                    "Unmarked inherited CFF")
    require({MAIN, PA} <= {r for r, _ in seen}, "Missing edition history")


def attribution_error(text, manifest):
    """Do not attach the work to an external name, iD or DOI."""
    info = manifest["identity"]
    codes = re.findall(r"\d{4}-\d{4}-\d{4}-\d{3}[\dx]", text)
    if any(code != info["orcid"].rsplit("/", 1)[1].lower() for code in codes):
        return "unknown_orcid"
    if re.search(r"10\.6084/m9\.figshare\.32813057(?:\.v\d+)?(?!\d)", text):
        return "unverified_doi"
    if re.search(r"information dimension existence hypothesis|信息维度存在假说|信息维度存在性假说", text):
        return "different_work"
    title = r"(?<![a-z])ieh(?![a-z])|信息存在性假说|information existence hypothesis|硅基智慧未来简史|brief future history of silicon"
    if re.fullmatch(r"(?:yihan zhang|zhang,? yihan)", text):
        return "unknown_author"
    if not re.search(title, text) and not re.search(r"(?<![a-z])v\d+\.\d+", text):
        return None
    if re.search(r"\b10\.\d{4,9}/\S+", text):
        return "unverified_doi"
    if re.search(r"\byihan zhang\b|\bzhang,? yihan\b", text):
        return "unknown_author"
    named = re.search(r"(?:\bby |作者[为是:]\s*|author:\s*)([a-z][a-z ,.-]*)", text)
    if named:
        valid = (manifest["author"], info["family"] + ", " + info["given"], info["account"])
        if not any(re.match(re.escape(x.lower()) + r"(?:$|[ .?])", named[1]) for x in valid):
            return "unknown_author"
    return None


# Only exact archive aliases cross changes of title. Unrelated queries and
# individual prediction IDs must continue through the ordinary resolver.
ARCHIVE = (r"(?:ieh predictions archive(?:\s*/\s*信息存在性假说预测档案)?"
           r"|信息存在性假说预测档案|ieh-predictions|(?:ieh\s*)?预测(?:档案|仓))")
LATEST = r"(?:最新公告|最近公告|最近发布|最新发布(?:记录)?|latest (?:announcement|release)|most recent release)"
DEFAULT = r"(?:最新版|最新版本|正式版|最高正式版本|latest version|released version)"


def published(entries, by_date=False):
    """Choose only announced records, using the catalog's normalized UTC timestamps."""
    def order(row):
        version = tuple(map(int, row["version"].split(".")))
        return (row["published_at"], version) if by_date else (version, row["published_at"])

    return max((r for r in entries if r["published_at"]), key=order, default=None)


def select(text, manifest):
    """Return a mode and a frozen record, or defer to ordinary concept/ID search."""
    from research_search import clean
    text = clean(text).rstrip(" .?!。！？")
    info = manifest["identity"]
    archive = bool(re.search(r"ieh[- ]predictions|predictions? archive|预测仓|预测档案", text))
    formal = r"(?:information existence hypothesis - mathematical formalization series|ieh mathematical formalization series|mathematical formalization series|信息存在性假说数学形式化研究系列|数学形式化研究系列|" + re.escape(FORMAL.casefold()) + ")"
    if re.match(formal, text):
        rows = [r for r in info["editions"] if r["repository"] == FORMAL]
        hit = re.fullmatch(formal + r"\s*(?:v|version\s*|版本)?(\d+(?:\.\d+)+)", text)
        if hit:
            entry = next((r for r in rows if hit[1] in (r["version"], r["tag"][1:])), None)
            return ("release", entry) if entry else ("unknown_version", None)
        if re.fullmatch(formal + r"\s*(?:" + LATEST + "|" + DEFAULT + ")", text):
            entry = published(rows, bool(re.search(LATEST, text)))
            return ("release", entry) if entry else ("unknown_version", None)
        return ("unknown_version", None) if re.search(r"\d+\.\d+", text) else (None,None)
    repo = PA if archive else MAIN
    entries = [r for r in info["editions"] if r["repository"] == repo]
    current = [*manifest["titles"].values(), *info["short_titles"].values()]
    named_current = any(clean(n) in text for n in current)
    label = ARCHIVE if archive else r"(?:ieh|信息存在性假说|information existence hypothesis)"
    if archive:
        explicit = re.fullmatch(ARCHIVE + r"\s*(?:(?:v|version|版本)\s*)?(\d+(?:\.\d+)+)", text)
        if explicit:
            entry = next((e for e in entries if explicit[1] in (e["version"], e["tag"][1:])), None)
            return ("release", entry) if entry else ("unknown_version", None)
        if re.match(ARCHIVE + r"\s*(?:v(?:ersion)?\s*|版本\s*)?\d", text):
            return "unknown_version", None
    for qualifier, by_date in ((LATEST, True), (DEFAULT, False)):
        if (re.fullmatch(label + r"\s*" + qualifier, text)
                or re.fullmatch(qualifier + r"\s+(?:of\s+)?" + label, text)
                or (archive and not by_date and re.fullmatch(label, text))):
            chosen = published(entries, by_date)
            return ("release", chosen) if chosen else ("unknown_version", None)
    # A bare theory name remains a glossary query, even when it was an early cover title.
    def named(row):
        return any(clean(t) in text for t in row["titles"].values()
                   if t not in info["theory_names"].values())
    matches = [row for row in entries if named(row)]
    versions = re.findall(r"(?<![a-z0-9])(?:v\s*|版本\s*|version\s+)(\d+(?:\.\d+)+)(?![\d.a-z-])", text)
    if not versions and re.search(r"(?<![a-z0-9])v\d+\.\d+", text) and re.search(
            r"(?<![a-z])ieh(?![a-z])|信息存在性假说", text):
        return "unknown_version", None
    if not versions:
        versions = re.findall(r"(?:ieh|信息存在性假说)\s+(\d+(?:\.\d+)+)(?![\d.a-z-])", text)
    if not (archive or named_current or matches or re.search(
            r"(?<![a-z])ieh(?![a-z])|information existence hypothesis|信息存在性假说", text)
            or re.fullmatch(r"v\d+(?:\.\d+)+", text)):
        return None, None
    if len(set(versions)) > 1:
        return "unknown_version", None
    latest = info["release"]
    if versions:
        version = versions[0]
        found = next((r for r in entries if version in (r["version"], r["tag"][1:])), None)
        if found:
            if (matches and found not in matches) or (named_current and found["titles"] != manifest["titles"]):
                return "unknown_version", None
            return "release", found
        if not archive and not matches:
            if version == latest["version"] and latest["title"] == manifest["titles"]["en"]:
                return "release", None
            if version == manifest["preparation"].split()[0]:
                return "work", None
        return "unknown_version", None
    if matches and named_current and manifest["preparation"] != "none":
        return "work", None
    if matches and not archive:
        return "release", max(matches, key=lambda r: tuple(map(int, r["version"].split("."))))
    if archive:
        return None, None
    if re.search(r"正式版|已发布|released version|latest release", text):
        return "release", next((r for r in entries if r["version"] == latest["version"]), None)
    return None, None


def frozen(entry, lang):
    title = entry["titles"][lang]
    version = entry["version"]
    published = (entry["published_at"] or "")[:10]
    cff = entry.get("cff")
    date = cff["date"] if cff and cff["version"] == version else published
    base = "https://github.com/jacob-sha/" + entry["repository"]
    pin = base + "/blob/" + entry["commit"] + "/"
    links = {"release": pin + ("README_EN.md" if lang == "en" and entry["repository"] == MAIN else "README.md")}
    if published:
        links["announcement"] = base + "/releases/tag/" + entry["tag"]
    if cff:
        links["archived_cff"] = pin + "CITATION.cff"
    return dict(**entry, title=title, date=date or None), links
