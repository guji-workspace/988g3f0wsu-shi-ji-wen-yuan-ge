import sys,re,pickle,collections;sys.path.insert(0,'.')
from wk_cand import *
import wk_cand
_K0=wk_cand.K
X2={'荘':'莊','覧':'覽','夲':'本','𨼆':'隱','隐':'隱','隠':'隱','賛':'贊','歴':'歷','徳':'德','絶':'絕','渉':'涉','闗':'關','刋':'刊','髙':'高','𫝊':'傳','䇿':'策','説':'說','録':'錄','凖':'準'}
def K(n): return _K0(''.join(X2.get(c,c) for c in n))
CUR_RAW={
'史記':'d59f20aowb9c','太史公書':'d59f20aowb9c','太史公記':'d59f20aowb9c','漢書':'d59f1iqd854w','左傳':'d59ezak6jq4g','左氏':'d59ezak6jq4g','左氏傳':'d59ezak6jq4g','春秋左氏傳':'d59ezak6jq4g','春秋':'d59ezajq05c0','春秋經':'d59ezajq05c0','春秋傳':'d59ezak6jq4g',
'括地志':'d59f28m8npj4','括地誌':'d59f28m8npj4','國語':'d59ezahlu8sg','戰國策':'d59f1i99cxds','戰國䇿':'d59f1i99cxds','尚書':'d59ezajmkjcw','詩':'d59ezak9zc3k','詩經':'d59ezak9zc3k','易':'d59ezakdey2o','周易':'d59ezakdey2o',
'周禮':'d59f1ioc6m0w','禮記':'d59f1iofm800','爾雅':'d59f24mpohs2','說文':'d59f24lmclc5','世本':'d59f24m6bs3k','系本':'d59f24m6bs3k','竹書紀年':'d59fy03pxeyo','紀年':'d59fy03pxeyo','汲冢紀年':'d59fy03pxeyo','家語':'d59fy0hy5wxs','孔子家語':'d59fy0hy5wxs',
'山海經':'d59fyja5auwx','論語':'d59f1iopaku8','孟子':'d59ezajwvda8','莊子':'d59ezaj2wl4w','管子':'d59ezahspgqo','韓子':'d59ezkx3p91c','淮南子':'d59fy0zwmdxe','呂氏春秋':'d59ezkwuylts','公羊傳':'d59f1ioj1tz4','穀梁傳':'d59ezajtfrb4',
'大戴禮記':'d59f1ikv0g74','大戴禮':'d59f1ikv0g74','帝王世紀':'d59f27vmd5vm','楚漢春秋':'d59f23nvs7pg','水經':'d59f208zpssg','水經注':'d59f283z9xj8','說苑':'d59f1iqmwhz4','韓詩外傳':'d59f1iqgnr40','吳越春秋':'d59f205x7shs','方言':'d59f206kbcow','列女傳':'d59f2071hekg','皇覽':'d59f27sq3wg2','後漢書':'d59f28715gqo','越絕書':'d59f206hi7sw','漢紀':'d59f207wdwcg','釋名':'d59f1iqtrpxc','博物志':'d59f27x6jvnl','楚辭':'d59f209xqo00','離騷':'d59f2ew288w2','白虎通':'d59f2084tb0g','白虎通義':'d59f2084tb0g','周書':'d59f2evqzpc3','逸周書':'d59f2evqzpc3','史記索隱':'d59f28mxmozq','史記正義':'d59f28mnyc5d','漢書藝文志':'d59f23o7ygw2','樂記':'d59f23nolr7r','晏子春秋':'d59fy03b99fl','列子':'d59ezahwgb9c','荀子':'d59ezahp9urk','墨子':'d59ezahzvx8g','列仙傳':'d59f2095c2kg','神異經':'d59f20773ocg','三輔黃圖':'d59f2nkh7xfk','輿地志':'d59f285lyjnl','十道志':'d59f2869okxs','三輔舊事':'d59f24lnws1s',
}
CUR={K(k):v for k,v in CUR_RAW.items()}
SHIJI,HAN,HHAN,SHU,SHI_J,LIJI='d59f20aowb9c','d59f1iqd854w','d59f28715gqo','d59ezajmkjcw','d59ezak9zc3k','d59f1iofm800'
PART={}
for t in '本紀 世家 列傳 系家 封禪書 河渠書 律書 曆書 歷書 天官書 平準書 禮書 樂書 年表 功臣表 功臣年表 三代世表 世表 十二諸侯年表 十表 八書 自序 太史公自序'.split(): PART[t]=SHIJI
for t in '地理志 百官表 百官公卿表 漢書表 漢地理志 漢書百官表 漢表 古今人表 藝文志 漢志 五行志 天文志 食貨志 郊祀志 溝洫志 律曆志 刑法志 禮樂志 百官志 地理誌'.split(): PART[t]=HAN
PART['郡國志']=HHAN
for t in '康王之誥 咸有一德 微子之命 大禹謨 伊訓 仲虺之誥 湯誥 太誓 禹貢 康誥 甘誓 湯誓 堯典 舜典 洪範 顧命 呂刑 酒誥 召誥 洛誥 牧誓 費誓 秦誓 益稷 皋陶謨 金縢 立政 無逸 君奭 微子 太甲 盤庚 說命 高宗肜日 西伯戡黎 泰誓 武成 禹貢'.split(): PART[t]=SHU
for t in '小雅 大雅 國風 周頌 魯頌 商頌 關雎 鹿鳴'.split(): PART[t]=SHI_J
PARTK={K(k):v for k,v in PART.items()}
CAN={}
def canon(i):
    for t,l in WK.items():
        pass
