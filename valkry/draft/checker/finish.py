# -*- coding: utf-8 -*-
"""Run once, after merge.py and the corrections in fixes.json. It edits the lists in place.
From here words-merged.json is the source: running merge.py again would undo both."""
import json,re,io,os,glob
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'..'); A=os.path.join(D,'../app/scenes')
P=lambda *x:os.path.join(D,*x); J=lambda p:json.load(io.open(p,encoding='utf-8'))
def S(p,o,ind=0): io.open(p,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=ind)+'\n')
W=J(P('words-merged.json')); X=J(P('words-extra.json')); I=J(P('idioms.json'))
SC={p:J(p) for p in glob.glob(P('scenes','*.json'))+glob.glob(os.path.join(A,'*.json'))}
def sub(s,a,b):
    return re.sub(r"(?<![A-Za-z'-])%s(?![A-Za-z'-])"%re.escape(a),lambda m:b[0].upper()+b[1:] if m.group(0)[0].isupper() else b,s,flags=re.I)
def allwords(a,b,skip=()):
    for e in W+X:
        if e['v'] in skip: continue
        for o in [e]+e.get('more',[]): o['ex']=sub(o['ex'],a,b)
    for i,e in enumerate(I):
        if ('idiom',i) in skip: continue
        e['v']=sub(e['v'],a,b); e['ex']=sub(e['ex'],a,b)
    for d in SC.values():
        if isinstance(d,dict) and d['id'] not in skip:
            for l in d['lines']:
                l['v']=sub(l['v'],a,b)
                for p in l.get('parts',[]): p['v']=sub(p['v'],a,b)
# 1 one word where two were missed
for a,b in dict(lasummom='honnurm',tikirisk='rikist',lunnulm='dolumman',stendgath='kastend',kathuvvan='sutogrorsh',tavvun='tavilat',vaddon='salumman',nalkdoval='naldovval',kethikist='hikithik').items():
    k=next(e for e in W if e['v']==b); o=next(e for e in W if e['v']==a)
    k.setdefault('more',[]).append({x:o[x] for x in('ex','gl','en')}); k['more']+=o.get('more',[])
    have=re.split(r'[,/ ]+',k['pos']); k['pos']=', '.join(dict.fromkeys(have+re.split(r'[,/ ]+',o['pos'])))
    W.remove(o); allwords(a,b)
# 2 a plain word for leaving things, so that hesh keeps its weight
allwords('hesh','lesik',skip={'nuthelisk','ships','door'})
# 3 words that were missing
def add(v,pos,m,ex,gl,en,note='',reg='common'): X.append(dict(v=v,pos=pos,m=m,layer='',reg=reg,**{'from':''},note=note,ex=ex,gl=gl,en=en,file='extra'))
add('nallarm','n.','a woman',"En nallarm la krend na vesh se, da to neris krev.","one woman at door NOW stand AND of you name know","There's a woman at the door, and she knows your name.")
add('toddurm','n.','a man, a grown man',"Ha toddurm ma grelth la ha nold se, mu hanth vidat.","this man all day at here sit AND none thing buy","That man sits here every day and never buys a thing.",'`kar` is a soldier, or anyone; `toddurm` is a man as against a woman or a boy.')
add('thalisis','v., n.','to flow; a flow',"Vallon thu na thalisis khe, sa te vurn se, ve' sa nu lonnom mollan.","water AGAIN NOW flow BUT it COP dark AND I it NEG want drink","The water's still running, but it's dark, and I don't want to drink it.")
add('glard','v., n.','to freeze; frozen',"Noth te gu glersh se, dugrald na ve glard, du' vallon nu ga gath.","night COP much cold AND well NOW PAST freeze we water NEG CAN take","It was so cold in the night that the well's frozen, and we can't get any water.")
add('hivisk','v., n.','to blow, of wind or a breath; a puff',"Luggorm te haddurm go, sa mev ta hivisk, tullam.","stew COP heat BECAUSE it before ORDER blow child","The stew's hot, so blow on it first, child.")
add('lesik','v.','to leave a thing or a place behind; to let go of it',"Ha gokrend la krend ta lesik se, vad se, mollan.","this load at door ORDER leave AND come AND drink","Leave that load by the door, and come in and have a drink.",'`hesh` is to abandon, and no one says it of shoes.')
# 4 borrowed names: Maren is a planet, Othen and Reskar are families
for a,b in (('Maren','Renth'),('Othen','Sarth'),('Reskar','Olvar')):
    for e in I:
        for k,v in e.items():
            if isinstance(v,str): e[k]=re.sub(r'\b%s'%a,b,v)
    for p in (P('02-grammar.md'),P('03-usage.md')):
        t=io.open(p,encoding='utf-8').read(); io.open(p,'w',encoding='utf-8').write(re.sub(r'\b%s'%a,b,t))
# 5 definitions
for v,m in dict(hekrend='to win a game, a bet or an argument; to get the better of someone. Never said of a war',skork='a lock, or a bolt that locks').items():
    next(e for e in W if e['v']==v)['m']=m
# 6 the old man's eyes have gone; the schools teach everyone to read
L=next(d for d in SC.values() if isinstance(d,dict) and d['id']=='letter')
L['setting']="A street corner on a bright morning. An old man whose eyes have failed has brought a letter to a young clerk who reads for a coin."
L['partner']['brief']=L['partner']['brief'].replace('An old roofer who never learned to read,','An old roofer whose eyes have failed,')
def line(i,a,b,en=None):
    l=L['lines'][i]; assert a in l['v'],(i,l['v']); l['v']=l['v'].replace(a,b)
    for p in l['parts']: p['v']=p['v'].replace(a,b)
    if en: l['en']=en
i=next(k for k,l in enumerate(L['lines']) if "Ve' kalisk nu krev khe" in l['v'])
line(i,"Ve' kalisk nu krev khe, ve' nallom krev.","Ve' nu thu ga kalisk khe, ve' ga nallom.",L['lines'][i]['en'].replace("I don't know how to read, but I know how to listen.","I can't read any more, but I can hear."))
for p,d in SC.items(): S(p,d,1)
S(P('words-merged.json'),W); S(P('words-extra.json'),X); S(P('idioms.json'),I); print(len(W),len(X),len(I))
