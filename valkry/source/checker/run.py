# -*- coding: utf-8 -*-
"""python3 run.py [file.md]   runs every test and every example in the grammar draft"""
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import v2,base,lexicon,rules
P=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'..','02-grammar.md')
md=open(P).read()
out=[]; say=lambda s='':out.append(s)
# 1 attested + texts
s=open('/home/user/storybible/valkry/archive/v1/CORPUS.md').read()
sec=s[s.index('PART ONE — THE ATTESTED CORPUS'):s.index('TOTAL: 130 pass')]
L=re.findall(r'PASS  \[(\w+) *\] (.+?)(?:   <- .*)?$',sec,re.M)
say('1. CORPUS PART ONE, every attested line')
ok=0
for r,t in L[:31]:
    f=v2.bad(v2.validate(t,r)); g=base.validate(t,r); g=[x for x in g if 'not an error' not in x]
    ok+=not f and not g; say(f"  {'PASS' if not f else 'FAIL'}  {t}"+(' '+str(f+g) if f or g else ''))
say(f'  attested: {ok} of 31 pass, in the old checker and the new')
ok=0
for r,t in L[31:]:
    t=v2.modern(t) if r!='carved' else t
    f=v2.bad(v2.validate(t,r)); ok+=not f
    if f: say(f'  FAIL {t} {f}')
say(f'2. CORPUS PART THREE, the fourteen texts, moved to the new words: {ok} of {len(L)-31} lines pass')
say('3. FAULTS THE CHECKER MUST REFUSE')
neg=[("Du' vesh marth.",'verb in the middle'),("Du' vael.",'the stone form in the mouth'),("To vha drok.",'vha with no noun'),
("Ka to na drath?",'ka first'),("Du' dav du kar vesh.",'du with a numeral'),("Nhar ve vad ho so, du' vesh.",'evidential on a hanging clause'),
("Sa te.",'te with nothing after it'),("Sa vad ga.",'can after the verb'),("Khe du' ve vesh.",'but before its clause, no stop'),("Du' ve vesh ho se, du' ve sevh.",'evidential before and'),("Du' ve vesh se du'.",'and with half a clause after it'),
("Sa ve vad ka ne.",'closing particles out of order'),("Sa ve vad ne ho.",'the same'),("Ve' ve sho dorth vad.",'two different tenses on a time noun'),
("Ve' ve sarisk ve vad.",'tense before a noun that is not time')]
for t,w in neg:
    b=v2.bad(v2.validate(t)); say(f"  {'refused' if b else 'ACCEPTED, WRONG'}  {t}  ({w})")
# numbers
say('4. NUMBERS IN 8.1')
t8=md[md.index('### 8.1'):md.index('**A number may stand alone**')]
n=0;k=0
for a,b in re.findall(r'^\| `([^`]+)` \| ([\d,]+) \|$',t8,re.M):
    n+=1; v=v2.number(a.split()); k+= v==int(b.replace(',',''))
    if v!=int(b.replace(',','')): say(f'  FAIL {a} = {v}, not {b}')
say(f'  {k} of {n} have the value given')
# examples
say('5. EVERY EXAMPLE IN THIS FILE')
body=md
tot=fail=lines=gl=0; notes=[]; cur=None; per={}; br=0
pos=0
for m in re.finditer(r'^(## [^\n]+)$|^```vk\n(.*?)^```',body,re.M|re.S):
    if m.group(1): cur=m.group(1)[3:]; continue
    for g in m.group(2).strip().split('\n\n'):
        x=g.split('\n'); tot+=1
        t=re.sub(r'^(\d+|[A-Z]): ','',x[0])
        f=v2.validate(t); b=v2.bad(f); notes+=[(t,z) for z in f if z.startswith('note')]
        a=len(v2.toks(t)); c=len(x[1].split())
        if '[' in x[1]: c=len(re.findall(r'\[[^\]]+\]|\S+',x[1]))
        if a!=c: gl+=1; say(f'  GLOSS {a} words, {c} glosses: {t}')
        if b: fail+=1; say(f'  FAIL {t}  {b}')
        br+= '[' in t
        per.setdefault(cur,[0,0]); per[cur][0]+=1; per[cur][1]+=not b
