import os,json,pickle,re,sys
from multiprocessing import Pool
R='/home/user/open-guji/book-index/Entity'
def proc(d):
    out=[]
    for root,_,fs in os.walk(d):
        for f in fs:
            if not f.endswith('.json'): continue
            try: j=json.load(open(os.path.join(root,f),encoding='utf8'))
            except Exception: continue
            if j.get('subtype')!='place': continue
            out.append(dict(id=j['id'],pn=j.get('primary_name'),lvl=j.get('place_level'),alts=[(a.get('name'),a.get('type'),a.get('ambiguous')) for a in j.get('alt_names',[])],hist=[(h.get('start'),h.get('end'),h.get('name'),h.get('level'),h.get('parent_id'),h.get('dynasty_ids')) for h in j.get('history',[])]))
    return out
if __name__=='__main__':
    tops=[os.path.join(R,a,b) for a in os.listdir(R) for b in os.listdir(os.path.join(R,a)) if os.path.isdir(os.path.join(R,a,b))]
    with Pool(8) as p: res=p.map(proc,tops)
    allp=[x for r in res for x in r]
    pickle.dump(allp,open('place_idx.pkl','wb')); print(len(allp))
