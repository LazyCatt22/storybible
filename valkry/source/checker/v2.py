# -*- coding: utf-8 -*-
"""Valkry checker for valkry/source/02-grammar.md.

A line passes only if a complete parse of every clause exists.

    validate(text)                 ordinary speech, any speaker
    validate(text, 'phrase')       a citation form
    validate(text, 'cant')         a bare noun thrown out, as the old checker used it
    validate(text, 'carved')       stone; handed to base.py

Words come from lexicon.py, word shapes from sound/rules.py. base.py is the checker printed in
CORPUS.md and is kept for the carved hand and for testing the attested lines against the old rules.
"""
import re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, 'sound')]
import base, lexicon, rules
for _n in ('Renth','Sarth','Olvar','Devansh','Cindrel'): base.NAMES.add(_n) if isinstance(base.NAMES,set) else base.NAMES.append(_n)
base.NAMES_LC={x.lower() for x in base.NAMES}
FULL_TENSE={(),('ve',),('na',),('sho',),('na','ve'),('ve','na'),('na','sho'),('ve','sho'),('sho','ve'),('ve','na','ve'),('sho','na'),('sho','na','ve')}

NEW   = {'ga','thu','le','khe','de','se','vhe','va','hu','lu','vhu'}
OLDP  = set("da do du ge go gu ha he ho ka ke kha kho khu ko la lo ma me mo mu na ne nu "
            "sa so su ta te tha tho to tu ve vha vo sho".split())
REL   = {'la','vha','su','me','khu','ge'}
TENSE = {'ve','na','sho'}
SUB   = {'go','lo','so','tho','khe','de','se','vhe'}
EVID  = {'ho','vo','ko'}
PRON  = {"ve'","du'",'to','sa','le'}
TIMEN = {'grelth','noth','stend','dekhnoth','tunnorm','thern','nothskar','novhad','mev','sul',
         'korthnoth','khem','olknoth','denirask','nikisit','arinak'}
ALWAYS= {'sketh','nusketh','silanak','nusilanak','mevlast','rathest'}
MEAS  = {'hanth','lekh','mollan','dovval','gummal','stulth','terisk','sarn'}
GEN   = {'vaeleth','shurneth'}
ORDER = {'ta':0,'mo':0,'kha':1,'ve':3,'na':3,'sho':3,'nu':4,'he':5,'do':5,'ga':6,'thu':7,'gu':8}
CRY   = {'va','hu','lu','vhu','thu','eth'}
BRV   = {'TOUCH','WEAR','MEND','WAKE','OWE','MISS','PLAY','WASH'}           # bracketed verbs
SHAPE = {'kelistark':'n','sommultark':'n','krelklekh':'n','mollanlekh':'n','grunthlekh':'n',
         'suglonsh':'v','susommul':'v'}                                     # endings to confirm
FOCB, AMTB = {'ONLY','ALSO'}, {'ENOUGH'}                                    # owed by the vocabulary
WORN  = {'dekken':11,'deddav':12,'dettesh':13,'davvekh':20,'deddekh':100}
UNIT  = {'en':1,'dav':2,'tesh':3,'vor':4,'kesh':5,'sav':6,'norr':7,'doth':8,'lan':9}

# ---------------------------------------------------------------- numbers
def below100(t):
    if t in WORN and t!='deddekh': return WORN[t]
    p = t.split('-')
    if len(p)==1: return UNIT.get(t) or (10 if t=='dekh' else None)
    if p==['dekh','dekh']: return 100
    if len(p)==2 and p[0]=='davvekh' and p[1] in UNIT: return 20+UNIT[p[1]]
    if len(p)==2 and p[0]=='dekh' and p[1] in UNIT: return 10+UNIT[p[1]]
    if len(p)==2 and p[1]=='dekh' and UNIT.get(p[0],0)>1: return 10*UNIT[p[0]]
    if len(p)==3 and p[1]=='dekh' and UNIT.get(p[0],0)>1 and p[2] in UNIT:
        return 10*UNIT[p[0]]+UNIT[p[2]]
