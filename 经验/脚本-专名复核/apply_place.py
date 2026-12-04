import sys,json,pickle,collections;sys.path.insert(0,'.')
from lib import *
from place_res import PID
dec={(r[0],r[1]):r for r in pickle.load(open('dec_place.pkl','rb'))}
NOTE='地名复核 2026-12：按文本时代筛朝代'
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
ST=collections.Counter(); ch={}
for v in vols():
    p=f'{D}/{v}.entity.json'; raw=open(p,encoding='utf8').read(); d=json.loads(raw); n=0
    for e in d['entities']:
        r=dec.get((v,e['id']))
        if not r or r[4]=='none': continue
        if e['text']=='宛' and v=='40': continue
        old=r[3]; ids=r[5]
        if r[4]=='one':
            i=ids[0]
            if old=='matched_bad' and e['target'].get('entity_id')==i: continue
            e['target']={'status':'matched','entity_id':i,'canonical_name':PID[i]['pn'],'note':NOTE}
        else:
            e['target']={'status':'ambiguous','canonical_name':e['text'],'candidates':[{'entity_id':i,'canonical_name':PID[i]['pn']} for i in ids[:6]],'note':'同名多条，'+NOTE}
        ST[(old,r[4])]+=1; n+=1
    if n: ch[v]=dump(d)
print(ST,len(ch))
if '--write' in sys.argv:
    for v,o in ch.items(): open(f'{D}/{v}.entity.json','w',encoding='utf8').write(o)
