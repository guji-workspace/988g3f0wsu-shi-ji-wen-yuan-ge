import sys,random
sys.path.insert(0,'.')
import gen_king as G
from gen_king import A,R,TXT
import collections
def resolve(W=150,X=400,layers=('main',)):
    out=[];stats=collections.Counter()
    for v,a in A.items():
        ents=a['ents'];lay=a['lay']
        pos=[(e['a'],e['target']['entity_id']) for e in ents if e['type']=='people' and e['target']['status']=='matched']
        for e in ents:
            t=e['text']
            if e['type']!='people' or e['target']['status']!='new_candidate' or t not in TXT: continue
            stats[t,'tot']+=1
            if lay[e['a']] not in layers: stats[t,'lay']+=1; continue
            ids=R[TXT[t]]
            near=[(abs(p-e['a']),i) for p,i in pos if i in ids and abs(p-e['a'])<=X]
            if not near: stats[t,'none']+=1; continue
            near.sort(); d0,i0=near[0]
            if d0>W: stats[t,'far']+=1; continue
            if any(i!=i0 for d,i in near): stats[t,'amb']+=1; continue
            out.append((v,e['id'],TXT[t],i0,d0,e['a'])); stats[t,'ok']+=1
    return out,stats
if __name__=='__main__':
    out,st=resolve()
    print(len(out),collections.Counter(k[1] for k in st.elements() if False))
    print({k:v for k,v in st.items() if k[1]!='tot'})
