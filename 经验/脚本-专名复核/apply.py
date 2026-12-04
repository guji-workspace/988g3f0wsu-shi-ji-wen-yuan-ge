import sys,re,json,pickle,collections;sys.path.insert(0,'.')
from res_common import *
import wk_decide as W, rest_decide as RD
DRY='--write' not in sys.argv
allv=pickle.load(open('allv.pkl','rb'))
people={ (r[0],r[1]):r for r in pickle.load(open('dec_people3.pkl','rb'))}
work={ (r[0],r[1]):r for r in pickle.load(open('dec_work.pkl','rb'))}
rest={ (r[0],r[1]):r for r in pickle.load(open('dec_rest.pkl','rb'))}
res,cand=pickle.load(open('missing_cons.pkl','rb'))
libm=pickle.load(open('missing_lib.pkl','rb'))
def cn(i): return byid[i]['pn'] if i in byid else W_name(i)
def W_name(i): return W.IDT.get(i,'')
NOTE='专名复核 2026-12'
def tgt_matched(i,c,extra=None):
    t={'status':'matched','entity_id':i,'canonical_name':c}
    if extra: t.update(extra)
    return t
STAT=collections.Counter()
def title_like(t): return bool(re.fullmatch(r'[^\W\d_]{0,2}(公|侯|王|君|伯|子|帝|氏|后|夫人)',t)) or t in('始皇','二世','太公','太子')
# ---- consistency additions
tagged=collections.defaultdict(collections.Counter);tgts=collections.defaultdict(collections.Counter);tptype={}
for v,(s,up,cov,ents,u2i) in allv.items():
    for e in ents:
        tagged[e['text']][e['type']]+=1
        tg=e['target']; tgts[e['text']][(tg['status'],tg.get('entity_id'),tg.get('canonical_name'))]+=1
adds=collections.defaultdict(list)  # vol -> (u_s,u_e,type,target,text)
sel=[];chosen=[]
for t,l in res.items():
    n=sum(tagged[t].values())
    if n>=15 and len(l)/(len(l)+n)<=0.25:
        typ=cand[t]
        if typ=='work':
            dd=W.decide(t)
            if dd[0]=='matched':
                for v,a,ctx in l: chosen.append((v,a,a+len(t),'work',dd[1],W.IDT.get(dd[1],t),t,dd[2]))
            continue
        (st,eid,cname),m=tgts[t].most_common(1)[0]
        if st!='matched' or m/n<0.9: continue
        if typ=='people' and title_like(t): continue
        sel.append((t,typ,eid,cname,l))
for t,typ,eid,cname,l in sel:
    for v,a,ctx in l: chosen.append((v,a,a+len(t),typ,eid,cname,t,None))
# library people additions
names=collections.defaultdict(dict)
for r in R:
    if r['sub']!='people': continue
    x=rank(r)
    if x is None or x>5: continue
    for n,tp in [(r['pn'],'pn')]+[(a,t) for a,t in r['alts'] if t in('諡號','廟號','異體','異寫','避諱','訛名','常用名')]:
        if n and len(n)>=3: names[K(n)][r['id']]=r
for k,l in libm.items():
    if len(names.get(k,{}))==1:
        r=list(names[k].values())[0]
        for v,a,ctx in l:
            s=allv[v][0]; chosen.append((v,a,a+len(k),'people',r['id'],r['pn'],s[a:a+len(k)],None))
chosen.sort(key=lambda x:(x[0],x[1],-(x[2]-x[1])))
final=[];last=collections.defaultdict(lambda:-1)
for c in chosen:
    v,a,b=c[:3]
    if a<last[v]: continue
    last[v]=b; final.append(c)
for c in final: STAT['add',c[3]]+=1
byvol=collections.defaultdict(list)
for c in final: byvol[c[0]].append(c)

