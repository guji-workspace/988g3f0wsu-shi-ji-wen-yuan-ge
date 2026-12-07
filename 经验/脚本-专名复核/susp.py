import csv,sys,collections,random
sys.path.insert(0,'.')
from res_common import K
csv.field_size_limit(10**8)
rows=list(csv.DictReader(open('/home/user/ai-team/domain/专名/史记回挂/people-已挂疑错配-汇总.tsv',encoding='utf8'),delimiter='\t'))
TITLE=tuple('帝王公侯君')
def cls(x):
    t,c=x['text'],x['canonical'].split('（')[0]
    kt,kc=K(t),K(c)
    if len(t)==1: return 'unlink'
    if kt==kc and len(t)>=3: return 'keep'
    if t.endswith(TITLE):
        if len(t)>=3 and t[0] in '魏隋唐宋晉梁陳齊周漢秦楚' and K(t[1:])!=kt and x['dynasty'] in('三國魏','隋','唐','北宋','南宋','西晉','東晉','南朝梁','南朝陳','南朝齊','北周','北齊','後梁','後唐') and False: return 'keep'
        return 'unlink'
    return 'review'
if __name__=='__main__':
    c=collections.Counter(cls(x) for x in rows);n=collections.Counter()
    for x in rows:n[cls(x)]+=int(x['n'])
    print(c,n)
    random.seed(3)
    for k in ('keep','unlink','review'):
        L=[x for x in rows if cls(x)==k]
        print('==',k,len(L))
        for x in random.sample(L,min(14,len(L))): print(x['n'],x['text'],'→',x['canonical'],x['dynasty'],'|',x['chapters(top3)'][:24],'|',x['ctx例1'][:50])
