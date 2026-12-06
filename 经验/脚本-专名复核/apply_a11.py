import sys,json,glob,os,collections
DRY='--write' not in sys.argv
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
rows=[json.loads(l) for l in open('/home/user/ai-team/domain/文本/专名待建/done/b26/A11.jsonl')]
K={r['key'][5:]:r for r in rows}
W='/home/user/open-guji/book-index/Work'
ids={r['entity_id'] for r in rows if r.get('entity_id')}
name={}
for root,ds,fs in os.walk(W):
    for f in fs:
        i=f.split('-')[0]
        if i in ids: name[i]=json.load(open(os.path.join(root,f))).get('primary_name') or json.load(open(os.path.join(root,f))).get('title')
miss=[i for i in ids if i not in name]
print('ids',len(ids),'found',len(name),'missing',miss)
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
ST=collections.Counter()
for f in sorted(glob.glob(D+'/*.entity.json')):
    raw=open(f,encoding='utf8').read();d=json.loads(raw);new=[];ch=0
    for e in d['entities']:
        r=K.get(e['text'])
        if e['type']!='work' or e['target']['status']!='new_candidate' or not r: new.append(e);continue
        a=r['action']
        if a in('part_of','mapped') and r.get('entity_id') in name:
            t={'status':'matched','entity_id':r['entity_id'],'canonical_name':name[r['entity_id']]}
            if a=='part_of': t['coarse']='part_of_work';t['note']='篇名，挂上位书'
            else: t['note']='A11 b26 回挂 2026-12'
            e['target']=t;ST[a]+=1;ch+=1;new.append(e)
        elif a=='not_entity': ST['rm']+=1;ch+=1
        else: new.append(e)
    if ch and not DRY: d['entities']=new;open(f,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(ST))
