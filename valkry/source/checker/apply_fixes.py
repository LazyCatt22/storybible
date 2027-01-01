"""apply_fixes.py FILE: applies a list of exact corrections (file, where, field, old, new)."""
import json,io,re,sys
F=json.load(open(sys.argv[1],encoding='utf-8')); D={}; n=0; bad=[]
def load(p):
    if p not in D: D[p]=json.load(open(p,encoding='utf-8')) if p.endswith('.json') else io.open(p,encoding='utf-8').read()
    return D[p]
def setp(o,path,old,new):
    ks=re.findall(r'[a-z_]+|\d+',path)
    for k in ks[:-1]: o=o[int(k)] if k.isdigit() else o[k]
    k=ks[-1]; k=int(k) if k.isdigit() else k
    if o[k]==old: o[k]=new; return True
    if isinstance(o[k],str) and old and o[k].count(old)==1: o[k]=o[k].replace(old,new); return True
    return False
for f in F:
    d=load(f['file']); w=str(f['where']); ok=False
    try:
        if isinstance(d,str):
            if d.count(f['old'])==1: D[f['file']]=d.replace(f['old'],f['new']); ok=True
        else:
            if 'scenes' in f['file']: o=d['lines'][int(re.search(r'line (\d+)',w).group(1))] if 'line' in w else d
            elif 'idioms' in f['file']: o=d[int(re.search(r'\d+',w).group())]
            else: o=next(e for e in d if e.get('v')==w)
            ok=setp(o,f['field'],f['old'],f['new'])
    except Exception as e: f['error']=repr(e)
    n+=ok
    if not ok: bad.append(f)
for p,d in D.items(): io.open(p,'w',encoding='utf-8').write(d if isinstance(d,str) else json.dumps(d,ensure_ascii=False,indent=1 if 'scenes' in p else 0)+'\n')
print('applied',n,'of',len(F)); [print('NOT',b) for b in bad[:15]]
for p,d in D.items():
    if 'scenes' in p:
        for i,l in enumerate(d['lines']):
            if l.get('parts') and ' '.join(x['v'] for x in l['parts'])!=l['v']: print('PARTS',p,i)
