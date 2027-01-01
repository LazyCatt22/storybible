import json,re
s=open('/home/user/storybible/story_mindmap.html',encoding='utf-8').read()
i=s.index('const DEFAULTS=')+len('const DEFAULTS=')
d,end=json.JSONDecoder().raw_decode(s[i:])
def walk(o):
    if isinstance(o,dict):
        if o.get('id')=='valkry': yield o
        for k,v in o.items():
            if k!='changelog': yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
es=list(walk(d)); print(len(es))
json.dump(es[0],open('valkry_entry.json','w'),ensure_ascii=False,indent=1)
def strs(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for k,v in o.items():
            if k not in('changelog','img','image'): yield from strs(v)
    elif isinstance(o,list):
        for v in o: yield from strs(v)
live='\n'.join(x for x in strs(d) if len(x)<200000)
open('live.txt','w').write(live)
e=es[0]
print(e['name'],e.get('sub'))
for t in e['threads']:
    print('##',t['t'])
    for it in t['items']: print(' -',it)
