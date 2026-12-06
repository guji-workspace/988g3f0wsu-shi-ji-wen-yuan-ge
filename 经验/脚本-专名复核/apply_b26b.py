import sys,json,glob,os,collections
sys.path.insert(0,'.')
import gen_rules as G
DRY='--write' not in sys.argv
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
dec=G.decide(); ST=collections.Counter()
for f in sorted(glob.glob(D+'/*.entity.json')):
    v=os.path.basename(f)[:2]; raw=open(f,encoding='utf8').read(); d=json.loads(raw); ch=0
    assert dump(d)==raw
    for e in d['entities']:
        if e['target']['status']!='new_candidate': continue
        k=(v,e['id'])
        if k in dec:
            i,c,why=dec[k]
            e['target']={'status':'matched','entity_id':i,'canonical_name':c,'note':'按文意消歧 2026-12：'+why}; ST[c]+=1; ch+=1
        elif e['type']=='place' and e['text'] in('菑川','葘川'):
            e['target']={'status':'matched','entity_id':'hixiz3xn77f2','canonical_name':'淄川國','note':'按文意消歧 2026-12：漢菑川國（異體菑／淄／葘）'}; ST['淄川國']+=1; ch+=1
    if ch and not DRY: open(f,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(ST),sum(ST.values()))
