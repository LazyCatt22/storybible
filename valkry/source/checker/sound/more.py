from rules import *; from data import *; from chk import ROOTS
import re,collections,wordfreq
att=[f for f in D if D[f]['att']]
def afterc(w):
    s=sounds(w); return any(x=='kh' and i and s[i-1] not in V for i,x in enumerate(s))
print('kh after consonant, all dict:',[ (w,'A' if D[w]['att'] else 'c') for w in D if afterc(w)])
print('k after cons:',[w for w in att if any(x=='k' and i and sounds(w)[i-1] not in V for i,x in enumerate(sounds(w)))])
cor=open('/home/user/storybible/valkry/archive/v1/CORPUS.md').read(); p3=cor.split('## Part Three')[1]
chg=set(RESH)|set(CRESH)
lines=[l for l in p3.split('\n') if l.startswith('> **')]
def toks(l): return re.findall(r"[A-Za-z'-]+",l)
hit=[l for l in lines if any(t.lower().strip("-") in chg for t in toks(re.sub(r'[^*]*\*\*(.*?)\*\*[^*]*',r'\1 ',l)))]
print('corpus lines',len(lines),'touched',len(hit))
for f in('GRAMMAR','CORPUS','DICTIONARY'):
    t=open(f'/home/user/storybible/valkry/{f}.md').read()
    print(f,sum(len(re.findall(r"(?<![A-Za-z'-])"+re.escape(w)+r"(?![A-Za-z'-])",t,re.I)) for w in chg))
neww=[v[0] for v in RESH.values()]+[w for _,w,_ in NS]+list(CRESH.values())
for w in neww:
    for lg in('de','fr','es','it','pt','nl','sv','pl','tr','id','fi','da','cs','nb','sl','sh'):
        try:z=wordfreq.zipf_frequency(w,lg)
        except Exception: continue
        if z>=3.3: print(w,lg,z,end='; ')
print()
# last sound only
lab={w:legal_root(w)[0] for w in ROOTS if legal_root(w)[1]}
c=collections.defaultdict(collections.Counter)
for w,L in lab.items(): c[frame(w)[-1]][L]+=1
print({k:dict(v) for k,v in c.items() if len(v)>1}); print('last sound only right',sum(max(v.values()) for v in c.values()),'of',len(lab))
