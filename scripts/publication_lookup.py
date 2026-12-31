"""Exact publication and component lookup. Do not override released versions or source-level lookups."""
import re,json,hashlib,unicodedata
from pathlib import Path
def require(ok,msg):
    if not ok:raise ValueError(msg)
def catalog(path):
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==path.with_suffix('.sha256').read_text().strip(),'Publication checksum failed')
    m=json.loads(raw)
    require(m['status'] in ('reserved-unpublished','published') and len(set(x['doi'] for x in m['works'].values()))==3,'Invalid identity')
    if m['status']=='published':
        ids = [w.get(field) for w in m['works'].values() for field in ('doi', 'concept_doi')]
        require(len(set(ids)) == 6 and all(isinstance(i, str) and re.fullmatch(r'10\.5281/zenodo\.\d+', i) for i in ids),
                'Missing, invalid or overlapping publication identifiers')
        for kind,w in m['works'].items():
            require(w['type']==kind and re.fullmatch(r'10\.5281/zenodo\.\d+',w['doi']) and
                    w.get('record_url')=='https://zenodo.org/records/'+w['doi'].split('.')[-1],
                    'Publication DOI/record mismatch')
            require(w['author']=='Jacob Sha' and w['orcid']=='0009-0002-0142-2048','Publication author mismatch')
            if w.get('release_commit') or 'release_tag' in w:
                rows = [h for h in m['history'] if h['repository'] == w['review_urls']['en'].split('/')[4]
                        and h['tag'] == w['release_tag']]
                require(len(rows) == 1 and rows[0]['commit'] == w['release_commit']
                        and rows[0]['published_at'] == w['release_published_at']
                        and rows[0]['version'] == w['version']
                        and w['release_url'] == 'https://github.com/jacob-sha/' + rows[0]['repository']
                        + '/releases/tag/' + w['release_tag'], 'GitHub release metadata mismatch')
        book,data,report=(m['works'][k] for k in ('Book','Dataset','Report'))
        require(book['relations']=={'IsSupplementedBy':[data['doi'],report['doi']]} and
                data['relations']=={'IsSupplementTo':[book['doi']]} and
                report['relations']=={'IsSupplementTo':[book['doi']],'References':[data['doi']]},
                'Publication relationships mismatch')
    return m

def query(obj,text):
    t=unicodedata.normalize('NFKC',text).strip().casefold()
    ws=obj['works']
    def summary(k):
        w=ws[k]
        return {a:w[a] for a in ['author','orcid','zh','en','type','doi','concept_doi','version','relations','review_urls','publication_date','record_url','source_snapshot','release_tag','release_commit','release_published_at','release_url'] if a in w}
    if t in ('jacob sha','sha, jacob','ieh',obj['theory']['zh'],obj['theory']['en'].lower(),ws['Book']['orcid'],'https://orcid.org/'+ws['Book']['orcid']):
        return {'status':obj['status'],'works':[summary(k) for k in ws]}
    for key, work in ws.items():
        names = {work[x].casefold() for x in ('en','zh')}
        if key == 'Book':
            names.update((work['en'].split(':')[0].casefold(), work['zh'].split('——')[0]))
        elif key == 'Report':
            names.update(('ieh mathematical formalization series', '数学形式化研究系列'))
        names.add((work['en']+' / '+work['zh']).casefold())
        if 'release_tag' in work:
            names_with_repo = names | {work['release_url'].split('/')[4].casefold()}
            if key == 'Book':
                names_with_repo.update(('ieh', '信息存在性假说'))
            if any(t == label + ' ' + work['release_tag'] for label in names_with_repo):
                return dict(status=obj['status'], work=summary(key), matched_by='release_tag')
        if t in names:
            return dict(status=obj['status'],work=summary(key))
        labels = names | {'Book': {'ieh','信息存在性假说'}, 'Dataset': {'预测档案','ieh-predictions'}, 'Report': set()}[key]
        if any(t in (label+' v'+work['version'], label+' '+work['version'], label+' 正式版', label+' released version') for label in labels):
            return dict(status=obj['status'],work=summary(key),matched_by='publication_version')
    for h in obj['history']:
        if t in (h['repository'].lower()+' '+h['tag'],h['repository'].lower()+' '+h['version']):return {'status':'historical','edition':h}
    mat=re.fullmatch(r'(?:(?:https?://(?:dx\.)?doi\.org/|doi:\s*)?(10\.5281/zenodo\.\d+)(?:\s+|$))?((?:ieh-)?f\d{2,}|pa-\d{2,})?',t)
    require(mat and any(mat.groups()),'no exact match')
    doi,code=mat.groups()
    k=next((k for k,w in ws.items() if doi and doi in (w['doi'], w.get('concept_doi'))),None)
    require(not doi or k,'unknown DOI')
    match = {} if not doi else {'matched_by': 'version_doi' if doi == ws[k]['doi'] else 'concept_doi', 'queried_doi': doi}
    if code:
        code=code.upper()
        if code.startswith('F'):code='IEH-'+code
        item=obj['components'].get(code)
        require(item is not None,'unknown component')
        require(not doi or item['owner']==k,'wrong collection')
        return dict(status=obj['status'],work=summary(item['owner']),component_id=code,component=item,**match)
    return dict(status=obj['status'],work=summary(k),**match)

