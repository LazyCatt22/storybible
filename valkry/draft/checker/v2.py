# -*- coding: utf-8 -*-
"""Valkry validator, extended for valkry/draft/02-grammar.md.

base.py is the checker printed in CORPUS.md Part Two, unaltered but for the
dictionary path. It still does the sound laws, the lexicon and the carved hand.
This file replaces its clause tests with a parser: a line passes only if a
complete parse exists.   validate(text, register)  register: talk duty spoken cant phrase carved
"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base

NEW   = {'ga','thu','le','khe','de','va','hu','lu','vhu'}
OLDP  = set("da do du ge go gu ha he ho ka ke kha kho khu ko la lo ma me mo mu na ne nu "
            "sa so su ta te tha tho to tu ve vha vo sho".split())
REL   = {'la','vha','su','me','khu','ge'}
TENSE = {'ve','na','sho'}
SUB   = {'go','lo','so','tho','khe','de'}
EVID  = {'ho','vo','ko'}
PRON  = {"ve'","du'",'to','sa','le'}
TIMEN = {'dorth','noth','helth','dekhnoth','kelth','nolth','nothskar','nothvad','venth','vonth',
         'korthnoth'}
ALWAYS= {'sketh','nusketh'}
MEAS  = {'gond','lekh','sulk','thulk','murth','kolth','relk','sarn'}
GEN   = {'vaeleth','shurneth'}
ORDER = {'ta':0,'mo':0,'kha':1,'ve':3,'na':3,'sho':3,'nu':4,'he':5,'do':5,'ga':6,'thu':7,'gu':8}
CRY   = {'va','hu','lu','vhu','thu','eth'}
BRV   = {'TOUCH','WEAR','MEND','WAKE','OWE','MISS','PLAY','WASH'}           # bracketed verbs
SHAPE = {'nolktark':'n','surktark':'n','skathdarn':'n','sulkdarn':'n','thokhdarn':'n',
         'suthokh':'v','susurk':'v'}                     # endings to confirm
UNIT  = {'en':1,'dav':2,'tesh':3,'vor':4,'kesh':5,'sav':6,'norr':7,'doth':8,'lan':9}

# ---------------------------------------------------------------- numbers
def below100(t):
    p = t.split('-')
    if len(p)==1: return UNIT.get(t) or (10 if t=='dekh' else None)
    if p==['dekh','dekh']: return 100
    if len(p)==2 and p[0]=='dekh' and p[1] in UNIT: return 10+UNIT[p[1]]
    if len(p)==2 and p[1]=='dekh' and UNIT.get(p[0],0)>1: return 10*UNIT[p[0]]
    if len(p)==3 and p[1]=='dekh' and UNIT.get(p[0],0)>1 and p[2] in UNIT:
        return 10*UNIT[p[0]]+UNIT[p[2]]
def number(toks):
    """[multiplier] dekhdekh+ [remainder].  Each dekhdekh multiplies by a hundred."""
    if len(toks)==1 and toks[0]!='dekhdekh': return below100(toks[0])
    i, mult = 0, 1
    if toks[0]!='dekhdekh':
        mult = below100(toks[0]); i = 1
        if mult is None or mult>=100: return None
    n = 0
    while i<len(toks) and toks[i]=='dekhdekh': n += 1; i += 1
    if not n: return None
    val = mult*100**n
    if i==len(toks): return val
    rest = number(toks[i:])
    return val+rest if rest and rest<100**n else None

# ---------------------------------------------------------------- tokens
TOK = re.compile(r"\[[A-Z ]+\]|[A-Za-z'-]+")
def toks(s): return [t for t in TOK.findall(s) if t.strip("-'")]
def classes(t):
    if t.startswith('['): return {'V','N'} if t[1:-1] in BRV else {'N'}
    w = t.lower()
    if w in SHAPE: return {'N','V'} if SHAPE[w]=='v' else {'N'}
    if w in GEN: return {'GEN'}
    if w in PRON: return {'PRON'}
    if w in OLDP|NEW: return {'P'}
    if below100(w) or w=='dekhdekh': return {'NUM'}
    pos,_ = base.lookup(t)
    if pos is None: return set()
    if pos=='name' or t in base.NAMES: return {'NAME','N'} if pos!='name' else {'NAME'}
    out = set()
    if 'n' in pos.split('/'): out.add('N')
    if 'v' in pos.split('/'): out |= {'V','N'}      # section 8: every verb names its result
    return out

def open_start(c):
    """phrases with no verb yet; then perhaps a particle waiting for its noun"""
    ends={0}; todo=[0]
    while todo:
        i=todo.pop()
        for f in (c.np,c.pp,c.timep):
            for j in f(i):
                if j not in ends: ends.add(j); todo.append(j)
    return ends | {e+1 for e in ends if e<c.n and c.w[e] in REL}

class Clause:
    def __init__(s, t, maxnp=2):
        s.t=t; s.w=[x if x.startswith('[') else x.lower() for x in t]
        s.c=[classes(x) for x in t]; s.n=len(t); s.maxnp=maxnp
    def nums(s,i):
        j=i
        while j<s.n and 'NUM' in s.c[j]:
            j+=1
            if number(s.w[i:j]): yield j
    def head(s,i):
        """a noun, a measured noun, a noun ranked by a numeral, rank + name"""
        if i<s.n and 'N' in s.c[i]:
            yield i+1
            if s.w[i] in MEAS and i+1<s.n and 'N' in s.c[i+1]: yield i+2
            for j in s.nums(i+1): yield j
            j=i+1
            while j<s.n and 'NAME' in s.c[j]: j+=1; yield j
    def qty(s,i):
        w=s.w
        if i>=s.n: return
        if w[i] in ('du','gu','tu','ma','mu'): yield i+1, w[i]!='du'
        if w[i] in ('gu','tu') and i+1<s.n and w[i+1]==w[i]: yield i+2, True
        if w[i]=='ke' and i+1<s.n and w[i+1]=='gu': yield i+2, True
        if w[i]=='ma':
            for j in s.nums(i+1): yield j, True
        for j in s.nums(i): yield j, True
    def np(s,i):
        seen=set()
        for j in s._np(i):
            if j not in seen: seen.add(j); yield j
    def _np(s,i):
        if i>=s.n: return
        if 'PRON' in s.c[i]: yield i+1
        if 'NAME' in s.c[i]:
            j=i+1; yield j
            while j<s.n and 'NAME' in s.c[j]: j+=1; yield j
        for j,_ in s.qty(i):
            if j<s.n and 'PRON' in s.c[j]: yield j+1
        starts=[i]
        if s.w[i]=='da':
            for j in s.np(i+1):
                starts.append(j)
                if ('PRON' in s.c[j-1] and j==i+2) or s.w[i+1]=='ke': yield j           # da ve', mine
        for a in starts:
            b=a+1 if a<s.n and 'GEN' in s.c[a] else a
            yield from s.head(b)
            dem=[b]
            if b<s.n and s.w[b] in ('ha','kho','ke'): dem.append(b+1)
            for d in dem:
                yield from s.head(d)
                for q,alone in s.qty(d):
                    if alone: yield q
                    yield from s.head(q)
    def timep(s,i):
        j=i
        while j<s.n and s.w[j] in TENSE and (j==i or s.w[j]==s.w[i]) and j-i<2: j+=1
        if j>i and j<s.n and s.w[j] in TIMEN: yield j+1
        if i<s.n and s.w[i] in ALWAYS: yield i+1
        for j in s.np(i):
            if any(w in TIMEN for w in s.w[i:j]) : yield j
    def pp(s,i):
        if i<s.n and s.w[i] in REL:
            if i+1<s.n and s.w[i+1] in ('ha','kho','ke'): yield i+2   # here, there, where
            yield from s.np(i+1)
            if i+1<s.n and s.w[i+1] in TENSE: yield from s.timep(i+1)    # la ve dorth
    def finals(s,i,order):
        r=s.w[i:]
        if len(r)==1 and r[0] in SUB: return True
        k=0
        if k<len(r) and (r[k] in EVID or (r[k]=='mo' and order)): k+=1
        if k<len(r) and r[k] in ('tha','ne'): k+=1
        if k<len(r) and r[k]=='ka': k+=1
        return k==len(r)
    def pred(s,i):
        """verb stack + one to three verbs, or stack + te + predicate"""
        j=i; stack=[]
        while j<s.n and s.w[j] in ORDER: stack.append(s.w[j]); j+=1
        gus=stack.count('gu')
        if gus and stack[-gus:]!=['gu']*gus or gus>2: pass
        else:
            def series(k,left):
                yield k
                if left:
                    m=k
                    while m<s.n and s.w[m] in ('nu','ga','thu','he'): m+=1
                    if m<s.n and 'V' in s.c[m]: yield from series(m+1,left-1)
            if j<s.n and 'V' in s.c[j]:
                for e in series(j+1,2): yield e,stack
        if j<s.n and s.w[j]=='te' and 'gu' not in stack:
            for e in s.np(j+1): yield e,stack
    def clause(s):
        def go(i,nps,path):
            for e,st in s.pred(i):
                if s.finals(e,'ta' in st):
                    yield path+[(' '.join(s.t[i:e]),'PRED')]+([(' '.join(s.t[e:]),'FIN')] if e<s.n else []), st
            for j in s.pp(i): yield from go(j,nps,path+[(' '.join(s.t[i:j]),'PP')])
            for j in s.timep(i): yield from go(j,nps,path+[(' '.join(s.t[i:j]),'TIME')])
            if nps<s.maxnp:
                for j in s.np(i): yield from go(j,nps+1,path+[(' '.join(s.t[i:j]),'NP')])
        yield from go(0,0,[])
    def fragment(s):
        """3: one phrase, a lean-back particle, or a cry"""
        w=s.w
        if s.n==1 and w[0] in CRY: return 'cry'
        if w in (['ka'],['ho'],['ko'],['tha'],['ne'],['khe'],['go'],['so'],['vo','ka'],['ho','ka'],
                 ['ko','ka'],['tha','ka'],['tho','ka'],['de','ka'],['tha','khe'],['ne','tha','ka'],
                 ['so','ka'],['ne','ka']): return 'lean'
        for j in [0]+list(s.np(0)):                       # short answer: I can, I can't
            if w[j:] in (['ga'],['nu','ga'],['ga','ka']): return 'phrase'
        i=1 if w[0]=='ne' and s.n>1 else 0
        for f in (s.np,s.pp,s.timep):
            for j in f(i):
                r=w[j:]
                if r in ([],['ka'],['tha'],['ne'],['ne','ka'],['tha','ka']): return 'phrase'
        return None

DUTY_OUT = {'ga':'can','khe':'but','de':'in order to','le':'the other one: name the man',
            'va':'a cry','hu':'a laugh','lu':'a soothing','vhu':'a cry'}
def units(text):
    out=[]
    for c in re.split(r'[,;:.!?—…]', text):
        t=toks(c); part=[]
        for k,x in enumerate(t):
            part.append(x)
            if x.lower() in SUB:
                if [y.lower() for y in t[k+1:]]==['ka']: continue          # tho ka, de ka
                if len(part)==1 and len(t)>1: part=['!STRANDED',x]        # khe needs its stop
                out.append(part); part=[]
        if part: out.append(part)
    return out

def validate(text, register='talk', show=False):
    f=[]
    for t in toks(text):
        if t.startswith('['): continue
        c=classes(t)
        if not c: f.append(f"L1 UNKNOWN: '{t}'")
        pos,reg=base.lookup(t)
        if pos and pos!='name': base.check_sound(t,pos,reg,f)
    if register=='carved': return base.validate(text,'carved')
    if register=='phrase': 
        for u in units(text):
            c=Clause(u)
            if not (c.fragment() or next(c.clause(),None)): f.append(f"PH: '{' '.join(u)}' is no phrase")
        return f
    us=units(text)
    for k,u in enumerate(us):
        sub=u[-1].lower()
        c=Clause(u, 3 if sub=='lo' else 2)
        p=next(c.clause(),None)
        fr=c.fragment()
        if p is None and sub=='lo':                    # a clause hung inside another (3.12)
            for e in sorted(open_start(c)):
                p=p or next(Clause(u[e:]).clause(),None) if 0<e<len(u) else p
        nxt=[x.lower() for x in us[k+1]] if k+1<len(us) else []
        if p is None and nxt in (['ne'],['ha','gond']) and len(u) in open_start(c): fr='broken off'
        if show: print('     ',p[0] if p else fr)
        if p is None:
            if register in ('talk','spoken') and fr: pass
            elif register in ('cant','duty') and (fr=='phrase' and (len(u)==1 or 'NAME' in c.c[-1]) or c.w in(['tha'],['ne'])): pass
            else: f.append(f"NO PARSE: '{' '.join(u)}'")
        else:
            st=[ORDER[x] for x in p[1]]
            core=[ORDER[x] for x in p[1] if x not in('thu',)]
            if core!=sorted(core): f.append(f"note: '{' '.join(p[1])}' is a scope reading (3.1), not an error")
        if register=='duty':
            for w in c.w:
                if w in DUTY_OUT: f.append(f"DUTY: '{w}' ({DUTY_OUT[w]}) is not said on duty")
            if 'su' in c.w and 'gu' in c.w[c.w.index('su'):]: f.append("DUTY: comparison is not said on duty")
            if p and p[0][-1][1]=='FIN' and set(p[0][-1][0].lower().split())&{'tha','ne','mo'}:
                f.append('DUTY: a stance particle is not said on duty')
            for a,b in zip(c.w,c.w[1:]+['.']):
                if a in('ha','kho') and (b=='.' or classes(b)=={'P'} or b in ORDER): f.append('DUTY: on duty the ground is named')
    return f
def bad(f): return [x for x in f if not x.startswith('note')]
