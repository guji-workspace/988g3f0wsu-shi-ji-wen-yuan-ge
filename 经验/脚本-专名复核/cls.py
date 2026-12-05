import sys,re,collections,pickle;sys.path.insert(0,'.')
from lib import *
from place_res import K,_V,PID,nm
nc=collections.Counter(); where=collections.defaultdict(list)
for v in vols():
    for e in load_ent(v)['entities']:
        if e['type']=='place' and e['target']['status']=='new_candidate':
            nc[e['text']]+=1; where[e['text']].append((v,e['id']))
def canon(t): return ''.join(_V.get(c,c) for c in t)
grp=collections.defaultdict(collections.Counter)
for t,n in nc.items(): grp[canon(t)][t]+=n
COMP=re.compile(r'^.{1,3}州.{1,4}(縣|郡)$')
SKIP1=set('山觀塞屯斜徴補蔽種戈')
rows=[]
for c,cnt in grp.items():
    n=sum(cnt.values())
    if COMP.match(c): kind='skip-comp'
    elif len(c)==1 and (n<3 or c in SKIP1): kind='skip-short'
    elif n<2: kind='skip-rare'
    else: kind=None
    rows.append((c,n,cnt,kind))
pickle.dump((rows,dict(where)),open('cls0.pkl','wb'))
print(len(rows),collections.Counter(r[3] for r in rows))