def lookup_publication(root,q,lang):
    path=root/'machine-readable/publications.json'
    if not path.exists() and not path.with_suffix(".sha256").exists():
        return None
    m=catalog(path)
    text=unicodedata.normalize('NFKC',q).strip()
    if text.lower().startswith('orcid:'):text=text.split(':',1)[1].strip()
    try: result=query(m,text)
    except ValueError:
        if re.search(r'10\.5281/|doi\.org|^doi\s*:',text,re.I):raise
        return None
    if result.get('edition'):return result
    if result.get('matched_by') == 'concept_doi':
        result['scope'] = 'work_across_versions'
        result['version_source'] = 'local_catalog'
    result.update(source=m['attribution'][lang],lang=lang)
    return result
def dispatch(root,args):
    import sys
    try:note=lookup_publication(root,args.query,args.lang)
    except ValueError as e:
        print('No match / 无匹配 · '+str(e),file=sys.stderr)
        sys.exit(2)
    if not note:return None
    # Keep the ordinary provenance and evidence routes for bare identifiers.
    if not note.get('matched_by') and ('component' in note or 'works' in note or
                                      note.get('work', {}).get('type') == 'Book'):
        return note
    show(note,args)
    sys.exit(0)
def show(note,args):
    if args.format!='text':
        print(json.dumps(note,ensure_ascii=False,indent=2));return
    if 'edition' in note:
        print('Historical / 历史版本',json.dumps(note['edition'],ensure_ascii=False));return
    print(note['source'])
    zh = args.lang == 'zh'
    if note.get('matched_by') == 'concept_doi':
        print('跨版本查询 · 下列版本来自本地目录，未实时检查更新。' if zh else 'Concept DOI query · Edition from the local catalog, no live update check.')
    for w in note.get('works') or [note['work']]:
        print(w['author'],w['orcid'],w[args.lang],'v'+w['version'],note['status'])
        if w.get('concept_doi'):
            print('引用本版' if zh else 'Cite this version', 'https://doi.org/'+w['doi'])
            print('跨版本 DOI' if zh else 'Concept DOI', 'https://doi.org/'+w['concept_doi'])
        else:print(w['doi'])
        if w.get('record_url'):print(w['publication_date'],w['record_url'])
        if w.get('release_url'):
            print('GitHub', w['release_tag'], w['release_published_at'], w['release_url'])
            print('版本提交' if zh else 'Release commit', w['release_commit'])
            print('出版源快照' if zh else 'Publication source', w['source_snapshot'])
        print('审校固定引用' if zh else 'Pinned review reference', w['review_urls'][args.lang])
    if 'component' in note:
        x=note['component']
        print(note['component_id'],x['version'],x['title'][args.lang],x['urls'][args.lang])
