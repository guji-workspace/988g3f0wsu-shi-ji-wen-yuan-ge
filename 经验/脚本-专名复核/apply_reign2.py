import json,glob,os,re,collections,sys
DRY='--write' not in sys.argv
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
def dump(d):
    head='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(d[k],ensure_ascii=False)},\n' for k in d if k!='entities')
    return head+'  "entities": [\n'+',\n'.join('    '+json.dumps(e,ensure_ascii=False) for e in d['entities'])+'\n  ]\n}\n'
LINK=[(r'^乾隆','hixi1ubqbwur','乾隆'),(r'^開皇','hixi1ubniry8','開皇'),(r'永嘉','hixi1ublncp3','永嘉'),(r'^景帝中[二三四五六元]年','hixidx4p62v4','中元'),(r'[太大]初','hixi1ubkeejp','太初')]
ERA=re.compile(r'^[^\d]{0,9}?[元正一二三四五六七八九十廿卅百初]*[年載]?[^年]{0,12}$')
st=collections.Counter();left=collections.Counter()
for f in sorted(glob.glob(D+'/*.entity.json')):
    v=os.path.basename(f)[:2];raw=open(f,encoding='utf8').read();d=json.loads(raw);new=[];ch=0
    for e in d['entities']:
        if e['type']!='reign' or e['target']['status']!='new_candidate': new.append(e);continue
        t=e['text'];hit=None
        for p,i,n in LINK:
            if re.search(p,t): hit=(i,n);break
        if hit:
            e['target']={'status':'matched','entity_id':hit[0],'canonical_name':hit[1],'note':'按文意消歧 2026-12：reign'};st['link']+=1;new.append(e);ch+=1;continue
        if re.search(r'年|元|朔|月|日|^壬申$|甲戍|[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]',t):
            st['rm']+=1;ch+=1;continue
        left[t]+=1;new.append(e)
    if ch and not DRY:
        d['entities']=new;open(f,'w',encoding='utf8').write(dump(d))
print('DRY' if DRY else 'WRITE',dict(st),dict(left))
