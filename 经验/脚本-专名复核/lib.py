import json,glob,os,collections
D='/home/user/book-text/Book/w/s/u/988g3f0wsu/default'
def vols(): return sorted(os.path.basename(f)[:2] for f in glob.glob(D+'/*.char.json'))
def load_char(v):
    d=json.load(open(f'{D}/{v}.char.json'))
    cells=[]  # (u, char, anchor)
    for p in d['pages']:
        for c in p['columns']:
            for ce in c['cells']: cells.append((ce['u'],ce['c'],ce['a'],p['page']))
    cells.sort()
    return cells
def load_punct(v):
    d=json.load(open(f'{D}/{v}.punct.json'))
    pm=collections.defaultdict(list)
    for p in d['punctuations']:
        pm[p['u']].append((p['mark'],p.get('pos','after'),p.get('kind')))
    return d,pm
def load_ent(v): return json.load(open(f'{D}/{v}.entity.json'))
def stream(v):
    """returns list of tokens: (u,char) chars, with puncts merged into string s plus pos map"""
    cells=load_char(v); _,pm=load_punct(v)
    s=[];up=[]  # s chars; up: u for each (None for punct)
    for u,c,a,pg in cells:
        for m,pos,k in pm.get(u,[]):
            if pos=='before': s.append(m);up.append(None)
        s.append(c);up.append(u)
        for m,pos,k in pm.get(u,[]):
            if pos!='before': s.append(m);up.append(None)
    return ''.join(s),up,cells
