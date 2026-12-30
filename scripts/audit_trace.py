"""Regression tests for bilingual comparisons, scoped evidence and source ownership."""
import copy
from urllib.parse import unquote

from build_research_index import LANG, TYPES, require
import check_research_index as check
import query_ieh as query


CASES = (
    ("共同记忆足以让群体成为生命吗", "Is shared memory enough for a group to be alive?", "C01-IER"),
    ("共享词汇证明认知优势吗", "Does shared vocabulary imply cognitive superiority?", "C02-HDCT"),
    ("认知增强后人还能独立纠错吗", "Can people still correct errors after brain augmentation?", "C03-BS"),
    ("规避关停是否只是为了完成任务", "Can shutdown avoidance serve the task alone?", "C04-AI-IER"),
    ("是否愿为连续性付出性能代价", "Would an agent pay a performance cost for continuity?", "C05-PBP"),
    ("算力投资能让更多人负担得起服务吗", "Does compute investment improve affordability?", "C06-SPP"),
    ("物理闭环能否证明自治", "Does physical closure imply autonomy?", "C07-ASI"),
    ("复制就会产生独立生命吗", "Does copying imply independent life?", "C08-IR"),
    ("星际扩展会加快分化吗", "Does interstellar expansion accelerate diversification?", "C09-SC"),
    ("退出竞争与被动排除有何区别", "Is withdrawal from competition the same as exclusion?", "C10-HIEN"),
    ("强制对齐会加剧防御吗", "Can forced alignment intensify defensive behavior?", "C11-ALIGN"),
)


def audit_trace(manifest, data, docs, pa):
    rows = {r["id"]: r for name in TYPES[:-1] for r in data[name]}
    lines = {k: v.splitlines() for k, v in {**docs, **pa}.items()}
    checked = set()

    def run(term, lang):
        result = query.lookup(term, manifest, data, lang)
        return query.trace(result, manifest, data, query.references)

    def locate(link):
        if link in checked:
            return
        math = manifest["origins"]["formalization"]
        prefix = "" if math["dirty"] else "https://github.com/jacob-sha/{}/blob/{}/".format(
            math["repository"],math["commit"])
        if link.startswith(prefix) and unquote(link[len(prefix):]).split("#")[0] in math["files"]:
            # Section anchors are also replayed against the source checkout in audit_formal.
            return
        base, sep, loc = link.partition("/blob/")
        sha, _, tail = loc.partition("/")
        path, _, number = unquote(tail if sep else link).partition("#L")
        origin = manifest["origins"]["predictions" if path in pa else "main"]
        require(path in lines, "Unknown trace source " + path)
        if origin["dirty"]:
            require(not sep, "Local draft cited as committed")
        else:
            require(base == "https://github.com/jacob-sha/" + origin["repository"]
                    and sha == origin["commit"], "Trace source mismatch " + link)
        if number:
            require(0 < int(number) <= len(lines[path]) and lines[path][int(number)-1].strip(), link)
        checked.add(link)

    for zh, en, key in CASES:
        for lang, term in zip(LANG, (zh, en)):
            answer = run(term, lang)
            require(answer["matches"] == [key], "Comparison drift " + term)
            entry = answer["records"][key]
            require(entry["guide_interpretation"] == rows[key]["overview"][lang]
                    and entry["example_only"] == rows[key]["example"], "Wrong comparison " + key)
    for key, row in rows.items():
        signatures = []
        for lang in LANG:
            answer = run(key, lang)
            nodes = answer["records"]
            signatures.append({k: v["layer"] for k, v in nodes.items()})
            item = nodes[key]
            if "test_and_limits" in row:
                require(item["assessment"] == row["assessment"][lang] and
                        item["test_and_limits"] == row["test_and_limits"][lang], key)
            if "primary_claim" in row:
                require(item["limits"] == row["assessments"][lang]["limits"]
                        and item["mapped_claims"] == row["claims"], key)
                for ref in row["source_ids"]:
                    require(answer["external_sources"][ref] == rows[ref]["url"] and key in rows[ref]["notes"], ref)
            if "roles" in row:
                require(item["window"] == row["window"] and item["mapping_roles"] == row["roles"]
                        and item["falsification_excerpts"] == [t["excerpt"] for t in row["falsification"][lang]], key)
            for node in nodes.values():
                for role, link in node["references"].items():
                    if not role.startswith("external"):
                        locate(link)
        require(signatures[0] == signatures[1], "Bilingual source mismatch " + key)
    for lang in LANG:
        case = run("052 PBP", lang)
        nodes = case["records"]
        require(nodes["group:052"]["event_count"] == 1 and "PA-12" in nodes
                and nodes["C05-PBP.b"]["parent"] == "C05-PBP", "Lost PBP context")
        require(any(x["note"] == "052" and x["does_not_establish"] == "C05-PBP.b"
                    for x in case["boundaries"]), "Lost negative boundary")
        require(any(x["matrix_item"] == "C05-PBP.b" and "052" in x["notes_in_view"]
                    and "PA-12" in x["related_predictions"] for x in case["comparisons"]),
                "Wrong evidence-to-prediction path")
        shared = run("054 056", lang)["records"]
        require("group:054-056" in shared and set(shared["054"]["external_source_ids"])
                & set(shared["056"]["external_source_ids"]), "Lost shared scope")
        for entry in data["corollaries"]:
            if entry["registry_status"] == "Placeholder":
                code = entry["id"]
                require(run(code, lang)["records"][code]["layer"] == "registry", "Reserved ID promoted")
        require(not run("C999", lang)["records"], "Invented corollary")
    for key, field in (("C05-PBP", "overview"), ("C05-PBP.b", "assessment"),
                       ("052", "assessments"), ("PA-12", "falsification")):
        bad = copy.deepcopy(data)
        target = next(r for name in TYPES[:-1] for r in bad[name] if r["id"] == key)
        target[field]["en"] = "invalid"
        try:
            check.verify_sources(bad, manifest["coverage"], docs, pa)
        except ValueError:
            continue
        raise ValueError("Changed attribution accepted " + key)
    for label in ("main", "predictions"):
        altered = copy.deepcopy(manifest)
        if altered["origins"][label]["dirty"]:
            continue
        altered["origins"][label]["commit"] = "0" * 40
        key, role = ("C05-PBP", "chapter") if label == "main" else ("PA-12", "prediction")
        wrong = query.references(altered, rows[key], "en")[role]
        try:
            locate(wrong)
        except ValueError:
            continue
        raise ValueError("Bad fixed citation " + label)
    print("OK trace", len(CASES)*2, "comparisons", len(rows)*2, "bilingual records",
          len(checked), "source targets, 4 rejected mutations")
