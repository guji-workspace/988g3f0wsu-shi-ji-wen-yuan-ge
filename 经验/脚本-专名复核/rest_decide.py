import sys,re,pickle,collections;sys.path.insert(0,'.')
from res_common import *
idx=collections.defaultdict(list)
for r in R:
    if r['sub'] in('place','office','reign'):
        idx[(r['sub'],K(r['pn']))].append(r)
        for a,t in r['alts']: idx[(r['sub'],K(a))].append(r)
X2={'呉':'吳','鴈':'雁','闗':'關','𢎞':'弘','邱':'丘'}
def hanera(r):
    d=r['dates'] or {}
    s=d.get('start')
    return s is not None and -800<=s<=230
def reign_stem(t):
    m=re.match(r'^(.+?)(?:元|[一二三四五六七八九十]+)年$',t)
    return m.group(1) if m else None
DYN={'漢':('hixi1ubkeeiw','西漢'),'周':('hixibw36ohs0','周'),'夏':('hixi1ubk35zx','夏')}
def decide(v,t,prev):
    ty=t['type'];s=t['target']['status'];x=t['text']
    if ty=='place' and x in DYN and s!='matched':
        if x=='漢' and prev in '江河沔淮': return None
        if x=='夏' and prev in '華諸大西東南北': return None
        i,c=DYN[x]; return ('retype','dynasty',i,c,'dyn')
    if ty=='reign' and s=='new_candidate':
        st=reign_stem(x)
        if st:
            cs=[r for r in idx.get(('reign',K(st)),[]) if hanera(r)]
            ids={r['id'] for r in cs}
            if len(ids)==1: r=cs[0]; return ('match','reign',r['id'],r['pn'],'reign')
        return None
    if ty in('place','office') and s=='new_candidate':
        cs={r['id']:r for r in idx.get((ty,K(x)),[])}
        if len(cs)==1:
            r=list(cs.values())[0]; return ('match',ty,r['id'],r['pn'],'variant')
    return None
if __name__=='__main__':
    out=[];c=collections.Counter();ex=collections.defaultdict(collections.Counter)
    for v in vols():
        txt,up,cells=stream(v)
        pos={u:i for i,u in enumerate(u for u in up)}
        for t in load_ent(v)['entities']:
            i=pos.get(t['u_start'],0); prev=txt[i-1] if i>0 else ''
            d=decide(v,t,prev)
            if d: out.append((v,t['id'],t['text'],t['type'],t['target']['status'])+d); c[d[0],d[4]]+=1; ex[d[4]][(t['text'],d[3])]+=1
    pickle.dump(out,open('dec_rest.pkl','wb'))
    print(c)
    for k,cc in ex.items(): print(k,cc.most_common(25))
