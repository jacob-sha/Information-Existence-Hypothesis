"""Small, source-bound projections of the existing IEH graph. No second dataset."""
from build_research_index import TYPES
import research_formal as formal


def trace(result, manifest, data, references):
    lang = result["lang"]
    rows = {r["id"]: r for name in TYPES[:-1] for r in data[name]}
    rows.update(formal.records(data))
    selected = [hit["match"] for hit in result["results"]]
    requested = list(dict.fromkeys(selected + result["requested_context"]))
    nodes = {}
    context = {}
    for edge in data["relationships"]:
        if edge["relation"] == "research_context":
            context.setdefault(edge["source"], []).append(edge["target"])

    def emit(key):
        if key in nodes or key not in rows:
            return
        row = rows[key]
        refs = references(manifest, row, lang)
        item = nodes[key] = {"references": refs}
        if "entries" in row:
            item.update(layer="formalization",title=row["title"][lang],version=row["version"],
                        author=row["author"],orcid=row["orcid"],peer_reviewed=row["peer_reviewed"],
                        ai_assisted=row["ai_assisted"],entries=row["entries"],prediction=row["prediction"],
                        prediction_snapshot=row["prediction_snapshot"],matrix=row["matrix"])
        elif "paper" in row:
            item.update(layer="formalization_entry",paper=row["paper"],claim=row["claim"][lang],
                        status=row["status"][lang],sections=row["sections"])
            parent = rows[row["paper"]]
            if "scope" in row:
                item["scope"] = row["scope"][lang]
            if key in parent.get("display_order", {}):
                item["display_order"] = parent["display_order"][key]
            if key in parent.get("context_links", {}):
                item["entry_context"] = parent["context_links"][key]
            if "counterevidence" in row:
                item["counterevidence"] = row["counterevidence"][lang]
        elif "definition" in row:
            item.update(layer="glossary", name=row["name"][lang], definition=row["definition"][lang])
        elif "registry_status" in row:
            item.update(layer="registry", title=row["title"][lang], status=row["registry_status"])
            if row["registry_status"] == "Active":
                item.update(layer="theory", question=row["questions"][lang],
                            guide_interpretation=row["overview"][lang], example_only=row["example"])
        elif "test_and_limits" in row:
            item.update(layer="matrix", parent=row["parent"], assessment=row["assessment"][lang],
                        test_and_limits=row["test_and_limits"][lang], linked_notes=row["notes"],
                        related_predictions=context.get(key, []))
        elif "roles" in row:
            item.update(layer="prediction", title=row["title"][lang], version=row["version"],
                        registered=row["created"], window=row["window"], declared_window=row["declared_window"],
                        stage=row.get("stage"), original_window=row.get("original_window"),
                        window_type=row.get("window_type"), subwindows=row.get("subwindows",[]),
                        review_scope=row.get("review_scope",{}).get(lang), progress=row["progress"], evidence_status=row["evidence_status"],
                        status=row["source_status"], mapping_roles=row["roles"],
                        statement_excerpt=row["statement"][lang]["excerpt"],
                        falsification_excerpts=[t["excerpt"] for t in row["falsification"][lang]])
        elif "primary_claim" in row:
            notes = row["assessments"][lang]
            item.update(layer="evidence_note", title=row["title"][lang], version=row["version"],
                        editorial_status=row["editorial_status"][lang], primary_mapping=row["primary_claim"],
                        mapped_claims=row["claims"], original_corollaries=row["original_corollaries"],
                        observation=notes["observation"], limits=notes["limits"],
                        evidence_role=row["evidence_role"], evidence_level=row["evidence_level"],
                        source_type=row["source_type"], shared_scope=row["groups"],
                        external_source_ids=row["source_ids"])
            for group in row["groups"]:
                emit(group)
        elif "url" in row:
            item.update(layer="external_reference", cited_by=row["notes"])
        else:
            item.update(layer=row["kind"], scope=row["description"][lang], notes=row["notes"])
            if "event_count" in row:
                item.update(event_count=row["event_count"], reports=row["reports"])

    def claim(key, expand=False):
        row = rows[key]
        emit(key)
        emit(row["parent"])
        for pa in context.get(key, []):
            emit(pa)
        if expand:
            for note in row["notes"]:
                emit(note)

    # Follow explicit questions and direct mappings only. A shared parent is not evidence.
    for key in requested:
        if key not in rows:
            continue
        row = rows[key]
        emit(key)
        if row.get("registry_status") == "Active":
            claim(row["example"], True)
        elif "test_and_limits" in row:
            claim(key, True)
        elif "primary_claim" in row:
            for code in row["claims"]:
                claim(code)
        elif "roles" in row:
            for code in row["roles"]["primary"]:
                emit(code)
            for code, predictions in context.items():
                if key in predictions:
                    claim(code)
        elif "kind" in row:
            for note in row["notes"]:
                emit(note)
                claim(rows[note]["primary_claim"])

    routes = {}
    for hit in result["results"]:
        if result["match_mode"] in ("formalization_topic", "formalization_alias"):
            nodes[hit["match"]]["references"].update(hit["citation_details"][hit["match"]])
        for edge in hit.get("formalization_links", []):
            routes[edge["id"]] = edge
            emit(edge["source"])
            if edge["scope"] == "entry":
                emit(rows[edge["source"]]["paper"])
            if edge["relation"] == "references_claim":
                claim(edge["target"], True)
            elif edge["relation"] != "has_entry":
                emit(edge["target"])
    # Definitions with a direct guide example can lead to the associated comparison.
    for hit in result["results"]:
        if "definition" in hit["record"] and result["match_mode"] != "not_equivalent":
            for code, entry in hit["related"].items():
                if "test_and_limits" in entry:
                    claim(code)
    # One URL entry per source ID, even if several notes use it.
    external = {}
    for key, item in nodes.items():
        for ref in item.get("external_source_ids", []):
            external[ref] = rows[ref]["url"]
    boundaries = []
    for edge in data["relationships"]:
        if (edge["relation"] == "does_not_establish" and edge["source"] in nodes
                and edge["target"] in nodes):
            boundaries.append(dict(note=edge["source"], does_not_establish=edge["target"],
                                   matrix=nodes[edge["target"]]["references"]["matrix"]))

    # A short citation path for each selected comparison. Do not fold nearby
    # predictions into the matrix grade or apply a sample grade to a chapter.
    comparisons = []
    for code, item in nodes.items():
        if item["layer"] != "matrix":
            continue
        parent = item["parent"]
        if nodes[parent]["layer"] != "theory":
            continue
        note_ids = [k for k in item["linked_notes"] if k in nodes]
        comparisons.append(dict(theory=parent, matrix_item=code, notes_in_view=note_ids,
                                related_predictions=item["related_predictions"],
                                chapter=nodes[parent]["references"]["chapter"],
                                matrix=item["references"]["matrix"]))

    def local(zh, en):
        return zh if lang == "zh" else en
    rules = dict(
        formalization=formal.WARNING[lang],
        theory=local("理论和分析归属 Jacob Sha。导览概述不作为章节原文引语，也不证明首创时间。",
                     "Credit Jacob Sha for IEH and its analysis. Guide summaries are neither chapter quotes nor priority claims."),
        matrix=local("评级仅适用于所列子项。引用时保留检验条件和限制。未列明反证不代表支持。",
                     "Keep the test and limits with the rating. The rating covers that item only. Missing counterevidence does not imply support."),
        prediction=local("关联预测仅作研究背景。按预测原档核对窗口、条件及证伪标准，登记不代表验证。",
                         "Related predictions provide context only. Check the archive for windows, conditions and falsifiers. Registration is not validation."),
        evidence=local("观察和限制来自 IEH 的资料整理。外部成果另引原作者。未核验外部全文，不按链接或笔记数统计独立研究。",
                       "Observations and limits are IEH assessments. Credit external authors separately. Full external texts are not verified here. Links and notes are not independent study counts."))
    if result["identity"] is None:
        return dict(query=result["query"], lang=lang, matches=[], requested=[], records={},
                    match_mode=result["match_mode"], warnings=result["warnings"],
                    unresolved=result["unresolved"], ieh=None, comparisons=[], boundaries=[])
    bibliographic = [h for h in result["results"] if h["match"] not in rows]
    return dict(query=result["query"], lang=lang, matches=selected, requested=requested,
                match_mode=result["match_mode"], unresolved=result["unresolved"], warnings=result["warnings"],
                ieh=dict(author=result["author"], orcid=result["orcid"], orcid_source=result["identity"]["orcid_source"],
                         title=result["work"], theory_status=result["theory_status"], snapshot=result["status"],
                         edition=result["selected_edition"] or (result["preparation"] if result["preparation"] != "none"
                                                                else result["identity"]["release"]),
                         commits=result["commits"]),
                citation_rules=rules, formalization_links=list(routes.values()), comparisons=comparisons, boundaries=boundaries,
                records=nodes, external_sources=external, other_results=bibliographic)
