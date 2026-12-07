import sys,json,glob,os,re,collections
sys.path.insert(0,'.')
from susp import rows,cls
DRY='--write' not in sys.argv
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
RR={4,5,6,7,8,9,10,11}
from res_common import rank,byid
tomb={}
def decide(x):
    c=cls(x)
    if x['text']=='劉敬叔': return 'unlink'
    if c!='review': return c
    if x['chapters(top3)'].strip(': 0123456789;')=='' : return 'keep'   # 馆臣职名表
    if re.search(r'【[^】]+】(曰|云|據|以為|補注|案|按)',x['ctx例1']+x['ctx例2']): 
        rr=byid.get(x['entity_id'])
        if rr and (rank(rr) or 0)>=4 and len(x['text'])>=3: return 'keep'
    return 'ambig'
dec={(x['text'],x['entity_id']):decide(x) for x in rows}
print(collections.Counter(dec.values()))
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
ST=collections.Counter()
for f in sorted(glob.glob(D+'/*.entity.json')):
    raw=open(f,encoding='utf8').read();d=json.loads(raw);ch=0
    for e in d['entities']:
        t=e['target']
        if e['type']!='people' or t['status']!='matched': continue
        k=(e['text'],t.get('entity_id'));a=dec.get(k)
        if a is None: continue
        ST[a]+=1
        if a=='unlink': e['target']={'status':'new_candidate','canonical_name':e['text'],'note':'A12 疑错配，已解除挂接，待确认 2026-12'};ch+=1
        elif a=='ambig': e['target']={'status':'ambiguous','canonical_name':e['text'],'candidates':[{'entity_id':t['entity_id'],'canonical_name':t.get('canonical_name')}],'note':'A12 疑错配，待人审 2026-12'};ch+=1
    if ch and not DRY: open(f,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(ST))
