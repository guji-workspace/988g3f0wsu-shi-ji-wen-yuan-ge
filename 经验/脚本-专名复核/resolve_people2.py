from res_common import *
def rk(r):
    x=rank(r); return None if x is None else x
allv=pickle.load(open('allv.pkl','rb')); LAY=pickle.load(open('lay.pkl','rb'))
peo=[r for r in R if r['sub']=='people']
idx=collections.defaultdict(list)
for r in peo:
    seen=set()
    for n,t in [(r['pn'],'pn')]+r['alts']:
        if not n: continue
        k=K(n)
        if (k,r['id']) in seen: continue
        seen.add((k,r['id'])); idx[k].append((r,t))
STATES='周 魯 齊 晉 秦 楚 宋 衛 陳 蔡 曹 鄭 燕 吳 越 趙 魏 韓 杞 滕 薛 邾 莒 許 虢 虞 中山 呂 申 隨 徐 紀 郕'.split()
STATEK={K(s) for s in STATES}
CUR={'駰':'hixhd2h9bkd3','瓚':'hixhd2h9bkre','臣瓚':'hixhd2h9bkre','太史公':'hixhd2h9bhma','遷':'hixhd2h9bhma','馬遷':'hixhd2h9bhma','史遷':'hixhd2h9bhma','司馬遷':'hixhd2h9bhma',
 '裴駰':'hixhd2h9bkd3','司馬貞':'hixhd2h9bpbs','張守節':'hixhd2h9bqcd',
 '髙帝':'hixhd2h9bgap','高帝':'hixhd2h9bgap','髙皇帝':'hixhd2h9bgap','孝文':'hixhd2h9bgat','留侯':'hixi8us1ybix','亞父':'hixiemsc239o','食其':'hixict1lif4v',
 '淮隂侯':'hixhd2h9bgav','淮陰侯':'hixhd2h9bgav','平原君':'hixiclqrdzj2','秦始皇':'hixhd2h9bhln','始皇':'hixhd2h9bhln','秦始皇帝':'hixhd2h9bhln','始皇帝':'hixhd2h9bhln',
 '沛公':'hixhd2h9bgap','項王':'hixio7ephdds','項籍':'hixhd2h9bk6w','項羽':'hixio7ephdds','胡亥':'hixico6dy9ds','二世':'hixico6dy9ds','二世皇帝':'hixico6dy9ds','秦二世':'hixico6dy9ds'}
ANAPH=set('公 君 王 侯 上 子 伯 天子 大王 公子 夫人 帝 太子 君王 皇帝 人主 王子 孤 臣 主 吾君 寡人 先王 先君 先帝 太后 王后 后 父 母 兄 弟 女 子孫'.split())
HARD_ALT={'諡號','廟號','異體','異寫','避諱','訛名','常用名'}
SOFT_ALT={'別名','別稱','字','號','簡稱','舊稱','本名','名'}
SAFE_ALT={'諡號','廟號','異體','異寫','避諱','訛名','常用名','別名','別稱','字','號','簡稱','舊稱','本名','名'}
SINGLE_OK={'舜','堯','契','鯀','羿','象','桀','紂','湯','禹','夔','垂','稷','棄','啓'}
HEADSTATE={'吳':'吳','齊':'齊','魯':'魯','燕':'燕','衞':'衛','衛':'衛','宋':'宋','晉':'晉','楚':'楚','越':'越','鄭':'鄭','趙':'趙','魏':'魏','韓':'韓','田':'齊','秦':'秦','周':'周','陳':'陳'}
def kzone(s,a):
    w=s[max(0,a-150):a]; i=w.rfind('○')
    return i>=0 and not LAB.search(w[i:])
# heading prior positions across volumes
HEAD={}
last=None
for v,(s,up,cov,ents,u2i) in allv.items():
    arr=[]
    for p,h in headings(s):
        h=h.split('義')[-1]
        if h[-2:] in('世家','本紀') or h.endswith('本紀'):
            st=HEADSTATE.get(h[0])
            if v=='01': continue
            arr.append((p,st))
    HEAD[v]=arr
def head_state(v,a,vorder,prev):
    arr=HEAD[v]; cur=prev
    for p,st in arr:
        if p<=a: cur=st
        else: break
    return cur
TITLE=re.compile(r'^[^\W\d_]{1,2}(公|侯|王|君|伯|子)$')
def state_resolve(s,a,t,cands,hstate):
    win=s[max(0,a-260):a]
    INF=9999
    exp={};chr_={}
    for r in cands:
        S=r['pn'][:len(r['pn'])-len(t)]
        d=INF
        for m in re.finditer(re.escape(S)+r'[^，。：、；「」？！『』〔〕]{1,2}(?:公|侯|王|君|伯|子)',win): d=len(win)-m.start()
        exp[r['id']]=(d,S)
    ex_sorted=sorted(exp.items(),key=lambda x:x[1][0])
    bestE=ex_sorted[0]
    hs=[r for r in cands if r['pn'][:len(r['pn'])-len(t)]==hstate]
    if bestE[1][0]<=150:
        # explicit mention wins unless a nearer/equal one for another state
        if len(ex_sorted)>1 and ex_sorted[1][1][0]<=150 and ex_sorted[1][1][0]-bestE[1][0]<25:
            return None,[byid[bestE[0]],byid[ex_sorted[1][0]]],'tie'
        r=byid[bestE[0]]
        if hstate and bestE[1][1]!=hstate and hs and bestE[1][0]>15:
            return None,[r,hs[0]],'conflict'
        return r,[r],'ctx:'+bestE[1][1]
    if hs: return hs[0],[hs[0]],'head:'+hstate
    # nothing explicit and no head: char-level hint only -> ambiguous, ordered by nearest char mention
    sc=[]
    for r in cands:
        S=r['pn'][:len(r['pn'])-len(t)]
        d=INF
        for m in re.finditer(re.escape(S)+r'(?!氏)',win): d=len(win)-m.start()
        sc.append((d,r))
    sc.sort(key=lambda x:x[0])
    return None,[r for d,r in sc],'nostate'