def number(toks):
    """[multiplier] deddekh+ [remainder].  Each deddekh multiplies by a hundred."""
    if len(toks)==1 and toks[0]!='deddekh': return below100(toks[0])
    i, mult = 0, 1
    if toks[0]!='deddekh':
        mult = below100(toks[0]); i = 1
        if mult is None or mult>=100: return None
    n = 0
    while i<len(toks) and toks[i]=='deddekh': n += 1; i += 1
    if not n: return None
    val = mult*100**n
    if i==len(toks): return val
    rest = number(toks[i:])
    return val+rest if rest and rest<100**n else None

# ---------------------------------------------------------------- tokens
TOK = re.compile(r"\[[A-Z ]+\]|[A-Za-z'-]+")
def toks(s): return [t for t in TOK.findall(s) if t.strip("-'")]
def classes(t):
    if t.startswith('['):
        b=t[1:-1]
        return {'FOC'} if b in FOCB else {'AMT'} if b in AMTB else {'V','N'} if b in BRV else {'N'}
    w = t.lower()
    if w in SHAPE: return {'N','V'} if SHAPE[w]=='v' else {'N'}
    if w in GEN: return {'GEN'}
    if w in PRON: return {'PRON'}
    if w in OLDP|NEW: return {'P'}
    if below100(w) or w=='deddekh': return {'NUM'}
    pos,_ = lexicon.lookup(t)
    if pos is None: return set()
    if pos=='name' or t in base.NAMES: return {'NAME','N'} if pos!='name' else {'NAME'}
    k = set(pos.split('/')); out = set()
    if 'n' in k: out.add('N')
    if 'v' in k: out |= {'V','N'}                   # section 9: every verb names its result
    if 'foc' in k: out.add('FOC')
    if 'amt' in k: out.add('AMT')
    if 'interj' in k: out.add('CRY')
    if 'num' in k: out.add('NUM')
    return out
def shape(t):
    """is the word a legal one? (01-sound.md part 8)"""
    w=t.lower()
    if w in {x.lower() for x in lexicon.ATTESTED} or 'NAME' in classes(t) or classes(t)&{'P','PRON','NUM','GEN'}: return True
    return rules.legal_root(w)[1] or rules.legal_built(w)

def open_start(c):
    """phrases with no verb yet; then perhaps a particle waiting for its noun"""
    ends={0}; todo=[0]
    while todo:
        i=todo.pop()
        for f in (c.np,c.pp,c.timep):
            for j in f(i):
                if j not in ends: ends.add(j); todo.append(j)
    return ends | {e+1 for e in ends if e<c.n and c.w[e] in REL}
