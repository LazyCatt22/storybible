"""Builds the Valkry page (valkry-app.html) from template.html, the scenes, the art, the rules for
the speaking partner and valkry/source/lexicon.json. Run lexicon.py first. Usage: python3 build.py"""
import io,json,os,re,glob
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda p:io.open(os.path.join(H,p),encoding='utf-8').read()
js=lambda o:json.dumps(o,ensure_ascii=False).replace('<','\\u003c')
lex=json.loads(rd('../source/lexicon.json'))
def short(m):
    m=re.split(r'(?<=[.;]) (?=[A-Z`])',m)[0].replace('`',''); return m.rstrip('. ')[:110]
words=[[e['v'],short(e['m'])] for e in lex if not e['v'].startswith('-') and not e['v'].endswith('-')]
names=['Belven','Halix','Halven','Kavren','Maad','Maren','Nomai','Osari','Ossarai','Ossarai-Vhen','Othen','Renn','Renth','Reskar','Sarth','Soren-en','Tessen','Therrad','Theven','Vesari','Vesren','Yomadden','Maugrath','Olethan','Drath']
order=json.loads(rd('scenes/order.json')); scenes=[json.loads(rd('scenes/%s.json'%s if os.path.exists(os.path.join(H,'scenes/%s.json'%s)) else '../source/scenes/%s.json'%s)) for s in order]
PLACE={'letter':'market','fourth-stair':'dawn'}          # the painted setting, where the time of day calls for another
for s in scenes: s['place']=PLACE.get(s['id'],s['place'])
t=rd('template.html')
for k,v in (('SCENES',scenes),('WORDS',words),('NAMES',names),('ART',{p:rd('art/%s.svg'%p) for p in sorted({s['place'] for s in scenes})}),('RULES',rd('partner.md'))):
    t,n=re.subn(r'/\*%s\*/(\[\]|\{\}|"")'%k,lambda m:js(v),t); assert n==1,k
out=os.path.join(H,'../../valkry-app.html'); io.open(out,'w',encoding='utf-8').write(t); print('built',len(t)//1024,'KB;',len(words),'words;',[s['id'] for s in scenes])