def name_of(i):
    return INFO[i]['t'] if i in INFO else None
IDT={i:t for t,l in WK.items() for (tt,i) in l for t in [tt]}
def decide(text):
    k=K(text)
    if k in CUR: i=CUR[k]; return ('matched',i,None,'cur')
    if k.startswith(K('漢書')) and len(k)>2 and k[2:] in PARTK: return ('matched',HAN,'part_of_work','part')
    # part-of
    for suf,i in sorted(PARTK.items(),key=lambda x:-len(x[0])):
        if k==suf or (suf in tuple(K(x) for x in ('本紀','世家','列傳','系家','年表','功臣表')) and k.endswith(suf) and len(k)<=len(suf)+4): return ('matched',i,'part_of_work','part')
    cs=[(tt,i) for tt,i in WK.get(k,[]) if info(tt,i)['st'] not in('article','poem')]
    if not cs: return ('keep',None,None,'nocand')
    sc=sorted((info(tt,i) for tt,i in cs),key=lambda x:-x['score'])
    if len(cs)==1:
        if len(k)>=3: return ('matched',sc[0]['id'],None,'uniq')
        return ('ambiguous',[x['id'] for x in sc],None,'uniq-short')
    if sc[0]['score']>=6 and sc[0]['score']>=2*sc[1]['score'] and len(k)>=3 and sc[0]['canon']: return ('matched',sc[0]['id'],None,'dom')
    return ('ambiguous',[x['id'] for x in sc[:6]],None,'multi')
if __name__=='__main__':
    c=collections.Counter()
    for v in vols():
        for t in load_ent(v)['entities']:
            if t['type']=='work': c[t['text']]+=1
    st=collections.Counter();ex=collections.defaultdict(list)
    for t,n in c.items():
        d=decide(t); st[(d[0],d[3])]+=n; ex[(d[0],d[3])].append((n,t,d[1]))
    print(st)
    for k in [('matched','uniq'),('matched','dom'),('matched','part'),('keep','nocand')]:
        print(k, sorted(ex[k],reverse=True)[:45] if k[1]!='uniq' else [(n,t) for n,t,_ in sorted(ex[k],reverse=True)[:60]])

def apply_work():
    out=[]
    for v in vols():
        for t in load_ent(v)['entities']:
            if t['type']!='work': continue
            d=decide(t['text'])
            out.append((v,t['id'],t['text'],t['target']['status'])+d)
    pickle.dump(out,open('dec_work.pkl','wb')); return out