def broken(c):
    """a start given up before three dots: phrases, then any run of particles"""
    return any(all(x=={'P'} for x in c.c[e:]) for e in open_start(c))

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
        if 'AMT' in s.c[i]: yield i+1, True
        if w[i] in ('gu','tu') and i+1<s.n and w[i+1]==w[i]: yield i+2, True
        if w[i]=='ke' and i+1<s.n and w[i+1]=='gu': yield i+2, True
        if w[i]=='ma':
            for j in s.nums(i+1): yield j, True
        for j in s.nums(i): yield j, True
    def np(s,i):
        seen=set()
        for j in s._np(i):
            if j in seen: continue
            seen.add(j); yield j
            if j<s.n and s.w[j] in ('khu','vhe'):                   # bread and salt, bread or salt
                for k in s.np(j+1):
                    if k not in seen: seen.add(k); yield k
    def _np(s,i):
        if i>=s.n: return
        if 'FOC' in s.c[i]: yield from s.np(i+1)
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
        if i<s.n and 'FOC' in s.c[i]: yield from s.timep(i+1)
        j=i
        while j<s.n and s.w[j] in TENSE and (j==i or s.w[j]==s.w[i]) and j-i<2: j+=1
        if j>i and j<s.n and s.w[j] in TIMEN: yield j+1
        if i<s.n and s.w[i] in ALWAYS: yield i+1
        if s.w[i:i+2] in (['ke','nalk'],['ke','thar']): yield i+2         # how, why: no one's subject or object
        for j in s.np(i):
            if any(w in TIMEN for w in s.w[i:j]) : yield j
    def pp(s,i):
        if i<s.n and 'FOC' in s.c[i]: yield from s.pp(i+1)
        if i<s.n and s.w[i] in REL:
            if i+1<s.n and s.w[i+1] in ('ha','kho','ke'): yield i+2   # here, there, where
            yield from s.np(i+1)
            if i+1<s.n and s.w[i+1] in TENSE: yield from s.timep(i+1)    # la ve dorth
    def finals(s,i,order):
        r=s.w[i:]
        if r and r[0] in SUB and r[1:] in ([],['ka']): return True
        k=0
        if k<len(r) and (r[k] in EVID or (r[k]=='mo' and order)): k+=1
        if k<len(r) and r[k] in ('tha','ne'): k+=1
        if k<len(r) and r[k]=='ka': k+=1
        return k==len(r)
    def pred(s,i):
        """verb stack + one to three verbs, or stack + te + predicate"""
        if i<s.n and 'FOC' in s.c[i]: i+=1
        j=i; stack=[]
        while j<s.n and s.w[j] in ORDER: stack.append(s.w[j]); j+=1
        gus=stack.count('gu')
        if gus and stack[-gus:]!=['gu']*gus or gus>2: pass
        else:
            def series(k,left):
                yield k
                if left:
                    m=k
                    while m<s.n and s.w[m] in ('nu','ga','thu','he','gu'): m+=1
                    if m<s.n and 'V' in s.c[m]: yield from series(m+1,left-1)
            if j<s.n and 'V' in s.c[j]:
                for e in series(j+1,2): yield e,stack
        if j<s.n and s.w[j]=='te' and 'gu' not in stack:
            for e in s.np(j+1): yield e,stack
            if j+1<s.n and s.w[j+1]=='da':                       # it is the neighbour's
                for e in s.np(j+2): yield e,stack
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
        if s.n==1 and (w[0] in CRY or 'CRY' in s.c[0]): return 'cry'
        if w in (['ka'],['ho'],['ko'],['vo'],['tha'],['ne'],['khe'],['go'],['so'],['vo','ka'],['ho','ka'],
                 ['ko','ka'],['tha','ka'],['tho','ka'],['de','ka'],['tha','khe'],['ne','tha','ka'],
                 ['so','ka'],['ne','ka'],['se'],['se','ka'],['khe','ka'],['go','ka'],['so'],['tho']): return 'lean'
        for j in [0]+list(s.np(0)):                       # short answer: I can, I can't
            if w[j:] in (['ga'],['nu','ga'],['ga','ka']): return 'phrase'
        i=1 if w[0]=='ne' and s.n>1 else 0
        for f in (s.np,s.pp,s.timep):
            for j in f(i):
                r=w[j:]
                if r in ([],['ka'],['tha'],['ne'],['ne','ka'],['tha','ka'],['ho'],['vo'],['ko'],['ko','ne'],['vo','ne']): return 'phrase'
        return None

def matched(t):
    """half of a quick pair with no verb: yesterday a spoon. It must hold a time or a place, so the
    stone form (du' vael) stays out of the mouth"""
    if not 2<=len(t)<=7: return False
    c=Clause(t)
    if 'PRON' in c.c[0]: return False
    def go(i,anchor):
        if i==c.n: return anchor
        return any(go(j,True) for f in (c.pp,c.timep) for j in f(i) if j>i) or any(go(j,anchor) for j in c.np(i) if j>i)
    return go(0,False)