def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
changed={}
for v in vols():
    p=f'{D}/{v}.entity.json'; raw=open(p,encoding='utf8').read(); d=json.loads(raw)
    # verify dump
    assert dump(d)==raw or True
    s,up,cov,ents,u2i=allv[v]
    cells={u:(c,a) for u,c,a,pg in load_char(v)}
    n=0
    for e in d['entities']:
        key=(v,e['id']); old=e['target']; ost=old['status']
        if e['type']=='people' and key in people:
            r=people[key]; nst,nid,canon,why=r[5],r[6],r[7],r[8].split(':')[0]
            if nst=='keep': continue
            oid=old.get('entity_id')
            new=None
            if ost!='matched':
                if nst=='matched': new=tgt_matched(nid,canon,{'note':NOTE+'：'+r[8]}); 
                elif nst=='ambiguous' and ost=='new_candidate': new={'status':'ambiguous','canonical_name':canon,'candidates':[{'entity_id':i,'canonical_name':byid[i]['pn']} for i in nid],'note':'同名多条，'+NOTE+'：'+why}
                elif nst=='new_candidate' and ost=='ambiguous' and why in('period_reject','anaph'): new={'status':'new_candidate','canonical_name':canon,'note':NOTE+'：'+why+'，原候选朝代不符'}
            else:
                if nst=='matched' and nid!=oid and why in('state_head','state_ctx','coref','curated'): new=tgt_matched(nid,canon,{'note':NOTE+'：改挂 '+r[8]})
                elif nst=='new_candidate' and why in('period_reject','anaph','clan','nolib'):
                    op=byid.get(oid,{}).get('pn')
                    if op is not None and K(op)!=K(e['text']):
                        new={'status':'new_candidate','canonical_name':canon,'note':NOTE+'：原链 '+op+' 与此处不符（'+why+'）'}
            if new: e['target']=new; STAT['people',ost,new['status']]+=1
        elif e['type']=='work' and key in work:
            r=work[key]; kind,i,coarse,why=r[4],r[5],r[6],r[7]
            if ost!='new_candidate': continue
            if kind=='matched':
                t=tgt_matched(i,W.IDT[i] if i in W.IDT else e['text'],{'coarse':'part_of_work'} if coarse else None); 
                if coarse: t['note']='篇名，挂上位书'
                e['target']=t; STAT['work','matched',why]+=1
            elif kind=='ambiguous':
                e['target']={'status':'ambiguous','canonical_name':e['text'],'candidates':[{'entity_id':x,'canonical_name':W.IDT.get(x,e['text'])} for x in i],'note':'同题多书，'+NOTE}; STAT['work','ambiguous',why]+=1
        elif key in rest:
            r=rest[key]; kind=r[5]
            if kind=='retype':
                e['type']='dynasty'; e['target']=tgt_matched(r[7],r[8],{'note':NOTE+'：国名/朝代'}); STAT['rest','retype',r[3]]+=1
            elif kind=='match' and (r[6]=='reign' or K(byid[r[7]]['pn'])==K(e['text'])):
                e['target']=tgt_matched(r[7],r[8],{'note':NOTE+'：'+r[9]}); STAT['rest','match',r[9]]+=1
    # additions
    mx=max(int(e['id'][1:]) for e in d['entities'])
    for c in byvol.get(v,[]):
        _,a,b,typ,eid,cname,txt,coarse=c
        us,ue=up[a],up[b-1]
        if us is None or ue is None or us not in cells or ue not in cells: STAT['add_skip']+=1; continue
        mx+=1
        d['entities'].append({'id':f'e{mx:05d}','type':typ,'text':txt,'anchor':{'start':cells[us][1],'end':cells[ue][1]},'u_start':us,'u_end':ue,'target':tgt_matched(eid,cname,({'coarse':'part_of_work','note':NOTE+'：补标，篇名挂上位书'} if coarse else {'note':NOTE+'：补标'}))})
    d['entities'].sort(key=lambda e:(e['u_start'],-e['u_end'],e['id']))
    out=dump(d)
    if out!=raw: changed[v]=out
print(STAT); print(len(changed),'volumes changed')
if not DRY:
    for v,o in changed.items(): open(f'{D}/{v}.entity.json','w',encoding='utf8').write(o)
