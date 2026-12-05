import sys,re,json,pickle,collections,os
sys.path.insert(0,'.'); sys.path.insert(0,'/home/user/open-guji/book-index/.claude/qa')
from place_res import _V
recs=pickle.load(open('place_new.pkl','rb'))
rows,where=pickle.load(open('cls0.pkl','rb'))
BI='/home/user/open-guji/book-index'
PRIMARY={'崤':'崤山','三崤山':'崤山','句注':'句注山','勾注山':'句注山','霍泰山':'霍太山','祈連':'祁連山','祁連':'祁連山','祈連山':'祁連山','云云':'云云山','羊腸':'羊腸坂','函谷':'函谷關','函關':'函谷關','未央':'未央宮','阿房':'阿房宮','阿房之宮':'阿房宮','太室':'太室山','桐柏':'桐柏山','崆峒':'崆峒山','空桐山':'崆峒山','彭蠡':'彭蠡湖','雲夢澤':'雲夢澤','蒲津':'蒲津關','武關':'武關','桃林之塞':'桃林塞','岱':'岱山','雷夏':'雷夏澤','有熊':'有熊','白馬之津':'白馬津','滄浪之水':'滄浪水','葱嶺山':'蔥嶺山'}
KINDINFO={
 'R':dict(region=True,desc='《史記》及三家注所見的區域或族群泛稱；範圍與所指因文而異，待考。'),
 'P':dict(level='國',desc='《史記》及三家注所見的古國、氏族之國或政權名；沿革待考。'),
 'C':dict(level='邑',desc='《史記》及三家注所見的古邑、古城或地點；位置與沿革待考。'),
 'G':dict(level='邑',desc='《史記》及三家注所見的關隘、塞口或城門名；位置待考。'),
 'M':dict(level='山',geo='山岳',desc='《史記》及三家注所見山名；位置待考。'),
 'W':dict(level='水',geo='河流',desc='《史記》及三家注所見水名或津渡名；位置待考。'),
 'L':dict(level='水',geo='湖澤',desc='《史記》及三家注所見湖澤、池淵名；位置待考。'),
 'H':dict(level='水',geo='海洋',desc='《史記》及三家注所見海名；範圍待考。'),
 'B':dict(level='建築',site='殿閣',desc='《史記》及三家注所見宮殿、臺觀或闕名；位置待考。'),
 'T':dict(level='建築',site='祠廟',desc='《史記》及三家注所見祠廟名；位置待考。'),
 'Y':dict(level='建築',site='園林',desc='《史記》及三家注所見苑囿名；位置待考。'),
 'O':dict(level='建築',site='陵墓',desc='《史記》及三家注所見陵墓名；位置待考。'),
 'S':dict(level='縣',desc='《史記》三家注所見縣名；所屬朝代與上級待考。'),
 'Z':dict(level='州',desc='《史記》三家注所見州名；所屬朝代與上級待考。'),
 'J':dict(level='郡',desc='《史記》三家注所見郡名；所屬朝代與上級待考。'),
}
NOTE='《史記》（文淵閣四庫全書本）及三家注所見；沿革待考。'
AI='SJ 專名復核（2026-12-04 洛杉磯時間）：據《史記》（文淵閣四庫全書本）地名標注中庫無且出現 ≥2 處者，按名稱形制歸類補建；類別、位置與沿革均機器歸類，待人工審核；描述為自寫概述，不抄 CBDB／CHGIS。'
groups=collections.OrderedDict()
best={}
for c,n,cnt,k in recs:
    p=PRIMARY.get(c,c)
    if p not in best or n>best[p][0]: best[p]=(n,k)
for c,n,cnt,k in recs:
    p=PRIMARY.get(c,c); k=best[p][1]
    g=groups.setdefault((p,k),{'forms':collections.Counter(),'k':k})
    g['forms'].update(cnt)
def build(p,g):
    k=g['k']; inf=KINDINFO[k]
    alts=[]
    for f in g['forms']:
        if f!=p and len(f)>1: alts.append({'name':f,'type':'異寫'})
    r={'schema_version':1,'type':'entity','subtype':'place','primary_name':p}
    if inf.get('region'): r['place_level']='region'
    else: r['place_level']='concept'
    if alts: r['alt_names']=alts
    if not inf.get('region'):
        h={'name':p,'level':inf['level'],'note':NOTE}
        r['history']=[h]
    if inf.get('geo'): r['geo_kind']=inf['geo']
    if inf.get('site'): r['site_kind']=inf['site']
    r['description']={'text':inf['desc'],'sources':[]}
    r['ai_note']=AI
    r['revision']='1.0.0'; r['revised_at']='2026-12-04'
    return r
import place_res as pr
out=[];existing={}
for (p,k),g in groups.items():
    ex=sorted({t[0] for t in pr.nm.get(pr.K(p),[])})
    if ex:
        for f in g['forms']: existing[f]=(ex,p,k)
    else: out.append((p,k,g,build(p,g)))
print(len(out),'new;',len(existing),'forms map to existing')
if '--write' in sys.argv:
    import mintid
    mintid.LANE_MACHINE['sj-place']=1964
    os.chdir(BI)
    ids=mintid.mint('Entity','sj-place',len(out))
    mapping={}
    for (p,k,g,r),i in zip(out,ids):
        r2={'schema_version':1,'id':i,'type':'entity'}; r2.update({kk:v for kk,v in r.items() if kk not in('schema_version','type')})
        path=mintid.path_for(i,p,'Entity')
        os.makedirs(os.path.dirname(path),exist_ok=True)
        json.dump(r2,open(path,'w',encoding='utf8'),ensure_ascii=False,indent=2); open(path,'a').write('\n')
        for f in g['forms']: mapping[f]=(i,p,k)
    for f,(ex,p,k) in existing.items(): mapping[f]=(ex,p,k)
    pickle.dump(mapping,open('/tmp/claude-0/-home-user/64533c24-336c-5414-8edf-d6173e5b67e8/scratchpad/place_map.pkl','wb'))
    print('written',len(ids),ids[0])
