# -*- coding: utf-8 -*-
"""Checks valkry/draft/scene.json against both foundation drafts.
Word shapes: the lists in 01-sound.md. Sentence grammar: v2.py, which knows the old
vocabulary, so each reshaped word is put back to its old form first."""
import json,re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import v2
D=os.path.join(H,'..'); md=open(os.path.join(D,'01-sound.md'),encoding='utf-8').read()
old={}
for part in (md[md.index('### 6.3'):md.index('**Kept, 29')], md[md.index('### 6.4'):md.index('### 6.5')]):
    for line in part.splitlines():
        c=[x.strip() for x in line.strip('|').split('|')]
        for k in range(0,len(c)-2,3):
            if c[k].startswith('`') and c[k+1].startswith('`'): old[c[k+1].strip('`')]=c[k].strip('`')
taken=set(re.findall(r"[A-Za-z'-]+",md[md.index('### 7.5'):md.index('## 8.')]))|v2.NEW|{'de','ga','le','khe','thu'}
low={t.lower() for t in taken}
sc=json.load(open(os.path.join(D,'scene.json'),encoding='utf-8')); bad=0
for l in sc['lines']:
    w=re.findall(r"[A-Za-z'-]+",l['v'])
    unk=[x for x in w if x.lower() not in low]
    def back(m):
        x=m.group(0); k=x.lower()
        if k in old: o=old[k]
        elif k in low and k not in {t.lower() for t in v2.NEW} and not v2.classes(x.lower() if x[0].isupper() else x): return '[NEW]'
        else: o=k
        return o.capitalize() if x[0].isupper() else o
    t=re.sub(r"[A-Za-z'-]+",back,l['v'])
    f=v2.bad(v2.validate(t,'talk')); bad+=bool(f or unk)
    print('PASS' if not f and not unk else 'FAIL',l['v'],'|',t,f or '',('unknown '+str(unk)) if unk else '')
print(len(sc['lines'])-bad,'of',len(sc['lines']),'pass')
