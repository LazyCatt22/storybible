# -*- coding: utf-8 -*-
"""Checks valkry/draft/scene.json, or another file of the same make, with v2.py."""
import json, os, sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import v2
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'..','scene.json')
sc=json.load(open(P,encoding='utf-8')); bad=0
for l in sc['lines']:
    f=v2.validate(l['v']); b=v2.bad(f); bad+=bool(b)
    print('PASS' if not b else 'FAIL', l['v'], f or '')
print(len(sc['lines'])-bad,'of',len(sc['lines']),'pass')