def eligible(t,L,v):
    out=[]
    for r,tp in idx.get(K(t),[]):
        x=rk(r)
        if tp=='pn':
            if x is None or x<=L: out.append((r,tp))
        elif tp in HARD_ALT and x is not None and x<=L: out.append((r,tp))
        elif tp in SOFT_ALT and x is not None and x<=L: out.append((r,tp))
        elif tp=='封爵' and x is not None and x<=L and t[-1] in '侯君王' and len(t)>=2 and not any(K(t).startswith(S) and len(t)==2 for S in STATEK): out.append((r,tp))
    return out
def decide(v,e,s,u2i,lay,hstate):
    t=e['text']; a=u2i[e['u_start']]
    L=11 if v=='01' else 5
    if kzone(s,a): L=10
    old=e['target']; ost=old['status']; oid=old.get('entity_id')
    k=K(t)
    if t in CUR or k in CUR:
        tid=CUR.get(t,CUR.get(k)); r=byid[tid]; return ('matched',tid,r['pn'],'curated')
    if t in ANAPH: return ('new_candidate',None,t,'anaph')
    if TITLE.match(t) and K(t[:1]) not in STATEK and not any(K(t).startswith(x) for x in STATEK):
        cs=[]
        for S in STATES:
            for x,tp in idx.get(K(S+t),[]):
                if tp=='pn' and K(x['pn'])==K(S+t) and rk(x) is not None and rk(x)<=1.5 and x not in cs: cs.append(x)
        if cs:
            r,lst,why=state_resolve(s,a,t,cs,hstate)
            if r: return ('matched',r['id'],r['pn'],'state_'+why)
            return ('ambiguous',[x['id'] for x in lst][:8],t,'state_'+why)
    if len(t)==1:
        if t in SINGLE_OK:
            P=[(r,tp) for r,tp in idx.get(k,[]) if tp=='pn' and rk(r) is not None and rk(r)<=0]
            if len(P)==1: return ('matched',P[0][0]['id'],P[0][0]['pn'],'single_ok')
        return ('coref?',None,t,'single')
    P=eligible(t,L,v)
    ids=[]
    for r,tp in P:
        if r['id'] not in ids: ids.append(r['id'])
    # exact preferred
    exact=[r['id'] for r,tp in P if tp=='pn']
    if exact: ids=list(dict.fromkeys(exact))
    if oid in ids and ost=='matched': return ('keep',oid,byid[oid]['pn'],'keep')
    if ost=='matched' and not ids and oid in byid and byid[oid]['id']==oid and any(tp=='封爵' for rr,tp in idx.get(K(t),[]) if rr['id']==oid) and t[-1] in '侯君王' and rk(byid[oid])<=5: return ('keep',oid,byid[oid]['pn'],'keep_title')
    if t.endswith('氏') and not exact: return ('new_candidate',None,t,'clan')
    if len(ids)==1:
        r=byid[ids[0]]
        if exact or all(tp in HARD_ALT or (tp=='封爵' and t[-1] in '侯君') for rr,tp in P if rr['id']==ids[0]):
            if exact or rk(r)<=1.5: return ('matched',ids[0],r['pn'],'pool1'+('' if K(t)==K(r['pn']) else 'alias'))
        return ('ambiguous',ids[:8],t,'softalias')
    if len(ids)>1:
        return ('ambiguous',ids[:8],t,'poolN')
    return ('new_candidate',None,t,'nolib' if not idx.get(k) else 'period_reject')
if __name__=='__main__':
    out=[];st=collections.Counter();prev=None
    for v,(s,up,cov,ents,u2i) in allv.items():
        lay=LAY[v]
        for e in ents:
            if e['type']!='people': continue
            a=u2i[e['u_start']]
            hs=head_state(v,a,None,prev)
            d=decide(v,e,s,u2i,lay,hs)
            old=e['target']; ost=old['status']; oid=old.get('entity_id'); b=u2i[e['u_end']]
            ctx=s[max(0,a-12):a]+'【'+s[a:b+1]+'】'+s[b+1:b+10]
            out.append((v,e['id'],e['text'],ost,oid,d[0],d[1],d[2],d[3],ctx))
            st[(ost,d[0],d[3].split(':')[0])]+=1
        arr=HEAD[v]
        if arr: prev=arr[-1][1]
    pickle.dump(out,open('dec_people2.pkl','wb'))
    for k,n in sorted(st.items(),key=lambda x:-x[1]): print(k,n)
