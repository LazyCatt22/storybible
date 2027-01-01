from rules import *; from data import *; from chk import ROOTS
import itertools,collections
def st(name,W):
    W=[w for w in W if len(frame(w))==3]
    n={x for a,b in itertools.combinations(W,2) if twins(a,b) for x in(a,b)}
    c=collections.Counter(ending(w) for w in W)
    print('STAT',name,len(W),'one-syllable; with a twin',len(n),round(100*len(n)/len(W)),'%; largest endings',c.most_common(6),'over four',sum(v>4 for v in c.values()))
att=[w for w in ROOTS if w in D and D[w]['att'] and w not in('sa','to')]
st('before',att+roots); st('after',[w for w in ROOTS if w not in('sa','to')]); st('attested only',att)
new=set(ROOTS)-set(att)
tw={x for a,b in itertools.combinations([w for w in ROOTS if w not in('sa','to')],2) if twins(a,b) for x in (a,b)}
print('STAT polysyll roots',sum(len(frame(w))>3 for w in ROOTS),'of',len(ROOTS),'non-attested roots with any twin',len(new&tw),'of',len(new))
