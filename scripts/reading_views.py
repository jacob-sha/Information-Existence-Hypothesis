"""Generate compact, single-column companions. Keep all substantive text upstream."""
import json
import re
from urllib.parse import quote

from build_research_index import INDEX, LANG, PA, SUB, plain, require, rows

VIEWS = {lang: f"reading/IEH_{lang.upper()}.md" for lang in LANG}
ARCHIVE = f"https://github.com/jacob-sha/{PA}/blob/main/"


def local(text):
    return re.sub(r'\]\((?:\./)?(?!https?://|#)([^)]+)\)', r'](../\1)', text)


def anchor(key):
    return key.lower().replace(".", "-")


def item_id(cell):
    return plain(cell).split(" ")[0]


def claim_rows(matrix):
    for number, cells in rows(matrix):
        key = item_id(cells[0])
        if re.fullmatch(SUB, key):
            require(len(cells) == 4, f"Matrix row {number}")
            yield key, cells


def figures(docs, lang):
    result = []
    for name in sorted(docs):
        if not name.startswith(lang + "/"):
            continue
        chapter = docs[name]
        title = re.search(r"^# +(.+)", chapter, re.M)
        refs = re.findall(r"!\[([^\]]*)\]\((?:\.\./)?(figures/[^)]+)\)", chapter)
        require(len(refs) == chapter.count("!["), "Check figure markup " + name)
        if refs:
            require(title and all(alt.strip() for alt, _ in refs), "Missing figure context " + name)
            result.append((name, title[1], refs))
    return result


def render(docs, archive):
    views = {}
    axes = {}
    for lang in LANG:
        zh = lang == "zh"
        def t(cn, en):
            return cn if zh else en

        tag = lang.upper()
        guide = f"RESEARCH_OVERVIEW_{tag}.md"
        matrix = f"IEH_EVIDENCE_MATRIX_{tag}.md"
        other = t("IEH_EN.md", "IEH_ZH.md")
        entries = list(claim_rows(docs[matrix]))
        claims = dict(entries)
        require(len(entries) == len(claims), "Duplicate claim in " + matrix)
        records = {}
        for _, cells in rows(archive[INDEX]):
            if cells[0].startswith('<a id="pa-'):
                key = cells[0].split("</a>")[-1]
                require(len(cells) == 5 and key not in records, "Prediction index " + key)
                records[key] = cells
        images = figures(docs, lang)
        axes[lang] = (set(claims), set(records), [(n.split("/")[-1][:2], len(refs)) for n, _, refs in images])
        require(claims and records and images, "Incomplete reader inputs")
        for key, cells in claims.items():
            target = f'<a id="{anchor(key)}"></a>'
            require(target in cells[0] and docs[matrix].count(target) == 1,
                    f"Add a space and {target} to first cell of {key} in {matrix}")
        examples = re.findall(r"\[("+SUB+r")\]\(([^)]+)\)", docs[guide])
        for key, path in examples:
            require(key in claims and path == f"./{VIEWS[lang]}#{anchor(key)}",
                    "Wrong guide destination " + key)
        require(len(examples) == docs[guide].count('<a id="q'),
                "Missing reader navigation in " + guide)

        for key, path in re.findall(r"\[(PA-\d+)\]\(([^)]+)\)", docs[guide]):
            require(key in records and path == f"./{VIEWS[lang]}#{anchor(key)}",
                    "Wrong prediction destination " + key)
        home = f"[{t('研究问题','Research questions')}](../{guide})"
        cite = f"[{t('引用方法','How to cite')}](../{guide}#cite)"
        menu = " · ".join(f"[{title}](#{key})" for title, key in [
            (t("命题", "Claims"), "claims"), (t("预测", "Predictions"), "predictions"),
            (t("图件", "Figures"), "figures")])
        out = [
            t("# IEH 逐项查阅", "# IEH reader"),
            f"Jacob Sha · {home} · {cite} · [{t('English', '中文')}]({other})",
            menu,
            t("评级来自 IEH 实证矩阵。关联笔记不代表独立验证，预测登记不代表预测命中。引用外部研究时请另列原作者及原始来源。",
              "Assessments are from the IEH matrix. Linked notes need not be independent. Registration does not confirm a prediction. Credit external authors and cite their original sources separately."),
            '<a id="claims"></a>\n' + t("## 命题与证据边界", "## Claims and evidence limits"),
        ]
        def directory(keys):
            links = [f"[{k}](#{anchor(k)})" for k in keys]
            out.extend(" · ".join(links[i:i+4]) for i in range(0, len(links), 4))

        directory(claims)
        for key, (label, rating, limits, notes) in claims.items():
            target = anchor(key)
            chapter = local(label.split(' <a id=')[0])
            out.extend([
                f'<a id="{target}"></a>\n### {key}',
                f"**{rating}**",
                local(limits).replace("<br>", "\n\n"),
                t("关联笔记　", "Related notes · ") + local(notes),
                f"{chapter} · [{t('矩阵原行','Matrix row')}](../{matrix}#{target}) · "
                f"{home} · [{t('目录','Index')}](#claims) · [{t('English','中文')}]({other}#{target})",
            ])
        out.append('<a id="predictions"></a>\n' + t("## 预测与验证窗口", "## Predictions and windows"))
        out.append(f"[{t('状态说明及历史记录','Status definitions and history')}]({ARCHIVE}{quote(INDEX)})")
        if zh:
            out.append("状态沿用原档英文。Active 表示登记有效。日期为验证窗口或观察起点。")
        directory(records)
        for key, cells in records.items():
            label = cells[1 if zh else 2]
            link = re.fullmatch(r"\[([^]]+)\]\((?:\./)?([^)]+)\)", label)
            require(link and link[2] in archive and link[2].startswith(key+"-"), "Archive link " + key)
            title = f"[{link[1]}]({ARCHIVE}{quote(link[2])})"
            target = anchor(key)
            timing = cells[3]
            meta = json.loads(archive.get(f"metadata/{key}.json","{}"))
            if timing == "—" and meta.get("stage") == "before ASI":
                timing = t("硅基智慧实现自治之前","before ASI")
            if meta.get("original_window") and meta["original_window"] != timing:
                timing += t(" · 原始窗口 "," · Original window ") + meta["original_window"]
            if timing.endswith("→"):
                # Use the dated review from the archive rather than inventing a deadline.
                review = next((line for line in archive[INDEX].splitlines()
                               if line.startswith(f"- [{key}](#{target})")), "")
                date = re.search(r"\d{4}-\d{2}-\d{2}", review)
                if date and "First review" in review:
                    timing += t(f" 首审 {date[0]}，此后每年审查，无固定出现期限。",
                                f" First review {date[0]}, then annually. No fixed emergence deadline.")
            out.extend([
                f'<a id="{target}"></a>\n### {key}',
                f"**{cells[4]}** · {timing}",
                title,
                f"[{t('双语原档索引','Archive index')}]({ARCHIVE}{quote(INDEX)}#{target}) · "
                f"{home} · [{t('目录','Index')}](#predictions) · [{t('English','中文')}]({other}#{target})",
            ])
        out.append('<a id="figures"></a>\n' + t("## 图件与章节", "## Figures by chapter"))
        out.append(t("图示用于解释理论。请按章节核对论述，按矩阵核对证据。",
                     "Figures illustrate the theory. Check the chapter for the argument and the matrix for evidence."))
        for name, title, refs in images:
            out.append(f"### [{title}](../{name})")
            out.extend(f"[{i} · {alt}](../{path})" for i, (alt, path) in enumerate(refs, 1))
        out.append(f"{home} · {cite} · {menu}")
        views[VIEWS[lang]] = ("\n\n".join(out) + "\n").encode()
    require(axes["zh"] == axes["en"], "Reader language mismatch")
    return views