def units(text, marks=False):
    """clauses, each with the stop that ended it"""
    out=[]; bits=re.split(r'(\.\.\.|[,;:.!?—…])', text)
    for c,stop in zip(bits[::2], bits[1::2]+['']):
        t=toks(c); part=[]
        for k,x in enumerate(t):
            part.append(x)
            if x.lower()=='vhe' and k+1<len(t): continue               # between two nouns
            if x.lower() in SUB:
                if [y.lower() for y in t[k+1:]]==['ka']: continue          # tho ka, de ka
                if len(part)==1 and len(t)>1: part=['!STRANDED',x]        # khe needs its stop
                out.append((part, stop if k==len(t)-1 else '')); part=[]
        if part: out.append((part,stop))
    return out if marks else [u for u,_ in out]

def heavy(text):
    """7.7: too much hung in front of the landing"""
    f=[]
    for s in re.split(r'[.!?:;…]+', text):
        us=units(s); n=best=0
        for u in us:
            e=u[-1].lower()
            if e in SUB-{'se'}: n+=1; best=max(best,n)
            elif e!='se': n=0
        if best>2: f.append(f"note: HEAVY: {best} hanging clauses before a landing (7.7)")
        if sum(u[-1].lower()=='lo' for u in us)>1: f.append("note: HEAVY: two clauses in lo in one sentence (7.7)")
    return f

def validate(text, register='talk', show=False):
    if register=='carved': return base.validate(text,'carved')
    f=[]
    for t in toks(text):
        if t.startswith('['): continue
        if not classes(t): f.append(f"L1 UNKNOWN: '{t}'")
        elif not shape(t): f.append(f"SHAPE: '{t}' is not a legal word (01-sound.md)")
    us=units(text, True)
    for k,(u,stop) in enumerate(us):
        sub=u[-1].lower()
        c=Clause(u, 3 if sub=='lo' else 2)
        p=next(c.clause(),None); fr=c.fragment()
        if register=='phrase':
            if not (fr or p): f.append(f"PH: '{' '.join(u)}' is no phrase")
            continue
        if p is None and sub=='lo':                    # a clause hung inside another (3.12)
            for e in sorted(open_start(c)):
                p=p or next(Clause(u[e:]).clause(),None) if 0<e<len(u) else p
        nxt=[x.lower() for x in us[k+1][0]] if k+1<len(us) else []
        if p is None and nxt in (['ne'],['ha','hanth']) and len(u) in open_start(c): fr='broken off'
        if p is None and stop in ('...','…') and broken(c): fr='broken off'
        if p is None and not fr and matched(u) and any(0<=m<len(us) and matched(us[m][0]) for m in (k-1,k+1)): fr='phrase'
        if show: print('     ',p[0] if p else fr)
        if p is None and k and us[k-1][1]=='' and us[k-1][0][-1].lower() in SUB-{'lo'}:
            fr=None                                   # half a clause run on with no stop
        if p is None:
            if not (fr and register!='cant' or fr=='phrase' and len(u)==1): f.append(f"NO PARSE: '{' '.join(u)}'")
        else:
            ten=tuple(x for x in p[1] if x in TENSE)
            if ten not in FULL_TENSE: f.append(f"TENSE: '{' '.join(ten)}' is no stack")
            if 'ta' in p[1] and 've' in ten: f.append('TENSE: an order in the past')
            lo=[x.lower() for x in u]
            when={lo[i] for i in range(len(lo)-1) if lo[i] in ('ve','sho') and lo[i+1] in TIMEN and (i==0 or lo[i-1] not in REL|{'da'})}
            if when=={'sho'} and ten==('ve',): f.append('TENSE: tomorrow, with a past verb')
            if when=={'ve'} and ten==('sho',): f.append('TENSE: yesterday, with a coming verb')
            core=[ORDER[x] for x in p[1] if x!='thu']
            if core!=sorted(core): f.append(f"note: '{' '.join(p[1])}' is a scope reading (3.1), not an error")
    return f+(heavy(text) if register=='talk' else [])
def bad(f): return [x for x in f if not x.startswith('note')]

def modern(text):
    """an old line in the new words"""
    def r(m):
        x=m.group(0); n=lexicon.MOVES.get(x.lower())
        return x if n is None else n.capitalize() if x[0].isupper() else n
    return re.sub(r"[A-Za-z'-]+", r, text)
