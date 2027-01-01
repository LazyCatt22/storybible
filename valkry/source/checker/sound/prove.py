import random,itertools,collections
from rules import *; from data import *; from chk import ROOTS,eng
random.seed(7)
BAD='dik dic kok cok kunt kunth skunt tit shit fuk puk vag nig nigg kik spik dyk homo gai rand lund lond gand chod chut mut hag tatt jhant haram allah jes krist kaff koon kun hitl naz kkk klan gay ass anus arse turd twat slut whor rap sex'.split()
BADW=('tit','dik','nig','kunt','kunth','skunt','lund','rand','gand','tatti','diks','hag','raga','hitl','nazi','anis','anus','penis','racist','kafir')
def gen(L):
    R=RULES[L]; r=random.choice
    if L=='High': return r([b for b in R['begin'] if b!='nh'])+r(R['vowels'])+r(R['end'])
    if L=='First1': pass
    if L=='First':
        if random.random()<.4: return r(R['begin']+R['begin_cluster'])+r(R['vowels'])+r(R['end'])
        return r(R['light'])+r(R['vowels'])+r(R['begin_cluster'])+r(R['vowels'])+r(R['end'])
    if L=='Second':
        w=r([b for b in R['begin'] if b])+r(R['vowels'])+r(R['middle'])+r(R['vowels'])+r(R['end'])
        return w if random.random()<.6 else r(RULES['First']['light'])+r(R['vowels'])+w
    w=r(R['begin'])+r(R['vowels'])+r(R['middle'])+r(R['vowels'])
    if random.random()<.4: w+=r(R['middle'])+r(R['vowels'])
    return w+r(R['end'])
def keys(w):
    s=sounds(w); k=set()
    for i in range(len(s)):
        k.add(('s',tuple(s[:i]),tuple(s[i+1:])))
    return k
def dele(w):
    s=sounds(w); return {tuple(s[:i]+s[i+1:]) for i in range(len(s))}
class Bag:
    def __init__(b): b.sub=set(); b.full=set(); b.dl=set()
    def near(b,w):
        return bool(keys(w)&b.sub) or tuple(sounds(w)) in b.dl or bool(dele(w)&b.full) or tuple(sounds(w)) in b.full
    def add(b,w): b.sub|=keys(w); b.full.add(tuple(sounds(w))); b.dl|=dele(w)
base=collections.Counter(ending(w) for w in ROOTS)
raw=collections.Counter()
if __name__=='__main__':
    import functools
    # raw room: every legal root, by layer and share, before the limits
    def every():
        H=HI;F=FI;S=SE;T=TH
        for b,v,e in itertools.product([x for x in H['begin'] if x!='nh'],H['vowels'],H['end']): yield b+v+e
        for b,v,e in itertools.product(F['begin']+F['begin_cluster'],F['vowels'],F['end']): yield b+v+e
        for a,v,b,u,e in itertools.product(F['light'],F['vowels'],F['begin_cluster'],F['vowels'],F['end']): yield a+v+b+u+e
        for b,v,m,u,e in itertools.product(S['begin'],S['vowels'],S['middle'],S['vowels'],S['end']): yield b+v+m+u+e
        for b,v,m,u,e in itertools.product(T['begin'],T['vowels'],T['middle'],T['vowels'],T['end']):
            if 'i' in (v,u) or b=='r': yield b+v+m+u+e
    seen=collections.defaultdict(set); ends=collections.defaultdict(set)
    amb=0
    for w in every():
        L,ok,why=legal_root(w)
        if not ok or misread(w): amb+=1; continue
        seen[(L,owner(w))].add(w); ends[(L,owner(w))].add(ending(w))
    print('A. Legal roots of one and two syllables, and how many endings they have')
    print('share        '+''.join(f'{L:>16}' for L in('High','First','Second','Third'))+'   room under the limit of four')
    for s in range(3,8):
        cap=sum(max(0,4-base[e]) for L in('High','First','Second','Third') for e in ends[(L,s)])
        print(f"{RULES['shares'][s-3]:12} "+''.join(f"{len(seen[(L,s)]):>9}/{len(ends[(L,s)]):<6}" for L in('High','First','Second','Third'))+f"{cap:>10}")
    print('left out as spellings an English voice misreads (1.6):',amb)
    # B greedy build
    allb={}
    MIX={3:(3,150,90,117),4:(3,75,195,87),5:(3,150,90,117),6:(3,110,40,207),7:(3,60,110,187)}
    print('\nB. A trial build of each share, alone, at 360 roots, in the proportions of 7.2')
    print('   (limit of four; no twin of any existing root or of a word in the same share; no English homophone; no spelling from 1.6)')
    for s in range(3,8):
        bag=Bag(); [bag.add(w) for w in ROOTS]; cnt=collections.Counter(base); got=collections.defaultdict(list); tries=0
        want=dict(zip(('High','First','Second','Third'),MIX[s]))
        while any(len(got[L])<want[L] for L in want) and tries<400000:
            tries+=1
            L=random.choice([l for l in want if len(got[l])<want[l]]); w=gen(L)
            q=legal_root(w)
            if q[:2]!=(L,True) or owner(w)!=s or cnt[ending(w)]>=4 or any(x in w for x in BADW) or misread(w) or bag.near(w) or eng(w): continue
            bag.add(w); cnt[ending(w)]+=1; got[L].append(w)
        allb[s]=got
        print(f"   {RULES['shares'][s-3]:9}",{L:len(v) for L,v in got.items()},'total',sum(map(len,got.values())),' e.g.',' '.join(got['First'][:2]+got['Second'][:2]+got['Third'][:2]))
    M=[(w,s) for s,g in allb.items() for v in g.values() for w in v]
    c=collections.Counter(w for w,s in M); cc=base+collections.Counter(ending(w) for w,s in M)
    print('\nC. The five trial builds put together:',len(M),'new roots')
    print('   same word built twice:',sum(v>1 for v in c.values()))
    over={e:n for e,n in cc.items() if n>4}
    print('   endings over four:',over)
    sub=collections.defaultdict(set)
    tw=set()
    for w,s in M:
        for k in keys(w):
            for o in sub[k]: tw.add((o,w))
            sub[k].add(w)
        
    own=dict(M); full={tuple(sounds(w)):w for w in own}
    for w in own:
        for d in dele(w):
            if d in full: tw.add((full[d],w))
    print('   one-sound twins across two shares:',len({x for p in tw for x in p}),'words in',len(tw),'pairs')