for k_,(a,b) in per.items(): say(f'  {k_}: {b} of {a}')
say(f'  examples: {tot-fail} of {tot} pass; {br} of them hold a word in brackets; gloss mismatches: {gl}')
# inline
prose=re.sub(r'```.*?```','',body,flags=re.S)
inl=[x for x in re.findall(r"`([^`\n]+)`",prose) if re.match(r"\*?[A-Z].*[.?!]$",x)]
inl+=[x for x in re.findall(r"(?<!\*)\*([A-Z][^*\n]+[.?!])\*",prose) if all(v2.classes(t) for t in v2.toks(x))]
bad=0
for t in inl:
    star=t.startswith('*'); b=v2.bad(v2.validate(t.strip('*')))
    if bool(b)!=star: bad+=1; say(f'  FAIL inline {t} {b}')
say(f'  lines quoted in text and tables: {len(inl)-bad} of {len(inl)} behave as stated')
say('6. REPORTED, NOT FAILED')
for t,z in notes: say(f'  {t}  {z[6:]}')
for t in [x for x in inl if any('HEAVY' in z for z in v2.validate(x))]: say(f'  {t}  '+'; '.join(z[6:] for z in v2.validate(t) if 'HEAVY' in z)+', given in 7.7 as the way not to do it')
say('7. ENDINGS TO CONFIRM, through the sound laws')
for w in v2.SHAPE: say(f"  {w}: {'legal' if rules.legal_root(w)[1] or rules.legal_built(w) else 'NOT LEGAL'}, heard as {rules.layer(w)}{', MISREAD '+str(rules.misread(w)) if rules.misread(w) else ''}")
say(f'   words known to the checker: {len(lexicon.LEX)}; of them from words/: {len(lexicon.NEWWORDS)}; entries there it could not read: {len(lexicon.ODD)}')
say('8. HOW STRICT IT IS')
import random; random.seed(1)
two=0
for r_,t in L[:31]:
    if r_=='spoken':
        for u in v2.units(t): two+= len({str(p) for p,_ in v2.Clause(u).clause()})!=1
say(f'  attested sentences that have gained a second clause reading: {two}')
a=b=0
for m in re.finditer(r'^```vk\n(.*?)^```',md,re.M|re.S):
    for g in m.group(1).strip().split('\n\n'):
        for u in v2.units(re.sub(r'^(\d+|[A-Z]): ','',g.split('\n')[0])):
            if len(u)<4: continue
            for _ in range(20):
                x=u[:]; random.shuffle(x)
                if x!=u: a+=1; b+=bool(v2.bad(v2.validate(' '.join(x))))
say(f'  clauses of four words or more, shuffled at random: {b} of {a} refused ({100*b//a} per cent)')
say('9. LENGTH')
def count(block): return len(v2.toks(' '.join(re.sub(r'^(\d+|[A-Z]): ','',g.split('\n')[0]) for g in block.strip().split('\n\n'))))
def part(a,b):
    s=md[md.index(a):]; s=s[:s.index(b,5)]
    return re.findall(r'^```vk\n(.*?)^```',s,re.M|re.S)
one=[count(g) for b in part('### 7.5','\n### ') for g in b.strip().split('\n\n')]
say(f'  7.5: {sum(10<=n<=20 for n in one)} of {len(one)} examples run from ten to twenty words')
say(f"  7.6: full turns of {' and '.join(str(count(b)) for b in part('### 7.6',chr(10)+'### '))} words")
for a,b,name in (('### 11.2','\n### ','11.2, the door'),('### 11.3','\n### ','11.3, the senator'),('### 11.4','\n---','11.4, the gate')):
    t=[count(g) for x in part(a,b) for g in x.strip().split('\n\n')]
    say(f'  {name}: {len(t)} turns or sentences, average {sum(t)/len(t):.1f} words, longest {max(t)}')
print('\n'.join(out))
