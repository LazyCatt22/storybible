import re,sys,os,v2,base
P=sys.argv[1]
md=open(P).read()
out=[]; say=lambda s='':out.append(s)
import os
# 1 attested + texts
s=open('/home/user/storybible/valkry/CORPUS.md').read()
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
    f=v2.bad(v2.validate(t,r)); ok+=not f
    if f: say(f'  FAIL {t} {f}')
say(f'2. CORPUS PART THREE, the fourteen texts: {ok} of {len(L)-31} lines pass')
say('3. FAULTS THE CHECKER MUST REFUSE')
neg=[("Du' vesh marth.",'verb in the middle'),("Du' vael.",'the stone form in the mouth'),("To vha drok.",'vha with no noun'),
("Ka to na drath?",'ka first'),("Du' dav du kar vesh.",'du with a numeral'),("Nhar ve vad ho so, du' vesh.",'evidential on a hanging clause'),
("Sa te.",'te with nothing after it'),("Sa vad ga.",'can after the verb'),("Khe du' ve vesh.",'but before its clause, no stop'),
("Sa ve vad ka ne.",'closing particles out of order'),("Sa ve vad ne ho.",'the same'),("Ve' ve sho dorth vad.",'two different tenses on a time noun'),
("Ve' ve mesh ve vad.",'tense before a noun that is not time')]
for t,w in neg:
    b=v2.bad(v2.validate(t)); say(f"  {'refused' if b else 'ACCEPTED, WRONG'}  {t}  ({w})")
for t in ["Ve' nu ga vesh.","Du' ve vesh khe, du' ve nu sevh.","Kend ve thokh tha.","Va!","La ha ta hend."]:
    b=v2.bad(v2.validate(t,'duty')); say(f"  {'refused on duty' if b else 'ACCEPTED ON DUTY, WRONG'}  {t}")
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
for m in re.finditer(r'^(## [^\n]+)$|^```vk( duty)?\n(.*?)^```',body,re.M|re.S):
    if m.group(1): cur=m.group(1)[3:]; continue
    reg='duty' if m.group(2) else 'talk'
    for g in m.group(3).strip().split('\n\n'):
        x=g.split('\n'); tot+=1
        t=re.sub(r'^(\d+|[A-Z]): ','',x[0])
        f=v2.validate(t,reg); b=v2.bad(f); notes+=[(t,z) for z in f if z.startswith('note')]
        a=len(v2.toks(t)); c=len(x[1].split())
        if '[' in x[1]: c=len(re.findall(r'\[[^\]]+\]|\S+',x[1]))
        if a!=c: gl+=1; say(f'  GLOSS {a} words, {c} glosses: {t}')
        if b: fail+=1; say(f'  FAIL [{reg}] {t}  {b}')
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
say('6. STACKS READ BY SCOPE (reported, not failed)')
for t,z in notes: say(f'  {t}  {z[6:]}')
say('7. ENDINGS TO CONFIRM, through the sound laws')
for w in v2.SHAPE: 
    r=base.check_word(w,'n' if v2.SHAPE[w]=='n' else 'v'); say(f"  {w}: {'clean' if not r else r}")
say(f"  dekhdekh: {'clean' if not base.check_word('dekhdekh','num') else base.check_word('dekhdekh','num')}")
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
print('\n'.join(out)); open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out.txt'),'w').write('\n'.join(out))
