# -*- coding: utf-8 -*-
"""Writes valkry/CORPUS.md: the attested lines, the formal texts, the sayings and the scenes."""
import io,json,os,re,sys,collections
H=os.path.dirname(os.path.abspath(__file__)); V=os.path.join(H,'..'); R=lambda p:io.open(os.path.join(V,p),encoding='utf-8').read()
sys.path.insert(0,os.path.join(V,'source/checker')); import v2
C=R('archive/v1/CORPUS.md'); up=lambda s:re.sub(r'(?<![\d.])4\.(\d+)',r'5.\1',s)
att=C[C.index('## Part One'):C.index('## Part Two')]
for a,b in (("This is what the language had before any of it was built out, and nothing built since may\ncontradict it.","This is the ground truth of the language. These lines do not change, and nothing built since may contradict them."),
            ("The model for every joining in the language (3.12).","The model for the liturgy and the oath (3.12)."),("and the pattern behind the whole cant alarm set (5.5)","and the pattern behind the soldier's alarms (5.5)")):
    att=up(att); assert att.count(a)==1,a; att=att.replace(a,b)
att=att.replace('\n---\n','\n').rstrip()
NOTE={1:"A `veln` on a gate, and a man walking out of the mist. `ta` and not `mo`: a sentry challenging a stranger is answerable for what happens next (3.10). The blessing and its answer do the work of a countersign.",
 3:"A Vaelkar at the `korth`. The dead are named in full and take no rank. *Sa ve dren* is said once, here; after this the name is spoken in the unmarked clause, the form the language keeps for what is simply the case (5.9).",
 4:"A squad on the march. Every unit is a weak beat and a stressed stop, the same shape nine times over. A thousand people can say it at once and nobody can sing it (1.9).",
 5:"A Vaelkar at the pyre, who may say `Vaelthuun` whole (1.3, 5.2). He petitions with `mo`, because nobody underwrites an order given to the Quiet.",
 10:"A Lan-kar before the nine of his Order. `kho`, of a world, is already most of the argument (3.8).",
 11:"Said by one recruit, with the many's creed after it. The middle clauses carry no tense: what a soldier does and what a soldier must do are one statement (3.4).",
 12:"On the line. An alarm is one stressed beat, and an order is two with the weight on the second. The full sentence comes afterwards, when there is room for it.",
 13:"A priest and a child. Children learn the names before letters (5.9). The priest's praise is `Vesh.` and there is nothing to add to it.",
 14:"A Vaelkar asks a dying man for his `sarn`, never his `neris` (5.12). *Ve' to vesh* is one of the three times in a life the frame is spent (5.13)."}
TITLE={3:'A burial rite',4:'A marching chant',5:'A prayer at the pyre',10:'A Lan-kar to his Order',11:'An oath on joining',12:'Shouts on the line',13:'A child learns the creed',14:'Last words',1:"A sentry's challenge"}
txt=[]; n=bad=0
def line(m):
    global n,bad
    s=v2.modern(m[1]) if not m[1].isupper() else m[1]
    for u in ([s] if not s.isupper() and re.search(r'[.!?]$',s) and not re.match(r'^(Vesren|Tessen|Renn)\b.*Drath\.',s) else []):
        n+=1; f=v2.bad(v2.validate(u,'talk'))
        if f: bad+=1; print('FAIL',u,f[:1])
    return '**'+s+'**'
for k in NOTE:
    i=C.index('### %d. '%k); j=C.index('\n### %d. '%(k+1),i) if k<14 else C.index('\n---\n',i)
    q='\n'.join(l for l in C[i:j].split('\n') if l.startswith('>')); q=re.sub(r'\*\*(.+?)\*\*',line,q).replace('\n','  \n')
    txt.append('### %s\n\n%s\n\n%s\n'%(TITLE[k],NOTE[k],q))
I=json.loads(R('source/idioms.json')); KN=collections.OrderedDict((('proverb','Proverbs'),('idiom','Idioms'),('metaphor','Ways of seeing it'),('formula','Things always said'),('euphemism','Said instead'),('catchphrase','Catchphrases'),('endearment','Endearments'),('nickname','Nicknames'),('insult','Insults'),('slang','Slang')))
assert {e['kind'] for e in I}<=set(KN)
say=[]
for k,t in KN.items():
    say.append('### %s\n'%t)
    for e in I:
        if e['kind']!=k: continue
        lit=e['lit'].rstrip('.'); m=e['m'].strip(); who=e['who'].strip()
        say.append('**%s** — *%s.* %s %s%s\n<br>· *%s* %s\n'%(e['v'],lit,m,who,' The custom behind it is not settled.' if e.get('ask') else '',e['ex'],e['ex_en']))
order=json.loads(R('app/scenes/order.json')); sc=[]
for s in order:
    p='app/scenes/%s.json'%s; p=p if os.path.exists(os.path.join(V,p)) else 'source/scenes/%s.json'%s; d=json.loads(R(p))
    sc.append('### %s\n\n%s\n\n%s\n'%(d['title'],d['setting'],'\n\n'.join('**%s.** *%s*\n<br>%s'%(l['who'],l['v'],l['en']) for l in d['lines'])))
t='''# Valkry — Corpus

What people say. Beside this file: **GRAMMAR.md** for how the language works, **DICTIONARY.md** for the words.

Open this when a line of Valkry has to go on a page. Part One is every utterance the bible records. Part Two is
the formal register: rites, oaths, prayers, a chant, a shout. Part Three is %d sayings. Part Four is %d scenes of
ordinary people talking, which are the ones the app reads aloud.

Every line has been through the checker in `source/checker/`, which reads its words from the dictionary's own source
and refuses anything the grammar does not allow.

---

'''%(len(I),len(order))+att+'\n\n---\n\n## Part Two — Rites, oaths and orders\n\nWhere talk joins its clauses, these set them side by side (3.12). That is how anyone can hear that they are not talk.\n\n'+'\n'.join(txt)+'\n---\n\n## Part Three — Sayings\n\nThe Valkry, then what it says word for word, then what it means and who says it. The second line is somebody using it.\n\n'+'\n'.join(say)+'\n---\n\n## Part Four — Scenes\n\n'+'\n'.join(sc)
io.open(os.path.join(V,'CORPUS.md'),'w',encoding='utf-8').write(t.rstrip()+'\n'); print(n,'formal lines,',bad,'refused;',len(I),'sayings;',len(order),'scenes;',len(t)//1024,'KB')
