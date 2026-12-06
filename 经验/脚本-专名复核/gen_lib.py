import sys,json,re,collections,glob,os,pickle,bisect
sys.path.insert(0,'.')
from lib import *; from ctx import *
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
def build(v):
    s,up,cells=stream(v)
    idx={}
    for i,u in enumerate(up):
        if u is not None: idx[u]=i
    d=json.load(open(f'{D}/{v}.entity.json'))
    ents=[]
    for e in d['entities']:
        a=idx.get(e['u_start']); b=idx.get(e['u_end'])
        if a is None or b is None: continue
        ents.append(dict(e,a=a,b=b+1))
    ents.sort(key=lambda e:e['a'])
    lay,jz=layers(s,up,cells)
    H=headings(s); hp=[h[0] for h in H]
    def sec(i):
        k=bisect.bisect_right(hp,i)-1
        return H[k][1] if k>=0 else ''
    return dict(v=v,s=s,up=up,ents=ents,lay=lay,sec=sec,H=H)
def allvols():
    return {v:build(v) for v in vols()}
