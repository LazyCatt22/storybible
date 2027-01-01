# -*- coding: utf-8 -*-
"""Writes valkry/DICTIONARY.md from source/lexicon.json, with the derivations and notes of the first
dictionary moved to the new forms. Run app/lexicon.py first."""
import io,json,os,re,sys,collections
H=os.path.dirname(os.path.abspath(__file__)); V=os.path.join(H,'..'); R=lambda p:io.open(os.path.join(V,p),encoding='utf-8').read()
sys.path.insert(0,os.path.join(V,'source/checker')); import lexicon as K
L=json.loads(R('source/lexicon.json')); M=K.MOVES
mv=lambda s:re.sub(r'`[^`]+`',lambda m:re.sub(r"[A-Za-z'-]+",lambda w:M.get(w.group(0).lower(),w.group(0)),m.group(0)),s)
d=R('archive/v1/DICTIONARY.md'); body=d[d.index('## The words'):d.index('## Set phrases')]; OLD={}
for para in re.split(r'\n\n+',body):
    m=re.match(r'\*\*([^*]+)\*\* — \*([^*]+)\* (.+)$',' '.join(para.split('\n')))
    if not m: continue
    r=re.split(r'\s\*(?:High|Common|Sacred|Grammatical|Attested)[^*]*\*\s*',m[3],maxsplit=1)
    OLD[M.get(m[1],m[1])]=mv(r[1]).strip() if len(r)>1 else ''
# notes the new language has overtaken
OLD.update({'hanth':'`ke hanth` asks what.','-har':'Two old names, `Sevhar` and `Drevhar`, and a few everyday words worn the same way: `ganhar`, `skalhar`, `lonhar`.',
 'kho':'Before a noun. GRAMMAR 3.8.','larsh':'','drostend':'`drok` + `stend`, worn.','skalhar':'`skalth` + `khar`, worn. The walled kin, and the wall comes first.','lonhar':'`lonnul` + `khar`, worn. Kin made out of orphans.',
 'dremmol':'`dren` + `moln`, worn.','vakkar':'`vad` + `kar`, worn. The come-soldiers.','salkar':'`sald` + `kar`, worn. Said to a man\'s face once.','novhad':'`noth` + `vad`, worn. Night-coming.','krevend':'`krev` + `thend`, worn.',
 'dekkar':'`dekh` + `kar`, worn. The phrase `dekh kar` counts ten; the compound names the unit.','lekelsh':'`lekh` + `skelsh`, worn. Writing in this culture is cutting.','dansevh':'`dannom` + `sevh`, worn. To keep in the heart, and it is not said aloud.',
 'klorsh':'','klonth':'','terisk':'','hulsh':'','rivask':'','rethak':'','rinat':'','skarsh':'The body is a service record.','Nothkar':'Said noth-KAR, against noth-KHAR, the sailors (S5).','telik':'','ne':'GRAMMAR T5.','tha':'GRAMMAR T5.',
 'dorsh':'','tivast':'','dral':'','khu':'GRAMMAR 3.7, T2.5.','ga':'GRAMMAR T2.1.','gu':'Before a noun, many; before a verb or a state, much. GRAMMAR T2.','tu':'Before a noun, few; before a state, a little. GRAMMAR T2.',
 'hekh':'Of a thing set down on purpose the word is `lesik`; of people left on purpose, `hesh`.','hesh':'The gravest thing one person can do to another. Of shoes or a coat, `lesik`.','vol':'No word for a person\'s voice stands beside it. People say that they heard somebody speak.',
 'hekrend':'There is no word for victory.','nuvesh':'`nu-` + `vesh`. The flat accusation of cowardice, and the nearest thing to an apology: `Ve\' nuvesh.`'})
PEOPLE={'High':'','First':'First People','Second':'Second People','Third':'Third People'}
name=lambda e:re.sub(r'\.$','',e['m']).strip()
out=[]; letters=collections.OrderedDict()
key=lambda e:re.sub(r"[^a-z]",'',e['v'].lower())
for e in sorted(L,key=lambda e:(key(e),e['v'])):
    pos=e['pos'].replace('suffix','suf.').replace('prefix','pref.').replace('v., n.','n., v.')
    reg={'slang':'Slang','grammatical':'Grammatical'}.get(e['reg'],e['reg'].capitalize()); tag=', '.join(x for x in (reg,'attested' if e['att'] else '',PEOPLE.get(e['layer'],'') if e['reg'] not in('grammatical','high','sacred') else '') if x)
    tag=tag[:1].upper()+tag[1:]
    frm=(e.get('frm') or '').strip().rstrip('.'); note=(e.get('note') or '').strip(); old=OLD.get(e['v'],'')
    if old.startswith(('What ',)): old=''
    tail=' '.join(x for x in ((frm+'.') if frm else '',old,note) if x)
    s='**%s** — *%s* %s.%s%s'%(e['v'],pos,name(e),' *%s.*'%tag if tag else '',' '+tail if tail else '')
    ex=[(e['ex'],e['en'])] if e.get('ex') else []
    ex+=[(x['ex'],x['en']) for x in e.get('more') or []]
    for a,b in ex: s+='\n<br>· *%s* %s'%(a,b)
    letters.setdefault(key(e)[0].upper(),[]).append(s)
