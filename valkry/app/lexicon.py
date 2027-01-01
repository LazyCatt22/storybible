"""Builds valkry/source/lexicon.json: every word of the new Valkry in one list.
Sources, later ones winning: the old dictionary with its words moved to their new forms, the samples
and built words in 01-sound.md, the new particles in 02-grammar.md, and the five word files."""
import re,json,io,glob,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); rd=lambda p:io.open(os.path.join(R,p),encoding='utf-8').read()
sys.path.insert(0,os.path.join(R,'source/checker/sound')); import rules
snd=rd('source/01-sound.md'); new={}
for a,b in (('### 6.3','**Kept, 29'),('### 6.4','### 6.5')):
    for line in snd[snd.index(a):snd.index(b)].splitlines():
        c=[x.strip() for x in line.strip('|').split('|')]
        for k in range(0,len(c)-2,3):
            if c[k].startswith('`') and c[k+1].startswith('`'): new[c[k].strip('`')]=(c[k+1].strip('`'),c[k+2])
lex={}
def add(v,pos,m,reg='common',att=False,src='',**x):
    lex[v]=dict(v=v,pos=pos,m=m.strip(),reg=reg,att=att,src=src,layer=('' if pos.startswith(('part','pron','num','suf','pre','stem')) else rules.layer(v) or ''),**x)
d=rd('archive/v1/DICTIONARY.md'); body=d[d.index('## The words'):d.index('## Set phrases')]
for v,pos,rest in re.findall(r'^\*\*([^*]+)\*\* — \*([^*]+)\* (.+)$',body,re.M):
    att='Attested' in rest; reg=next((r.lower() for r in ('Sacred','High','Common','Grammatical') if re.search(r'\*[^*]*\b'+r,rest)),'')
    m=re.split(r'\s\*(?:High|Common|Sacred|Grammatical|Attested)',rest)[0].rstrip()
    if v in new:
        nv,nm=new[v]; add(nv,pos,m if len(m)<140 else nm,reg,att,'dictionary',was=v)
    else: add(v,pos,m,reg,att,'dictionary')
# sample tables and the worn, doublet and fossil tables: | `form` mark | meaning | ...
for a,b in (('### 3.1','### 3.4'),('### 5.1','### 5.2'),('### 5.4','## 6.')):
    for line in snd[snd.index(a):snd.index(b)].splitlines():
        c=[x.strip() for x in line.strip('|').split('|')]
        for k in range(0,len(c)-1):
            g=re.match(r"^`([A-Za-z'-]+)`\s*[*†\\]*\s*$",c[k])
            if g and g.group(1) not in lex and g.group(1).lower() not in lex and k%2==0:
                m=c[k+1]; add(g.group(1),'v.' if re.match(r'^to ',m) else 'n.',m,src='sound draft')
for v,m in (('kuln','a hearth'),('kullum','a kitchen'),('tovvan','a companion'),('loskalth','a dam'),('motrelsh','an engine'),('selikast','a contract'),
            ('salidak','a bargain'),('rilithat','an insult that wants an answer'),('summorm','warmth, warm'),('rinisk','a needle'),('resinak','a rumour')):
    add(v,'n.',m,src='sound draft')
for v,m in (('dekken','eleven'),('deddav','twelve'),('dettesh','thirteen'),('davvekh','twenty'),('deddekh','a hundred')): add(v,'num.',m,src='sound draft')
for v,m in (('ga','can; do ga: be allowed; he ga: let; kha ga: might'),('thu','again; still'),('le','the other one: he, she, it, when sa is somebody else'),
            ('khe','although, but; closes the clause being granted'),('de','in order to, so that; closes the aim, which comes first'),('se','and; closes a clause when more is coming'),
            ('vhe','or; stands between two nouns, or closes the first of two clauses'),('va','a cry of pain'),('vhu','a cry of disgust'),('hu','laughter, said twice or more'),('lu','soothing, said twice or more')): add(v,'part.',m,'grammatical',src='grammar draft')
# definitions the grammar has overtaken; DICTIONARY.md takes these when the draft becomes permanent
for v,m in json.loads('{"dur": "there is; to stand in the world. Negated with `nu`: `Hanth nu dur.` — there is nothing.", "sterk": "to refuse; to deny. `Sterk.` is the flat refusal a man gives an order he will not carry.", "khu": "beside, together with; of people and of things. Between two nouns, and. With `te` and no `gu`, the same as.", "kho": "that; out there. Plain of things and places. Of a person, or of a world under the banner, an insult.", "tu": "few; a little.", "sketh": "always, for ever; the strong word, where `silanak` is every time", "dalk": "to make, to build; and, of an act, to do"}').items(): lex[v]['m']=m
lex['nuvesh'].update(pos='n., v.',m='the failure to stand; the accusation that a man did not. As a verb, not to have stood.')
for v,m in (('-rel','the tool for it: `skelsh` cut, `skelshrel` a knife'),('-tark','the ground where it goes on: `kelist` trade, `kelistark` a market')): add(v,'suffix',m,src='grammar draft')
add('su-','prefix','takes an act back: `glonsh` shut, `suglonsh` unfasten',src='grammar draft')
bad=[]
for e in json.loads(rd('source/words-merged.json'))+json.loads(rd('source/words-extra.json')):
    if e['v'] in lex: bad.append(e['v']); continue
    add(e['v'],e['pos'],e['m'],e.get('reg','common'),src=e['file'],ex=e.get('ex',''),en=e.get('en',''),gl=e.get('gl',''),frm=e.get('from',''),note=e.get('note',''),more=e.get('more',[]))
if __name__=='__main__':
    missing=[n for n,_ in new.values() if n not in lex]
    io.open(os.path.join(R,'source/lexicon.json'),'w',encoding='utf-8').write(json.dumps(sorted(lex.values(),key=lambda e:e['v'].lower()),ensure_ascii=False,indent=0)+'\n')
    from collections import Counter
    print(len(lex),'words',Counter(e['src'] for e in lex.values())); print('reshaped but not found:',missing,'| clashes:',bad[:10])
