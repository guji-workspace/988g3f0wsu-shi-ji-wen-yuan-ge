import pickle,re,collections,bisect,json,sys
A=pickle.load(open('gen_all.pkl','rb'))
STATES={'趙':'趙','楚':'楚','齊':'齊','吳':'吳','呉':'吳','魏':'魏','燕':'燕','韓':'韓','越':'越','秦':'秦','宋':'宋','魯':'魯','衛':'衛','衞':'衛','鄭':'鄭','晉':'晉','晋':'晉','中山':'中山','代':'代','梁':'梁','淮南':'淮南','江都':'江都','菑川':'菑川','臨江':'臨江','魯':'魯','膠東':'膠東','濟北':'濟北'}
def state_of(t):
    for k in sorted(STATES,key=len,reverse=True):
        if t.startswith(k): return STATES[k]
# ruler table: eid -> (state, canonical, texts)
R=collections.defaultdict(lambda: collections.defaultdict(set))
for v,a in A.items():
    for e in a['ents']:
        if e['type']!='people' or e['target']['status']!='matched': continue
        t=e['text']; c=e['target'].get('canonical_name','')
        if re.fullmatch(r'.{1,2}王.{1,3}',t) or re.fullmatch(r'.{1,3}王',t) and len(t)>=3:
            st=state_of(t) or state_of(c)
            if st and t.endswith('王') or st and re.fullmatch(r'.{1,2}王.{1,3}',t):
                R[st][e['target']['entity_id']].add(t)
for st in ('趙','楚','齊','吳','魏','燕','韓','越'):
    print(st,len(R[st]),[ (list(x)[0]) for x in list(R[st].values())[:14]])

TXT={'趙王':'趙','楚王':'楚','齊王':'齊','吳王':'吳','呉王':'吳','魏王':'魏','燕王':'燕','韓王':'韓','越王':'越'}
def resolve(W=200,show=0):
    out=[]  # (v, eid_of_entity, st, kingid, dist)
    stats=collections.Counter(); samples=[]
    for v,a in A.items():
        ents=a['ents']; s=a['s']
        pos=[(e['a'],e['target']['entity_id']) for e in ents if e['type']=='people' and e['target']['status']=='matched']
        for e in ents:
            t=e['text']
            if e['type']!='people' or e['target']['status']!='new_candidate' or t not in TXT: continue
            st=TXT[t]; ids=R[st]
            cands=[(p,i) for p,i in pos if i in ids and abs(p-e['a'])<=W]
            stats[t,'tot']+=1
            if not cands: stats[t,'none']+=1; continue
            near=sorted(cands,key=lambda x:abs(x[0]-e['a']))
            best=near[0][1]
            ds={i:min(abs(p-e['a']) for p,j in cands if j==i) for i in {c[1] for c in cands}}
            if len(ds)>1:
                ordered=sorted(ds.items(),key=lambda x:x[1])
                if ordered[1][1]<ordered[0][1]*2+30: stats[t,'amb']+=1; continue
            stats[t,'ok']+=1; out.append((v,e['id'],st,best,ds[best],e['a'])); 
    return out,stats
if __name__=='__main__':
    for W in (120,250):
        out,stats=resolve(W)
        print(W,len(out),{k:v for k,v in stats.items() if k[1]=='ok'})
