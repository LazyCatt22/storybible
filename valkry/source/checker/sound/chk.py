from rules import *; from data import *; import sys,collections,itertools
import cmudict,wordfreq,re
print('roots',len(roots),'resh',len(RESH),'keep',KEEP)
assert all(k in roots for k in RESH), [k for k in RESH if k not in roots]
assert all(k in comp for k in CRESH)
allnew=[(n,l) for n,l,g in RESH.values()]+[(w,l) for l,w,g in NS]
for w,l in allnew:
    L,ok,why=legal_root(w)
    if L!=l or not ok: print('BAD',w,l,L,ok,why)
for w in KEEP: print(w,D[w]['reg'],legal_root(w),end='; ')
print()
olds=set(D)
attroot=[f for f in D if D[f]['att'] and not f[0].isupper() and '-' not in f and 'part' not in D[f]['pos'] and len(frame(f))==3 and "'" not in f]
print(attroot)
ROOTS=[w for w,l in allnew]+KEEP+attroot+['kuln']
print('dups',[w for w,c in collections.Counter(ROOTS).items() if c>1],'reuse',[w for w,l in allnew if w in olds])
e=collections.defaultdict(list)
for w in ROOTS: e[ending(w)].append(w)
for k,v in sorted(e.items(),key=lambda x:-len(x[1])):
    if len(v)>=3: print(k,v)
print('TWINS',[(a,b) for a,b in itertools.combinations(ROOTS,2) if twins(a,b)])
# english
pr=collections.defaultdict(list)
for w,ps in cmudict.dict().items():
    for p in ps: pr[' '.join(re.sub(r'\d','',x) for x in p)].append(w)
CM={'kh':['K'],'th':['TH'],'sh':['SH'],'vh':['V','F'],'nh':['N'],'rr':['R'],'k':['K'],'g':['G'],'t':['T'],'d':['D'],'s':['S'],'v':['V'],'h':['HH'],'n':['N'],'m':['M'],'l':['L'],'r':['R']}
VM={'a':['AE','AA','AO','AH','EY'],'e':['EH','AH','IH','IY'],'i':['IH','AH','IY'],'o':['AA','AO','OW','AH'],'u':['AH','UH','UW'],'ae':['AE','EY'],'uu':['UW']}
def eng(w):
    s=sounds(w); o=[]
    for i,x in enumerate(s):
        if i and s[i-1]==x and x not in V: continue
        if x in V:
            op=list(VM[x])
            if i+1<len(s) and s[i+1]=='r': op=op+['ER*']
            o.append(op)
        else: o.append(CM[x])
    res=set()
    for c in itertools.product(*o):
        t=' '.join(c).replace('ER* R','ER').replace('ER*','ER')
        for h in pr.get(t,[]):
            if wordfreq.zipf_frequency(h,'en')>=2.3: res.add(h)
    return res
if __name__=='__main__':
    for w in [w for w,l in allnew]+list(CRESH.values())+KEEP+WORN+['kuln']:
        z=wordfreq.zipf_frequency(w,'en')
        h=eng(w)
        if h or z>=1.8: print('ENG',w,round(z,1),h)
