"""Checks every example in the word lists and every saying with v2.py."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import v2
D=os.path.join(H,'..'); J=lambda f:json.load(open(os.path.join(D,f),encoding='utf-8')); R=[]
for f in ('words-merged.json','words-extra.json'):
    for e in J(f): R+=[(f,e['v'],x['ex'],x['gl']) for x in [e]+e.get('more',[])]
for i,e in enumerate(J('idioms.json')): R+=[('idioms',i,e['v'],e['gl']),('idioms',i,e['ex'],e['ex_gl'])]
bad=[(f,w,x,b) for f,w,x,g in R for b in [v2.bad(v2.validate(x,'talk'))] if b]
gl=[(f,w,x,g) for f,w,x,g in R if len(v2.toks(x))!=len(g.split())]
print(len(R)-len(bad),'of',len(R),'pass;',len(gl),'gloss mismatches')
for b in bad[:30]+gl[:10]: print(b)
