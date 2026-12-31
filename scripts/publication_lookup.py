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
        for kind,w in m['works'].items():
            require(w['type']==kind and re.fullmatch(r'10\.5281/zenodo\.\d+',w['doi']) and
                    w.get('record_url')=='https://zenodo.org/records/'+w['doi'].split('.')[-1],
                    'Publication DOI/record mismatch')
            require(w['author']=='Jacob Sha' and w['orcid']=='0009-0002-0142-2048','Publication author mismatch')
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
        return {a:w[a] for a in ['author','orcid','zh','en','type','doi','version','relations','review_urls','publication_date','record_url'] if a in w}
    if t in ('jacob sha','sha, jacob','ieh',obj['theory']['zh'],obj['theory']['en'].lower(),ws['Book']['orcid'],'https://orcid.org/'+ws['Book']['orcid']):
        return {'status':obj['status'],'works':[summary(k) for k in ws]}
    for h in obj['history']:
        if t in (h['repository'].lower()+' '+h['tag'],h['repository'].lower()+' '+h['version']):return {'status':'historical','edition':h}
    for k,w in ws.items():
        if t in [w[x].casefold() for x in ['en','zh']] or t==(w['en']+' / '+w['zh']).casefold():return dict(status=obj['status'],work=summary(k))
    mat=re.fullmatch(r'(?:(?:https?://(?:dx\.)?doi\.org/|doi:\s*)?(10\.5281/zenodo\.\d+)(?:\s+|$))?((?:ieh-)?f\d{2,}|pa-\d{2,})?',t)
    require(mat and any(mat.groups()),'no exact match')
    doi,code=mat.groups()
    k=next((k for k,w in ws.items() if w['doi']==doi),None)
    require(not doi or k,'unknown DOI')
    if code:
        code=code.upper()
        if code.startswith('F'):code='IEH-'+code
        item=obj['components'].get(code)
        require(item is not None,'unknown component')
        require(not doi or item['owner']==k,'wrong collection')
        return dict(status=obj['status'],work=summary(item['owner']),component_id=code,component=item)
    return dict(status=obj['status'],work=summary(k))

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
    result.update(source=m['attribution'][lang],lang=lang)
    return result
def dispatch(root,args):
    import sys
    try:note=lookup_publication(root,args.query,args.lang)
    except ValueError as e:
        print('No match / 无匹配 · '+str(e),file=sys.stderr)
        sys.exit(2)
    if not note:return None
    if 'component' in note and not re.search('10\\.5281/',args.query):
        return note
    if 'works' in note or ('work' in note and note['work']['type']=='Book' and not re.search('10\\.5281/',args.query)):
        return note
    show(note,args)
    sys.exit(0)
def show(note,args):
    if args.format!='text':
        print(json.dumps(note,ensure_ascii=False,indent=2));return
    if 'edition' in note:
        print('Historical / 历史版本',json.dumps(note['edition'],ensure_ascii=False));return
    print(note['source'])
    for w in note.get('works') or [note['work']]:
        print(w['author'],w['orcid'],w[args.lang],'v'+w['version'],w['doi'],note['status'])
        if w.get('record_url'):print(w['publication_date'],w['record_url'])
        print(w['review_urls'][args.lang])
    if 'component' in note:
        x=note['component']
        print(note['component_id'],x['version'],x['title'][args.lang],x['urls'][args.lang])
