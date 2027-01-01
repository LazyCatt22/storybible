from rules import *; from data import *; from samples import *
import collections
print("1. ATTESTED")
att=[f for f in D if D[f]['att']]
part=[f for f in att if 'part' in D[f]['pos'] or 'pron' in D[f]['pos']]
aff=[f for f in att if (f[0]=='-' or f[-1]=='-')]
words=[f for f in att if f not in part and f not in aff]
bad=[]; by=collections.defaultdict(list)
for w in words:
    ok=legal_built(w); L=layer(w if w!="Lan-kary" and w!="Valkry" else w[:-1]+'eth')
    by[L].append(w)
    if not ok: bad.append(w)
print("  words:",len(words)," pass:",len(words)-len(bad)," fail:",bad)
for L in by: print("  heard as",L,":",len(by[L]))
print("  particles and pronouns:",len(part)," contain i:",[p for p in part if 'i' in p])
print("  endings, prefixes and bound stems:",len(aff)," contain i:",[p for p in aff if 'i' in p])
print("2. SAMPLES")
for L,ws in SAMPLES.items():
    r=[(w,)+legal_root(w) for w in ws]
    print("  %-7s %d given, %d legal and heard as %s; failures %s"%(L,len(ws),sum(x[1]==L and x[2] for x in r),L,[x for x in r if x[1]!=L or not x[2]]))
print("3. RESHAPED ROOTS")
r=[(o,n,L)+legal_root(n) for o,(n,L,g) in RESH.items()]
print("  ",len(r),"reshaped; legal and in the intended layer:",sum(x[3]==x[2] and x[4] for x in r),"; failures",[x for x in r if x[3]!=x[2] or not x[4]])
print("  ",dict(collections.Counter(x[2] for x in r)))
print("4. KEPT COINED ROOTS")
r=[(w,)+legal_root(w) for w in KEEP]; print("  ",len(r),"kept; legal:",sum(x[2] for x in r), dict(collections.Counter(x[1] for x in r)))
print("5. BUILT, WORN AND EARLY WORDS")
bw=sorted(set([CRESH.get(c,c) for c in comp]+WORN+['kuln','tovh']+NUMS))
print("  ",len(bw),"tested; fail the seam rule:",[w for w in bw if not legal_built(w)])
print("   heard as:",dict(collections.Counter(layer(w) for w in bw)))
print("6. FOSSILS (expected to break a rule)")
for w in FOSS: print("   %-14s layer %-7s legal root %-5s legal build %s"%(w,layer(w),legal_root(w)[1],legal_built(w)))
print("7. BLIND TEST")
def which(w):
    f=frame(w); vs=f[1::2]
    if f[0]=='r': return '1, opens on r'
    if 'i' in vs: return '1, has an i'
    L=layer(w)
    return {'First':'2, ends -'+f[-1],'Second':'3, held '+f[-3]+', ends -'+f[-1],'High':'4, none of the others'}[L]
n=0
for w,k in BLIND:
    L=layer(w); n+=L==k; print("   %-11s %-7s decided by question %s%s"%(w,L,which(w),'' if L==k else '   <-- INTENDED '+k))
print("  ",n,"of",len(BLIND),"as intended")

print("8. SPELLINGS AN ENGLISH VOICE MISREADS")
new=[v[0] for v in RESH.values()]+[w for _,w,_ in NS]+WORN+NUMS+['kuln']
print("   new words:",[w for w in new if misread(w)]); print("   kept words:",[w for w in KEEP if misread(w)])
