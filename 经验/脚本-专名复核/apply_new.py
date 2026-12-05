import sys,json,pickle,collections;sys.path.insert(0,'.')
from lib import *
M=pickle.load(open('place_map.pkl','rb'))
import place_res as pr
PID=pr.PID
DYN={'匈奴':('hixif42cwjke','匈奴'),'匃奴':('hixif42cwjke','匈奴'),'殷':('hixi1ubk35zw','商'),'蜀漢':('hixi1ubk35z9','三國蜀'),'東周':('hixi1ubkeeio','東周'),'西周':('hixi1ubkeeit','西周'),'高驪':('hixierjw7pqn','高句麗')}
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
NOTE='地名复核 2026-12：补建条目回挂'
ST=collections.Counter(); ch={}
for v in vols():
    p=f'{D}/{v}.entity.json'; raw=open(p,encoding='utf8').read(); d=json.loads(raw); n=0
    for e in d['entities']:
        if e['type']!='place' or e['target']['status']!='new_candidate': continue
        t=e['text']
        if t in DYN or (t=='宛' and v=='40'):
            i,c=DYN[t] if t in DYN else ('hixif42cwjl3','大宛')
            e['type']='dynasty'; e['target']={'status':'matched','entity_id':i,'canonical_name':c,'note':NOTE}; ST['dyn']+=1; n+=1; continue
        m=M.get(t)
        if not m: continue
        i,pn,k=m
        if isinstance(i,list):
            if len(i)==1: e['target']={'status':'matched','entity_id':i[0],'canonical_name':PID[i[0]]['pn'],'note':NOTE}; ST['exist1']+=1
            else: e['target']={'status':'ambiguous','canonical_name':t,'candidates':[{'entity_id':x,'canonical_name':PID[x]['pn']} for x in i[:6]],'note':'同名多条，'+NOTE}; ST['existN']+=1
        else:
            e['target']={'status':'matched','entity_id':i,'canonical_name':pn,'note':NOTE}; ST['new']+=1
        n+=1
    if n: ch[v]=dump(d)
print(ST,len(ch))
if '--write' in sys.argv:
    for v,o in ch.items(): open(f'{D}/{v}.entity.json','w',encoding='utf8').write(o)
