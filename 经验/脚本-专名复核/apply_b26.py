import sys,json,pickle,collections,glob,os
DRY='--write' not in sys.argv
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
info=pickle.load(open('/tmp/b26info.pkl','rb'))
rows=[json.loads(l) for l in open('/home/user/ai-team/domain/文本/专名待建/done/b26/A12.jsonl')]
K={tuple(r['key'].split('|',1)):r for r in rows}
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
NOTE='A12 b26 回挂 2026-12'
REIGN={'大初元年':('hixi1ubkeejp','太初'),'孝景帝前二年':('hixiz2yvsirm','前元')}
def reign_map(t):
    if t in REIGN: return REIGN[t]
    import re
    if re.fullmatch(r'孝景前[二三四五六七元]年',t): return ('hixiz2yvsirm','前元')
    if re.fullmatch(r'孝景中[二三四五六元]年',t): return ('hixidx4p62v4','中元')
    return None
EXCL={'荘公','獻子','小子','越人','荆王負芻','魏丞相','樊將軍','灌將軍','韓將軍','公子職'}
ST=collections.Counter(); ch={}; BYV=collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(D+'/*.entity.json')):
    v=os.path.basename(f)[:2]; raw=open(f,encoding='utf8').read(); d=json.loads(raw)
    assert dump(d)==raw or print('fmt',v)
    new=[]
    for e in d['entities']:
        k=(e['type'],e['text']); r=K.get(k)
        if e['target']['status']!='new_candidate' or r is None: new.append(e); continue
        a=r['action']
        if e['text'] in EXCL and a=='mapped': ST['excl']+=1; new.append(e); continue
        if a in('mapped','created') and r.get('entity_id'):
            i=r['entity_id']; e['target']={'status':'matched','entity_id':i,'canonical_name':info[i]['primary_name'],'note':NOTE}
            ST[(e['type'],a)]+=1; BYV[v][a]+=1; new.append(e); continue
        if a=='not_entity' and e['type']=='people':
            ST['people_removed']+=1; BYV[v]['x']+=1; continue
        if a=='not_entity':
            rm=reign_map(e['text'])
            if rm:
                e['target']={'status':'matched','entity_id':rm[0],'canonical_name':rm[1],'note':NOTE}; ST['reign_link']+=1; new.append(e)
            else: ST['reign_removed']+=1
            BYV[v]['x']+=1; continue
        new.append(e)
    if len(new)!=len(d['entities']) or BYV[v]:
        d['entities']=new
        if not DRY: open(f,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(ST))
