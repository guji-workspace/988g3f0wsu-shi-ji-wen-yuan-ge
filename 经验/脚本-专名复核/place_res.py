import sys,re,pickle,collections;sys.path.insert(0,'.')
from res_common import K as _K,byid
_V={'菑':'淄','燉':'敦','殽':'崤','匃':'匈','隂':'陰','髙':'高','䰟':'魂','琊':'邪','宫':'宮','舘':'館','𢎞':'弘','呉':'吳','吴':'吳','壄':'野','闗':'關','葘':'淄','栁':'柳','嶲':'巂','厯':'歷','覇':'霸','㑹':'會','邱':'丘','恒':'恆','陜':'陝','宻':'密','寜':'寧','𤓰':'瓜','幷':'并','滎':'榮','㝠':'冥','𨸒':'阿','懐':'懷','徳':'德','鄕':'鄉','蘓':'蘇','羣':'群','栢':'柏','髙':'高','䝉':'蒙','濵':'濱','廐':'廄','㦸':'戟','兾':'冀','沇':'兗','雎':'睢','晋':'晉','湼':'涅'}
def K(t): return _K(''.join(_V.get(c,c) for c in t))
from ctx import layers
from lib import *
P=pickle.load(open('place_idx.pkl','rb')); PID={p['id']:p for p in P}
SUF='縣郡州國道府'
nm=collections.defaultdict(list)  # key -> [(pid,start,end,level,fullname)]
def add(key,p,h): nm[K(key)].append((p['id'],h[0],h[1],h[3],h[2]))
for p in P:
    for h in p['hist']:
        if not h[2]: continue
        add(h[2],p,h)
        if len(h[2])>=2 and h[2][-1] in SUF: add(h[2][:-1],p,h)
HAN=(-206,8); PRE=(-800,-207); TANG=(618,907)
WIN={'main':[HAN,PRE],'集解':[HAN,PRE,(9,450)],'索隱':[HAN,PRE,TANG,(9,617)],'正義':[TANG,HAN,PRE],'jz?':[HAN,PRE,TANG]}
def ov(s,e,w):
    if s is None: return True
    e=e if e is not None else 99999
    return s<=w[1] and e>=w[0]
NOH=collections.defaultdict(list)
for p in P:
    if not any(h[0] is not None for h in p['hist']):
        for n in [p['pn']]+[a for a,t,x in p['alts']]:
            if n: NOH[K(n)].append(p['id'])
BL=set('范代州商京成向相索苦湖共華呂許舒闗關秦楚齊燕趙魏韓宋衛衞魯鄭陳蔡曹吳吴晉越巴蜀滇邛筰夏殷周漢鄣邢薛杞莒郕滕')|{'河北','大夏','朝鮮','夜郎','南越','東越','閩越','中山','三晉','山東','山西','河外','河西','關中','闗中','關東','闗東','長城'}
def cands(text,layer,pre=''):
    if text in BL: return None,{}
    ws=WIN.get(layer,[HAN])
    if layer in('正義','索隱','jz?') and re.search('地理志|地里志|漢志|漢書|郡國志|地道記',pre): ws=[HAN,PRE,TANG]
    k=K(text); out=[]
    for wi,w in enumerate(ws):
        got={}
        for pid,s,e,lv,full in nm.get(k,[]):
            if lv in('山','水') or ov(s,e,w): got.setdefault(pid,(lv,full,PID[pid]['lvl']))
        if got: return wi,got
    return None,{}
COMM=set('河南 河東 河內 太原 上黨 上郡 北地 西河 雲中 定襄 雁門 朔方 五原 酒泉 張掖 武都 隴西 天水 安定 漢中 巴 蜀 廣漢 益州 會稽 九江 廬江 南陽 潁川 汝南 陳留 淮陽 東郡 濟北 濟南 泰山 東海 琅邪 常山 三川 平原 山陽 弘農 馮翊 扶風 京兆 長沙 漁陽 右北平 遼西 遼東 上谷 代 涿 清河 河間 魏 趙 東萊 膠東 菑川 城陽 北海 千乘 渤海 勃海 鉅鹿 廣平 真定 中山 信都 九原 敦煌 金城 武威 天水 牂牁 越巂 犍為 零陵 桂陽 武陵 江夏 南郡 豫章 丹陽 吳 沛 梁 楚 淮南 衡山 臨淮 泗水 東平 濟陰 陳 潁陰'.split())
GEO=set('泰山 太山 衡山 岐山 華山 恆山 恒山 太湖 泗水 丹水 清河 東海 甘泉'.split())
def refine(ids,got,text,nxt,prev,layer):
    def lv(i): return got[i][0] if i in got else None
    # same-name time duplicates: keep one per (pn,level) covering target year
    if len(ids)>1:
        yr=640 if layer=='正義' else -104
        cov=[]
        for i in ids:
            p=PID[i]
            for h in p['hist']:
                if h[0] is not None and h[0]<=yr and (h[1] is None or h[1]>=yr): cov.append(i);break
        if cov and len(cov)<len(ids): ids=cov
    if len(ids)>1:
        adm=re.match(r'(守|太守|尹|都尉|郡|王|相|令|長|丞|國|縣)',nxt)
        key=K(text)
        kinds={lv(i) for i in ids if lv(i)}
        geo=[i for i in ids if lv(i) in('山','水')]
        jun=[i for i in ids if lv(i) in('郡','國')]
        xian=[i for i in ids if lv(i)=='縣']
        if geo and (jun or xian):
            if key in {K(x) for x in GEO} and not adm: return geo
            if adm: return jun or xian
        rest=[i for i in ids if lv(i) not in('山','水')] or ids
        jun=[i for i in rest if lv(i) in('郡','國')]; xian=[i for i in rest if lv(i)=='縣']
        if jun and xian:
            if re.match(r'(守|太守|尹|都尉|郡)',nxt) : return jun
            if re.match(r'(令|長)',nxt): return xian
            if key in {K(x) for x in COMM}: return jun
            return xian
        ids=rest
        # prune to distinct pn+level if all are duplicates of one place (cannot tell) -> keep
    return ids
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
    ids=refine(ids,got,text,nxt,'',layer)
    if len(ids)==1 and extra and False: pass
    return ids+extra if len(ids)!=1 else ids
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
            wi,got=cands(e['text'],layer,s[max(0,i-14):i])
            ids=pick(e['text'],layer if not re.search('地理志|地里志|漢志|漢書|郡國志|地道記',s[max(0,i-14):i]) else 'main',nxt,got) if got else []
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
