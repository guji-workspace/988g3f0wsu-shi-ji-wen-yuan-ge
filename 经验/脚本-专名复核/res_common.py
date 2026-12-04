import sys,pickle,collections,re,json
sys.path.insert(0,'.')
from lib import *; from ctx import *
import opencc
T=opencc.OpenCC('t2s')
EXT={'𤣥':'玄','隠':'隱','觧':'解','䝉':'蒙','𫝊':'傳','廵':'巡','髙':'高','夀':'壽','敎':'教','羙':'美','隂':'陰','歴':'歷','黒':'黑','懐':'懷','臯':'皋','㑹':'會','釡':'釜','𣏌':'杞','兠':'兜','蓻':'藝','蓺':'藝','冣':'最','頴':'穎','啟':'啓','彞':'彝','註':'注','顔':'顏','冲':'沖','邱':'丘','鈎':'鉤','巖':'岩','璇':'璿','温':'溫',
'呉':'吳','椘':'楚','蘓':'蘇','竒':'奇','逺':'遠','𢎞':'弘','闗':'關','鴈':'雁','恵':'惠','嵗':'歲','晋':'晉','覇':'霸','𮜿':'亂','䖍':'虔','衞':'衛','荆':'荊','徳':'德','従':'從','舎':'舍','脩':'修','歸':'歸','䇿':'策','𡚁':'弊','爲':'為','勲':'勳','説':'說','隨':'隨','緫':'總','鄕':'鄉','隱':'隱','嶽':'岳','綂':'統','㨿':'據','壊':'壞','岳':'岳'}
def K(n): return T.convert(''.join(EXT.get(c,c) for c in n))
R=pickle.load(open('entity_idx.pkl','rb')); byid={r['id']:r for r in R}
RANK_PER={'pre-qin':0,'qin-han':1,'three-kingdoms':2,'jin':3,'nanbeichao':4,'sui-tang':5,'five-dynasties':6,'song':7,'liao-jin-yuan':8,'ming':9,'qing':10,'modern':11}
def rank(r):
    dy=r['dy']
    if dy:
        if dy in('東漢','後漢','東漢末'): return 1.5
        if dy.startswith('三國') : return 2
        if any(dy.startswith(x) for x in('上古','夏','商','西周','周','春秋','戰國','先秦','秦','西漢','漢','兩漢')) and dy not in ('漢（劉黑闥）',): return 0 if dy.startswith(('上古','夏','商','西周','周','春秋','戰國','先秦')) else 1
        if dy in ('晉','西晉','東晉','前趙','前涼','成漢','後趙','前秦','後秦','前燕','後燕','南燕','西秦','後涼','北涼','南涼','西涼','夏','北燕'): return 3
        if dy.startswith('南朝') or dy in('北魏','東魏','西魏','北齊','北周','南北朝','西梁','後梁(南朝)'): return 4
        if dy in('隋','唐'): return 5
        if dy.startswith('五代') or dy in('後唐','後晉','後漢','後周','後蜀','前蜀','南唐','楊吳','閩','吳越','南漢','荊南'): return 6
        if dy in('宋','北宋','南宋','趙宋','遼','西夏'): return 7
        if dy in('金','元','北元','宋末元初'): return 8
        if dy in('明','元末明初','朝鮮','日本','高麗','越南','琉球','安南'): return 9
        if dy in('清','明末清初'): return 10
        if dy in('中華民國','民國'): return 11
    p=r['per']
    if p in RANK_PER: return RANK_PER[p]
    return None
LIM={'main':1.5,'集解':4,'索隱':5,'正義':5,'jz?':10}
def lim(layer,vol):
    if vol=='01': return 11
    return LIM.get(layer,5)
