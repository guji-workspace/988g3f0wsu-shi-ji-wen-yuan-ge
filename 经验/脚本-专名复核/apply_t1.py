import sys,json,csv,glob,os,collections,pickle
sys.path.insert(0,'.')
DRY='--write' not in sys.argv
TSV=sys.argv[1]
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
csv.field_size_limit(10**8)
rows=list(csv.DictReader(open(TSV,encoding='utf8'),delimiter='\t'))
print('rows',len(rows),collections.Counter(r['rule'] for r in rows).most_common(8))
# tombstones + names
tomb={};name={};per={}
for base in ('Entity',):
    for root,ds,fs in os.walk('/home/user/open-guji/book-index/'+base):
        for f in fs:
            if not f.endswith('.json'): continue
            i=f.split('-')[0]
            try:d=json.load(open(os.path.join(root,f)))
            except: continue
            if d.get('merged_into'): tomb[i]=d['merged_into']
            name[i]=d.get('primary_name')
def res(i):
    n=0
    while i in tomb and n<10:i=tomb[i];n+=1
    return i
from res_common import rank,lim,byid
LAYK={'正文':'main','集解':'集解','索隱':'索隱','正義':'正義'}
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
byv=collections.defaultdict(list)
for r in rows: byv[r['vol']].append(r)
ST=collections.Counter();skipped=[]
for v,L in sorted(byv.items()):
    p=f'{D}/{v}.entity.json';raw=open(p,encoding='utf8').read();d=json.loads(raw);ents={e['id']:e for e in d['entities']};ch=0
    for r in L:
        e=ents.get(r['span_id']);i=res(r['entity_id'])
        why=None
        if e is None: why='no_span'
        elif e['text']!=r['text']: why='text_changed'
        elif e['target']['status']!=r['status_now']: why='status_changed:'+e['target']['status']
        elif i not in name: why='id_missing'
        elif e['type']!='people': why='type:'+e['type']
        else:
            rr=byid.get(i)
            if rr:
                rk=rank(rr);lm=lim(LAYK.get(r['layer'],'main'),v)
                if rk is not None and rk>lm: why='era'
        if why: ST[why.split(':')[0]]+=1;skipped.append((v,r['span_id'],r['text'],r['canonical'],r['dynasty'],r['layer'],why));continue
        e['target']={'status':'matched','entity_id':i,'canonical_name':name[i],'note':'A12 人物回挂 '+r['rule']};ST['ok']+=1;ch+=1
    if ch and not DRY: open(p,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(ST))
pickle.dump(skipped,open('/tmp/t1_skipped.pkl','wb'))
for s in skipped[:12]:print(s)
