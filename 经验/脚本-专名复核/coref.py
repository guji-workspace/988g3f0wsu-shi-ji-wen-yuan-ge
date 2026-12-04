from res_common import *
dec=pickle.load(open('dec_people2.pkl','rb'))
allv=pickle.load(open('allv.pkl','rb'))
byv=collections.defaultdict(list)
for d in dec: byv[d[0]].append(d)
final=[];st=collections.Counter()
for v,(s,up,cov,ents,u2i) in allv.items():
    pos={e['id']:u2i[e['u_start']] for e in ents}
    ds=sorted(byv[v],key=lambda d:pos[d[1]])
    hist=[]  # (pos, text, id)
    for d in ds:
        v_,eid,t,ost,oid,nst,nid,ncn,why,ctx=d
        a=pos[eid]
        if nst=='coref?' or (nst in('new_candidate','ambiguous') and 1<len(t)<=3 and why in('nolib','period_reject','poolN','softalias')):
            best=None
            for p,tt,ii in reversed(hist):
                if a-p>500: break
                r=byid[ii]
                if len(r['pn'])>=2 and tt!=t and (r['pn'].endswith(t) or K(r['pn']).endswith(K(t))) and len(r['pn'])>len(t):
                    best=(ii,r['pn'],tt); break
            if best and len(t)==1 or (best and len(t)==2):
                final.append((v,eid,t,ost,oid,'matched',best[0],best[1],'coref:'+best[2],ctx)); st[(ost,'coref')]+=1
                hist.append((a,t,best[0])); continue
            if nst=='coref?':
                nst='new_candidate'; why='single_unresolved'
        final.append((v,eid,t,ost,oid,nst,nid,ncn,why,ctx))
        if nst=='matched' or (nst=='keep'):
            ii=nid
            if ii and ii in byid: hist.append((a,t,ii))
        elif nst=='keep': pass
        st[(ost,nst,why.split(':')[0])]+=1
pickle.dump(final,open('dec_people3.pkl','wb'))
for k,n in sorted(st.items(),key=lambda x:-x[1])[:40]: print(k,n)
