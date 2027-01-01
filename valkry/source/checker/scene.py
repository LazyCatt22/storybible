"""Checks every line of every scene in valkry/app/scenes against the grammar and the word list."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import v2
S=os.path.join(H,'../../app/scenes'); T=os.path.join(H,'../scenes'); tot=bad=0; n=[]
for s in json.load(open(S+'/order.json')):
    for l in json.load(open(f'{S}/{s}.json' if os.path.exists(f'{S}/{s}.json') else f'{T}/{s}.json',encoding='utf-8'))['lines']:
        f=v2.bad(v2.validate(l['v'],'talk')); tot+=1; bad+=bool(f); n.append(len(v2.toks(l['v'])))
        if f: print('FAIL',s,l['v'],f)
print(tot-bad,'of',tot,'lines pass; words per line: average %.1f, longest %d'%(sum(n)/len(n),max(n)))
