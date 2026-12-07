import sys,json,glob,os,collections
DRY='--write' not in sys.argv
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
ents=[]
for l in open('/tmp/pr3407.txt'):
    l=l.strip()
    if l.startswith('Entity/'):
        try: ents.append(json.load(open('/home/user/open-guji/book-index/'+l)))
        except: pass
tomb={}
off=collections.defaultdict(lambda:{'concept':None,'concrete':[]});place={}
for d in ents:
    n=d['primary_name']
    if d['subtype']=='office':
        if d['office_level']=='concept': off[n]['concept']=d['id']
        else: off[n]['concrete'].append(d)
    else: place[n]=d['id']
# alias map (非单字)
amap={}
def add(t,n,kind):
    if len(t)<2: return
    amap.setdefault((kind,t),set()).add(n)
for n,v in off.items():
    add(n,n,'office')
    for c in v['concrete']:
        for a in c.get('alt_names',[]) or []:
            if a.get('type') in('異寫','簡稱') and a['name'] not in('長史','將作'): add(a['name'],n,'office')
for d in ents:
    if d['subtype']=='place':
        add(d['primary_name'],d['primary_name'],'place')
        for a in d.get('alt_names',[]) or []: add(a['name'] if isinstance(a,dict) else a,d['primary_name'],'place')
print('offices',len(off),'places',len(place),'alias keys',len(amap))
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
ST=collections.Counter();byname=collections.Counter()
for f in sorted(glob.glob(D+'/*.entity.json')):
    raw=open(f,encoding='utf8').read();d=json.loads(raw);ch=0
    for e in d['entities']:
        if e['target']['status'] not in('new_candidate',): continue
        k=(e['type'],e['text']); 
        if k not in amap: continue
        ns=amap[k]
        if len(ns)!=1: ST['multi']+=1;continue
        n=next(iter(ns))
        if e['type']=='office':
            v=off[n]; 
            tid=v['concept'] or (v['concrete'][0]['id'] if len(v['concrete'])==1 else None)
            if not tid: ST['noconcept']+=1;continue
        else: tid=place[n]
        e['target']={'status':'matched','entity_id':tid,'canonical_name':n,'note':'A12 史記补建条回挂 2026-12（#3407）'+('，概念条' if e['type']=='office' else '')}
        ST[e['type']]+=1;byname[(e['type'],n)]+=1;ch+=1
    if ch and not DRY: open(f,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(ST))
import pickle;print([ (k,c) for k,c in byname.items() if k[1] and k[0]=='place'][:70])
al=collections.Counter()
print('alias-matched texts printed separately')