words='\n'.join('### %s\n\n%s\n'%(k,'\n\n'.join(v)) for k,v in letters.items())
# English first
idx=collections.defaultdict(list)
STOP={'a','an','the','to','of','some','any','said','one','it','very'}
SK={'part.','suf.','suffix','stem','pref.','prefix','gen.'}
for e in L:
    if e['pos'] in SK or e['v'][0]=='-': continue
    g=re.sub(r'`[^`]*`|\([^)]*\)','',e['m']); g=re.sub(r'As an? (?:verb|noun),','; ',g)
    for p in re.split(r'[;,.:—]',g)[:4]:
        w=p.strip().lower(); w=re.sub(r'^(?:(?:%s)\b\s*)+'%'|'.join(STOP),'',w).strip(' "\'')
        if w and len(w.split())<=4 and not re.match(r'^(or|and|as|in|with|for|by|not|never|which|who|when|where|what|that|his|her|so|especially|usually|often|also|kharvurn|marthar|vaeltharn)\b',w): idx[w].append(e['v']) if e['v'] not in idx[w] else 0
eng='\n'.join('- %s: %s'%(k,', '.join('**%s**'%v for v in vs)) for k,vs in sorted(idx.items(),key=lambda x:x[0]))
rest=d[d.index('## Set phrases'):]
def sub(t,*prs):
    for a,b in prs:
        assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
    return t
rest=re.sub(r'(?m)^\*\*([^*]+)\*\* —',lambda m:'**'+re.sub(r"[A-Za-z'-]+",lambda w:(lambda n:n.capitalize() if w.group(0)[0].isupper() else n)(M.get(w.group(0).lower(),w.group(0))),m[1])+'** —',rest)
rest=re.sub(r'(?m)^\*\*Nek\.\*\*','**Sterk.**',mv(rest)).replace('**Na helth.**','**Na stend.**').replace('**Gan dralk.**','**Gan krosh.**')
rest=sub(rest,('the\nmodel for every joining in the language.','the\nmodel for the liturgy and the oath.'),('**Ordren!** — *Attested.* A bare noun thrown at a person. Naming, not predication.','**Ordren!** — *Attested.* A bare noun thrown at a person. Naming, not predication.'),
 ('`ta`, because the man saying it is answerable for the fitting; and it sits\nagainst the verb it governs, after the object, as 3.10 has it.','`ta`, because the man saying it is answerable for the fitting.'),
 ("There is no word for victory. What the language has is `thar`, the ground held, and `hekh`, the\nlosing.","There is no word for victory. `hekrend` is for games, bets and arguments and is never said of a war. What the\nlanguage has is `thar`, the ground held, and `hekh`, the losing.\n\nThere is no innocent word for a person's voice, and none for singing. `vol` is the enemy's weapon."))
rest=re.sub(r'GRAMMAR 4\.','GRAMMAR 5.',rest)
n=len(L); head='''# Valkry — Dictionary

Every word in the language: %s of them. A word is Valkry when it is here. Beside this file:
**GRAMMAR.md** for sound, word-building and how people talk, **CORPUS.md** for the sayings and the scenes.

## How to read an entry

> **form** — *part of speech* meaning. *Register, and the people it came from.* What it is made of, and when to use
> it. Then a sentence with the word in it.

**Register.** *High* is inherited from the old tongue; only high words may take `-eth` and `-y`. *Common* came in
with an absorbed people and never changes shape. *Sacred* is the Temple's. *Grammatical* is the particles. *Slang* is
what it says. *Attested* means the word is recorded in the bible.

**First, Second and Third People** are working labels for the three absorbed peoples whose words these are
(GRAMMAR 1.6). Who they were has not been set down.

**Order is alphabetical** by the letters as written, ignoring hyphens and the apostrophe, so `kh` files under K, `th`
under T, `sh` under S. A phrase files under its first word.

**To find a word from English,** go to the last section.

## The family

Aunts and uncles have different names on the two sides.

| | mother's side | father's side |
|---|---|---|
| sister | %s | %s |
| brother | %s | %s |

---

## The words

'''
f=lambda *ws:', '.join('`%s`'%w for w in ws)
au=[e['v'] for e in L if re.search(r"(mother|father)'s (sister|brother)",e['m'])]; print('aunts and uncles:',[(v,next(e['m'] for e in L if e['v']==v)) for v in au])
S={('mother','sister'):'sadommun',('father','sister'):'thasovvon',('mother','brother'):'mosovvon',('father','brother'):'kothaddal'}
for v in S.values(): assert any(e['v']==v for e in L),v
head=head%(format(n,','),f(S['mother','sister']),f(S['father','sister']),f(S['mother','brother']),f(S['father','brother']))
t=head+words+'\n---\n\n'+rest.rstrip()+'\n\n---\n\n## From English\n\nThe English word or phrase, then the Valkry. Look the Valkry up above before using it: the entry says who\nsays it and when.\n\n'+eng+'\n'
io.open(os.path.join(V,'DICTIONARY.md'),'w',encoding='utf-8').write(t); print(n,'entries;',len(idx),'English heads;',len(t)//1024,'KB')
