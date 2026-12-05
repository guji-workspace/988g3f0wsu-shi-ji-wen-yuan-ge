import sys,re,json,pickle,collections,os;sys.path.insert(0,'.')
from man import KIND
from place_res import _V
rows,where=pickle.load(open('cls0.pkl','rb'))
SUF=[('M','山嶽岳嶺坂阪'),('W','水河江渠溝汭澗浦渭津'),('L','澤湖池淵'),('H','海'),('B','宮宫殿閣臺觀闕'),('G','門'),('T','廟祠'),('Y','園苑'),('O','冢寢'),('R','氏戎狄夷胡羌蠻翟'),('S','縣'),('Z','州'),('J','郡'),('P','國'),('G','闗關塞'),('C','城鄉亭邑里丘邱畤陵')]
def rule(c):
    for k,s in SUF:
        if len(c)>=2 and c[-1] in s: return k
KN={}
recs=[]
for c,n,cnt,kind in rows:
    if kind: continue
    k=KIND.get(c) or rule(c) or ('C' if n>=4 else None)
    if k in (None,'X'): continue
    if k=='S' and len(c)>=5 and c!='襃城縣': continue
    recs.append((c,n,cnt,k))
print(len(recs),collections.Counter(r[3] for r in recs),sum(r[1] for r in recs))
pickle.dump(recs,open('place_new.pkl','wb'))