def check_navigation(root, pred):
    """Check projected local destinations, including cross-repo links, without network."""
    from urllib.parse import unquote, urlsplit
    from build_research_index import MAIN

    origins = {MAIN: root, PA: pred}
    home = f"https://github.com/jacob-sha/{MAIN}/blob/main/"
    front = (pred / "README.md").read_text("utf-8-sig")
    pages = [pred / "README.md"]
    for lang, name in VIEWS.items():
        guide = f"RESEARCH_OVERVIEW_{lang.upper()}.md"
        for target in (name + "#predictions", guide):
            require(home + target in front, "Prediction home missing " + target)
        pages.extend([root / name, root / guide])
        view = (root / name).read_text("utf-8-sig")
        require(not re.search(r"(?mi)^\s*\||<table|<pre|<img|^ {4}\S", view),
                "Wide layout in " + name)
        ids = re.findall(r'<a id="([^"]+)"></a>', view)
        require(len(ids) == len(set(ids)), "Duplicate reader anchor " + name)
        matrix = (root / f"IEH_EVIDENCE_MATRIX_{lang.upper()}.md").read_text("utf-8-sig")
        require(f"](./{name}#claims)" in matrix, "Missing matrix entry " + name)
    checked = 0
    texts = {}
    for page in pages:
        for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text("utf-8-sig")):
            parts = urlsplit(link)
            path = unquote(parts.path)
            if parts.netloc:
                match = re.fullmatch(r"/jacob-sha/([^/]+)/blob/main/(.+)", path)
                if parts.netloc != "github.com" or not match or match[1] not in origins:
                    continue
                dest = origins[match[1]] / match[2]
            else:
                dest = page.parent / path if path else page
            dest = dest.resolve()
            require(any(dest.is_relative_to(repo.resolve()) for repo in origins.values())
                    and dest.is_file(), "Broken reader path " + link)
            if parts.fragment:
                if dest not in texts:
                    texts[dest] = dest.read_text("utf-8-sig")
                fragment = unquote(parts.fragment)
                headings = re.findall(r"^#+ +(.+)$", texts[dest], re.M)
                slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                require(f'id="{fragment}"' in texts[dest] or fragment in slugs, "Broken destination " + link)
            checked += 1
    print("OK reader and archive navigation", checked)
