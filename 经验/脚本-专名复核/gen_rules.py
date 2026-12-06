import pickle,re,collections,bisect,json,sys
A=pickle.load(open('gen_all.pkl','rb'))
def sec(a,i):
    hp=[h[0] for h in a['H']];k=bisect.bisect_right(hp,i)-1
    return a['H'][k][1] if k>=0 else ''
CH={'陳勝':'hixiclqrdzk4','竇嬰':'hixict1lif51','田蚡':'hixict1lif52','秦穆公':'hixiby7kdy8c','趙武靈王':'hixiclqkirmh','主父偃':'hixhd2h9bm69'}
def decide():
    dec={}  # (v,id)->(entity_id,name,why)
    for v,a in A.items():
        s=a['s']; ents=a['ents']
        for e in ents:
            if e['type']!='people' or e['target']['status']!='new_candidate': continue
            t=e['text']; p=e['a']; k=(v,e['id'])
            if t=='陳王': dec[k]=(CH['陳勝'],'陳勝','陳王＝陳涉')
            elif t=='魏其': dec[k]=(CH['竇嬰'],'竇嬰','魏其＝魏其侯竇嬰')
            elif t=='武安' and sec(a,p)=='魏其武安侯列傳': dec[k]=(CH['田蚡'],'田蚡','魏其武安侯列傳：武安＝武安侯田蚡')
            elif t=='繆公':
                pre=s[max(0,p-40):p]
                if v=='03' or ('秦' in pre and not re.search('[宋鄭魯衛]',pre)): dec[k]=(CH['秦穆公'],'秦穆公','秦繆公（秦本紀／秦晉事语境）')
            elif t=='主父':
                ctx=s[max(0,p-300):p+300]
                near_yan=('主父偃' in ctx) or ('偃' in s[max(0,p-60):p+60])
                zhao=re.search(r'沙丘|沙邱|李兑|李兌|惠文|武靈|吳娃|胡服|公子章|傳國|傳位',s[max(0,p-120):p+120])
                if near_yan and not zhao: dec[k]=(CH['主父偃'],'主父偃','主父偃')
                elif zhao and not near_yan: dec[k]=(CH['趙武靈王'],'趙武靈王','趙武靈王自號主父')
    return dec
if __name__=='__main__':
    dec=decide(); c=collections.Counter(x[1] for x in dec.values()); print(len(dec),c)
    tot=collections.Counter()
    for v,a in A.items():
        for e in a['ents']:
            if e['type']=='people' and e['target']['status']=='new_candidate' and e['text'] in('陳王','魏其','武安','繆公','主父'): tot[e['text']]+=1
    print(tot)
