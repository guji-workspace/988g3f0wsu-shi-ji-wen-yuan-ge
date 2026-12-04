import sys,re,pickle,collections;sys.path.insert(0,'.')
from res_common import K,byid
from ctx import layers
from lib import *
P=pickle.load(open('place_idx.pkl','rb')); PID={p['id']:p for p in P}
SUF='縣郡州國道府'
nm=collections.defaultdict(list)  # key -> [(pid,start,end,level,fullname)]
def add(key,p,h): nm[K(key)].append((p['id'],h[0],h[1],h[3],h[2]))
for p in P:
    for h in p['hist']:
        if h[0] is None or not h[2]: continue
        add(h[2],p,h)
        if len(h[2])>=2 and h[2][-1] in SUF: add(h[2][:-1],p,h)
HAN=(-206,8); PRE=(-800,-207); TANG=(618,907)
WIN={'main':[HAN,PRE],'集解':[HAN,PRE,(9,450)],'索隱':[HAN,PRE,TANG,(9,617)],'正義':[TANG,HAN,PRE],'jz?':[HAN,PRE,TANG]}
def ov(s,e,w):
    e=e if e is not None else 99999
    return s<=w[1] and e>=w[0]
NOH=collections.defaultdict(list)
for p in P:
    if not any(h[0] is not None for h in p['hist']):
        for n in [p['pn']]+[a for a,t,x in p['alts']]:
            if n: NOH[K(n)].append(p['id'])
BL=set('代州商京成向相索苦湖共華呂許舒闗關秦楚齊燕趙魏韓宋衛衞魯鄭陳蔡曹吳吴晉越巴蜀滇邛筰夏殷周漢鄣邢薛杞莒郕滕')|{'大夏','朝鮮','夜郎','南越','東越','閩越','中山','三晉','山東','山西','河外','河西','關中','闗中','關東','闗東','長城'}
def cands(text,layer):
    if text in BL: return None,{}
    ws=WIN.get(layer,[HAN])
    k=K(text); out=[]
    for wi,w in enumerate(ws):
        got={}
        for pid,s,e,lv,full in nm.get(k,[]):
            if ov(s,e,w): got.setdefault(pid,(lv,full,PID[pid]['lvl']))
        if got: return wi,got
    return None,{}
def pick(text,layer,nxt,got):
    """got: pid->(level,full,placelvl). returns list of pids best"""
    if len(text)==1: got={i:g for i,g in got.items() if g[0]=='縣'}
    ids=list(got)
    extra=[i for i in NOH.get(K(text),[]) if i not in got]
    if len(ids)>1:
        con=[i for i in ids if got[i][2]=='concrete']
        if con: ids=con
    if len(ids)>1:
        # level hint from following chars
        hint=None
        if re.match(r'(太守|守|尹|都尉|郡)',nxt): hint='郡'
        elif re.match(r'(令|長|縣)',nxt): hint='縣'
        if hint:
            f=[i for i in ids if got[i][0]==hint or got[i][0]=='國' and hint=='郡']
            if f: ids=f
    return ids+extra
if __name__=='__main__':
    st=collections.Counter(); samples=collections.defaultdict(list); out=[]
    for v in vols():
        if v=='01': continue
        s,up,cells=stream(v); lay,jz=layers(s,up,cells)
        pos={u:i for i,u in enumerate(up) if u is not None}
        for e in load_ent(v)['entities']:
            if e['type']!='place': continue
            old=e['target']['status']
            if old=='matched':
                p=PID.get(e['target'].get('entity_id'))
                if p is None: continue
                hs=[h for h in p['hist'] if h[0] is not None]
                if not hs: continue
                ii=pos.get(e['u_start'])
                if ii is None: continue
                if any(ov(h[0],h[1],w) for h in hs for w in WIN.get(lay[ii],[HAN])): continue
                old='matched_bad'
            i=pos.get(e['u_start']);j=pos.get(e['u_end'])
            if i is None: continue
            layer=lay[i]; nxt=s[j+1:j+4]
            wi,got=cands(e['text'],layer)
            ids=pick(e['text'],layer,nxt,got) if got else []
            res='none' if not ids else ('one' if len(ids)==1 else 'multi')
            st[(old,res)]+=1
            out.append((v,e['id'],e['text'],old,res,ids,layer,s[max(0,i-12):i]+'【'+e['text']+'】'+s[j+1:j+10]))
            samples[(old,res)].append(out[-1])
    print(st)
    pickle.dump(out,open('dec_place.pkl','wb'))
    import random; random.seed(3)
    for k in [('matched_bad','one'),('matched_bad','multi'),('matched_bad','none'),('ambiguous','one'),('new_candidate','one'),('ambiguous','multi')]:
        print('==',k)
        for r in random.sample(samples[k],12): print(r[0],r[2],r[6],'|',r[7],'->',[(PID[i]['pn'],PID[i]['hist'][0][0] if PID[i]['hist'] else None) for i in r[5][:3]])
