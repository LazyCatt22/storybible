"""Checks every example sentence in words-merged.json with v2.py."""
import json,os,sys,collections
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import v2
W=json.load(open(os.path.join(H,'..','words-merged.json'),encoding='utf-8')); n=ok=0; bad=[]; used=collections.Counter()
for e in W:
    for x in [e]+e.get('more',[]):
        n+=1; f=v2.bad(v2.validate(x['ex'],'talk')); ok+=not f
        for t in v2.toks(x['ex']): used[t.lower().strip("'")]+=1
        if f: bad.append((e['v'],x['ex'],f))
print(ok,'of',n,'examples pass')
for b in bad[:int(sys.argv[1]) if len(sys.argv)>1 else 25]: print(b)
