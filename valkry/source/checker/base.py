# -*- coding: utf-8 -*-
"""Valkry validator, checked against GRAMMAR.md and DICTIONARY.md.

Every rule below cites the section of GRAMMAR.md it enforces. The lexicon is not
transcribed: it is read out of DICTIONARY.md at run time, so the checker cannot
drift from the dictionary.

    python3 valkry_check.py            run the corpus and the worked texts
    validate("Du' marth vesh.")        check one line
"""

import re, io, os

GRAMMAR_DIR = '/home/user/storybible/valkry'
DICT = os.path.join(GRAMMAR_DIR, 'archive/v1/DICTIONARY.md')

# ----------------------------------------------------------------- 1. LEXICON

def load_lexicon(path=DICT):
    """form -> (part of speech, register), read from DICTIONARY.md."""
    text = io.open(path, encoding='utf-8').read()
    body = text.split('## The words', 1)[1].split('## Set phrases', 1)[0]
    lex = {}
    for m in re.finditer(r'^\*\*(.+?)\*\* — \*(.+?)\*(.*)$', body, re.M):
        form, pos, rest = m.group(1), m.group(2), m.group(3)
        register = 'none'
        for r in ('High, ancient', 'High', 'Sacred', 'Common', 'Grammatical'):
            if re.search(r'\*' + re.escape(r) + r'[.,]', rest):
                register = 'high' if r.startswith('High') else r.lower()
                break
        lex[form] = (pos.replace('.', '').replace(', ', '/'), register)
    names = set(re.findall(r'\*\*(.+?)\*\*',
                           text.split('## Names', 1)[1].split('---', 1)[0]))
    # Names recorded in the bible that the dictionary's Names list does not carry.
    names |= {'Maugrath', 'Vesari', 'Olethan', 'Renth', 'Sarth'}
    return lex, names

LEX, NAMES = load_lexicon()
NAMES_LC = {n.lower() for n in NAMES}

# ------------------------------------------------------- 2. CLASSES OF PARTICLE
# GRAMMAR 3.3. Word particles lead; clause particles follow (the second law, 3.1).

VERB_PART  = ['ta', 'mo', 'kha', 've', 'na', 'sho', 'nu', 'he', 'do', 'te']
VERB_ORDER = {'ta': 0, 'mo': 0, 'kha': 1, 've': 2, 'na': 2, 'sho': 2,
              'nu': 3, 'he': 4, 'do': 4, 'te': 5}          # GRAMMAR 3.4
NOUN_PART  = ['du', 'ke', 'ha', 'kho', 'da', 'la', 'vha', 'su', 'me', 'khu', 'ge',
              'ma', 'gu', 'tu', 'mu']                      # GRAMMAR 3.3, 3.7, 3.8
SLOT_NOUN  = {'du', 'ma', 'gu', 'tu', 'mu'}                # GRAMMAR 3.9: one only,
NUMERALS   = {'en','dav','tesh','vor','kesh','sav','norr','doth','lan','dekh'}
CLAUSE_PART= ['ka', 'ho', 'vo', 'ko', 'go', 'lo', 'so', 'tho']
EVIDENTIAL = {'ho', 'vo', 'ko'}                            # GRAMMAR 3.13
SUBORD     = {'go', 'lo', 'so', 'tho'}                     # GRAMMAR 3.12
STANDALONE = {'tha', 'ne'}                                 # GRAMMAR 3.3
PRONOUNS   = {"ve'", "du'", 'to', 'sa'}
ETH_STEMS  = {'vael', 'vesh', 'khar', 'dren', 'shurn'}     # GRAMMAR 2.8

# ------------------------------------------------------------- 3. SOUND LAWS
VOWELS      = 'aeiou'
DIGRAPH_C   = ['kh', 'th', 'sh', 'vh', 'nh', 'rr']
DIGRAPH_V   = ['ae', 'uu']
ONSET_CL    = {'dr', 'kr', 'tr', 'gr', 'sk'}               # GRAMMAR 1.6
ONSET_ONLY  = {'t', 's', 'g', 'm', 'h', 'nh'}              # GRAMMAR 1.1, 1.6
SONORANT    = {'r', 'l', 'n', 'm'}                         # GRAMMAR 1.6
SH_ONSET_OK = {'sho', 'shurn', 'shurneth', 'shurnhesh', 'shurnkar',
               'shurnsald', 'shurnvhen'}                   # GRAMMAR 1.1
AE_OK       = ('vael',)                                    # GRAMMAR 1.3, H7
CORE_WORLDS = {'Therrad', 'Halven', 'Soren-en'}            # GRAMMAR 4.10, 4.14:
                                                           # the oldest ground takes
                                                           # no classifier, ever

def segment(w):
    """Written word -> phonemes. Digraphs first, then single letters.

    `nh` is one consonant at the head of a word and a seam anywhere else
    (GRAMMAR 1.2): Shurnhesh is shurn + hesh, not a voiceless nasal.
    A final `y` is the collective vowel (1.5, H6)."""
    out, i = [], 0
    while i < len(w):
        two = w[i:i+2]
        if two == 'nh' and i > 0:
            out.append('n'); i += 1
        elif two in DIGRAPH_C or two in DIGRAPH_V:
            out.append(two); i += 2
        else:
            out.append(w[i]); i += 1
    return out

def is_vowel(seg):
    return seg in DIGRAPH_V or (len(seg) == 1 and seg in VOWELS)

def syllables(w):
    """Maximal-onset syllabification. Returns [(onset, nucleus, coda), ...]."""
    segs = segment(w)
    nuclei = [i for i, s in enumerate(segs)
              if is_vowel(s) or (s == 'y' and i == len(segs) - 1)]
    if not nuclei:
        return []
    out = []
    for n, pos in enumerate(nuclei):
        prev_end = nuclei[n-1] + 1 if n else 0
        run = segs[prev_end:pos]
        if n == 0:
            onset, coda_prev = run, []
        else:

            # maximal onset: the following syllable takes the longest legal onset
            if len(run) >= 2 and ''.join(run[-2:]) in ONSET_CL:
                onset, coda_prev = run[-2:], run[:-2]
            elif run:
                onset, coda_prev = run[-1:], run[:-1]
            else:
                onset, coda_prev = [], []
            out[-1] = (out[-1][0], out[-1][1], coda_prev)
        out.append((onset, segs[pos], []))
    tail = segs[nuclei[-1]+1:]
    out[-1] = (out[-1][0], out[-1][1], tail)
    return out

def check_sound(word, pos, register, findings):
    """Sound laws, GRAMMAR Part One. Names are substrate ground and exempt (2.8)."""
    pieces = word.split('-')                   # nothing crosses a hyphen, S2
    for piece in pieces:
        w = piece.lower().rstrip("'")
        if not w:
            continue
        # P1 the high-vowel merger (1.5, H3)
        if 'i' in w and not w.endswith('y'):
            findings.append(f"P1 MERGER: '{piece}' carries an i. An i means a name (1.5).")
        # P2 a content word lands on a consonant (1.6)
        if pos not in ('part', 'pron') and w and w[-1] in VOWELS and not w.endswith('y'):
            findings.append(f"P2 VOWEL-FINAL: content word '{piece}' ends on a vowel (1.6).")
        # P6 ae belongs to one root (1.3, H7)
        if 'ae' in w and not w.startswith(AE_OK):
            findings.append(f"P6 AE: '{piece}' carries ae outside the vael root (1.3).")
        syls = syllables(w)
        if not syls:
            findings.append(f"P5 NO VOWEL: '{piece}' has no vowel (1.6).")
            continue
        for n, (onset, nuc, coda) in enumerate(syls):
            # P3 onsets (1.6, 1.1)
            if len(onset) > 2:
                findings.append(f"P3 ONSET: '{piece}' opens a syllable on {''.join(onset)} (1.6).")
            elif len(onset) == 2 and ''.join(onset) not in ONSET_CL:
                findings.append(f"P3 ONSET: '{piece}' opens on the cluster "
                                f"{''.join(onset)}, not a stop+r or sk (1.6).")
            if n == 0 and onset:
                if onset[0] == 'sh' and w not in SH_ONSET_OK:
                    findings.append(f"P3 SH-ONSET: '{piece}' opens on sh; reserved to "
                                    f"sho and the shurn family (1.1).")
                if onset[0] == 'r' and register == 'high':
                    findings.append(f"P3 INITIAL R: '{piece}' opens on a rolled r and is "
                                    f"marked high. An initial r marks a word substrate "
                                    f"(reconciliation, Initial r).")
            # P4 codas (1.6)
            if len(coda) > 2:
                findings.append(f"P4 CODA: '{piece}' closes a syllable on "
                                f"{''.join(coda)} (1.6).")
            elif len(coda) == 2 and coda[0] not in SONORANT:
                findings.append(f"P4 CODA: '{piece}' closes on {''.join(coda)}; a "
                                f"two-consonant coda opens on a sonorant (1.6).")
            for c in coda:
                if c in ONSET_ONLY:
                    findings.append(f"P4 CODA: '{piece}' closes a syllable on '{c}', "
                                    f"which only ever begins one (1.1, 1.6).")
    # The clipping law (1.3, S9) needs no test: `uu` is written long and said
    # short everywhere, and the one word that lets it out is a matter of who is
    # speaking, which no checker can see.
    return findings

def check_word(form, pos='n', register='common'):
    """Test a word that is not yet in the dictionary against GRAMMAR Part One
    and the coining rules in 2.9. pos: n, v, num, part, pron, name."""
    out = []
    if form in LEX:
        out.append(f"L0: '{form}' is already in DICTIONARY.md as "
                   f"{LEX[form][0]}, {LEX[form][1]}.")
    if pos == 'name':
        return out                             # names are substrate ground (2.8)
    return check_sound(form, pos, register, out)

# ------------------------------------------------------------- 4. THE CHECKER

TOKEN = re.compile(r"[A-Za-z\u2019'-]+")

def norm(t):
    return t.replace('\u2019', "'").strip('.,!?;:—').lower()

def lookup(tok):
    """(pos, register) for a token, resolving case and the attested names."""
    t = tok.replace('\u2019', "'").strip('.,!?;:—')
    for cand in (t, t.lower(), t.capitalize()):
        if cand in LEX:
            return LEX[cand]
    if t in NAMES or t.lower() in NAMES_LC:
        return ('name', 'name')
    if t.lower().endswith('-vhen') and t.split('-')[0] in NAMES:
        return ('name', 'name')               # the classifier, GRAMMAR 4.12
    return (None, None)

def validate(text, register='spoken', address=()):
    """register: spoken | cant | carved | phrase

    spoken  ordinary speech: a clause needs a verb and lands on it
    cant    soldiers' register: the bare-noun alarm is a complete utterance (4.5)
    carved  stone and the oldest liturgy: no particles, no te, no apostrophe (4.6)
    phrase  a citation form or a noun phrase; the verb-final test does not apply
    address words standing outside the clause and taking no particle (3.2, 4.9)
    """
    findings = []
    toks = [t for t in TOKEN.findall(text) if t.strip("-'")]
    if not toks:
        return ['EMPTY: no tokens.']

    addr = {a.lower() for a in address}
    for tok in toks:
        pos, reg = lookup(tok)
        if pos is None:
            findings.append(f"L1 UNKNOWN: '{tok}' is not in DICTIONARY.md.")
            continue
        if pos == 'name':
            base = tok.split('-')[0]
            if tok.lower().endswith('-vhen') and base in CORE_WORLDS:
                findings.append(f"R1 CLASSIFIER: '{tok}'. The order's oldest ground has "
                                f"never carried -Vhen; using it says the homeworld is an "
                                f"acquisition (4.10, 4.14).")
            continue                           # names are substrate ground (2.8)
        check_sound(tok.strip('.,!?;:—'), pos, reg, findings)
        # S6 the old genitive (2.8)
        low = norm(tok)
        if low.endswith('eth') and low not in ('eth', '-eth') and pos != 'gen':
            stem = low[:-3]
            if stem and stem not in ETH_STEMS and low not in ('vaeleth', 'halvethun'):
                findings.append(f"S6 GENITIVE: '{tok}' puts -eth on '{stem}'. The ending "
                                f"takes vael, vesh, khar, dren and shurn only (2.8).")
        # S7 the collective (2.8)
        if low.endswith('y') and reg not in ('high', 'name', None):
            findings.append(f"S7 COLLECTIVE: '{tok}' takes -y and is not marked high (2.8).")

    # Clause by clause. A comma or a stop ends one; so does a subordinator,
    # because `so`, `tho`, `go` and `lo` close the clause they belong to and the
    # sentence goes on afterwards (3.12). A relative clause in `lo` sits in front
    # of its head, so the split puts the head with the main clause, which is where
    # the verb-final test wants it.
    units = []
    for c in re.split(r'[,;.!?]', text):
        if not TOKEN.findall(c):
            continue
        part, toks = [], TOKEN.findall(c)
        for t in toks:
            part.append(t)
            if norm(t) in SUBORD:
                units.append(' '.join(part)); part = []
        if part:
            units.append(' '.join(part))
    for c in units:
        raw = [t for t in TOKEN.findall(c) if t.strip("-'")]
        words = [norm(t) for t in raw]
        # strip address: it stands outside the clause and takes no particle (3.2)
        core = [w for w in words if w not in addr]
        if not core:
            continue
        if all(w in STANDALONE for w in core):
            continue                           # tha / ne are answers, not clauses (3.3)

        kinds = []
        for w in core:
            if w in VERB_PART:   kinds.append('vpart')
            elif w in NOUN_PART: kinds.append('npart')
            elif w in CLAUSE_PART: kinds.append('cpart')
            elif w in NUMERALS:  kinds.append('num')
            elif w in PRONOUNS:  kinds.append('pron')
            else:
                p, _ = lookup(w)
                kinds.append('verb' if p == 'v' else
                             'nv'   if p == 'n/v' else      # noun and verb both (2.6)
                             'name' if p == 'name' else 'noun')

        # S4 clause particles close the clause (3.1 second law, 3.11, 3.13)
        for i, (w, k) in enumerate(zip(core, kinds)):
            if k == 'cpart':
                tail = kinds[i+1:]
                if any(t not in ('cpart',) for t in tail):
                    findings.append(f"S4 CLAUSE PARTICLE: '{w}' is not at the end of "
                                    f"'{c.strip()}'. Clause particles follow the clause (3.1).")
        if 'ka' in core and core[-1] != 'ka':
            findings.append(f"S4 KA: 'ka' closes every question and nothing follows it "
                            f"but a name in address (3.11): '{c.strip()}'.")
        if core.count('ka') > 1:
            findings.append(f"S4 KA: more than one 'ka' in '{c.strip()}'.")

        subordinated = any(w in SUBORD for w in core)
        # S9 an evidential is not given on a subordinate clause (3.13)
        if subordinated:
            for w in core:
                if w in EVIDENTIAL:
                    findings.append(f"S9 EVIDENTIAL: '{w}' on a subordinate clause. A clause "
                                    f"hung off another is not an assertion (3.13).")

        body = [ (w,k) for w,k in zip(core,kinds) if k != 'cpart' ]
        if not body:
            continue
        # A word that is both noun and verb (2.6) counts as the verb when it ends
        # the clause or follows a verb particle, and as a noun anywhere else.
        verbs_at = [i for i,(w,k) in enumerate(body)
                    if k == 'verb' or (k == 'nv' and
                        (i == len(body)-1 or body[i-1][1] == 'vpart'))]
        has_te   = any(w == 'te' for w,k in body)

        # S2 the clause lands on its verb (3.2)
        if not verbs_at and not has_te:
            if register == 'carved':
                pass                            # the verbless equation (3.5, 4.6)
            elif register == 'cant' and len(body) == 1 and body[0][1] in ('noun','name'):
                pass                            # the bare-noun alarm (3.5, 4.5)
            elif register == 'phrase':
                pass
            else:
                if any(k == 'nv' for _, k in body):
                    findings.append(f"S2 ORDER: '{c.strip()}' does not land on a verb. The "
                                    f"word that could be one is not last, so it is read as "
                                    f"a noun (2.6, 3.2).")
                else:
                    findings.append(f"S2 NO VERB: '{c.strip()}' has no verb. The verbless "
                                    f"equation is the carved register (3.5); a bare noun "
                                    f"is the cant alarm (4.5).")
        elif register != 'phrase':
            last = len(body) - 1
            if has_te:
                # te behaves as the verb of its clause and governs a predicate (3.5)
                ti = [i for i,(w,k) in enumerate(body) if w == 'te'][-1]
                if ti == last:
                    findings.append(f"S10 COPULA: 'te' stands before its predicate (3.5): "
                                    f"'{c.strip()}'.")
            elif verbs_at[-1] != last:
                findings.append(f"S2 ORDER: '{c.strip()}' does not land on its verb. "
                                f"Subject, object, verb (3.2).")

        # S3 word particles stand in front of what they affect (3.1 first law)
        for i,(w,k) in enumerate(body):
            if k == 'vpart':
                if i == len(body)-1:
                    findings.append(f"S3 VERB PARTICLE: '{w}' has nothing after it in "
                                    f"'{c.strip()}' (3.1).")
                    continue
                nk = body[i+1][1]
                if w == 'te':
                    continue                    # te takes a predicate, not a verb
                if w in ('ta', 'mo') and nk not in ('verb', 'nv', 'vpart'):
                    findings.append(f"S3 IMPERATIVE: '{w}' stands leftmost in the verb "
                                    f"stack and the stack sits in front of the verb "
                                    f"(3.4, 3.10): '{c.strip()}'.")
                    continue
                if nk not in ('verb','nv','vpart'):
                    findings.append(f"S3 VERB PARTICLE: '{w}' is not in front of a verb or "
                                    f"another verb particle in '{c.strip()}' (3.1, 3.4).")
            if k == 'num' and i and body[i-1][1] in ('noun','nv','name'):
                continue                       # a numeral after a noun ranks it (3.9)
            if k in ('npart','num'):
                if i == len(body)-1:
                    findings.append(f"S3 NOUN PARTICLE: '{w}' has nothing after it in "
                                    f"'{c.strip()}' (3.1).")
                    continue
                nk = body[i+1][1]
                if nk not in ('noun','nv','name','npart','num','pron'):
                    findings.append(f"S3 NOUN PARTICLE: '{w}' is not in front of a noun in "
                                    f"'{c.strip()}' (3.1, 3.7).")
        # S8 du, a numeral and a quantifier share one slot (3.9)
        for i,(w,k) in enumerate(body[:-1]):
            nxt = body[i+1][0]
            if (w in SLOT_NOUN or k == 'num') and (nxt in SLOT_NOUN or body[i+1][1] == 'num'):
                findings.append(f"S8 SLOT: '{w}' and '{nxt}' compete for one slot before "
                                f"the noun (3.9): '{c.strip()}'.")

        # S5 the order of the verb particles (3.4). Out of order is a scope
        # reading, not an error (3.1), so it is reported and not failed.
        vp = [(i,w) for i,(w,k) in enumerate(body) if k=='vpart' and w in VERB_ORDER]
        ranks = [VERB_ORDER[w] for _,w in vp]
        if ranks != sorted(ranks):
            findings.append(f"S5 SCOPE (not an error): the verb particles in "
                            f"'{c.strip()}' run {' '.join(w for _,w in vp)}, outside the "
                            f"default order of 3.4. Scope grows leftward (3.1); read it "
                            f"as written.")

        # the carved register carries no particles and no apostrophe (4.6)
        if register == 'carved':
            if "'" in c or '\u2019' in c:
                findings.append(f"C1 CARVED: the carved hand drops the apostrophe (1.4, 4.6).")
            for w,k in body:
                if k in ('vpart','npart') and w != 'du':
                    findings.append(f"C1 CARVED: '{w}' is a particle; the carved form has "
                                    f"none (4.6).")
        if register != 'carved' and '\u2019' in c:
            findings.append("C2 ORTHOGRAPHY: typographic apostrophe U+2019. The glottal "
                            "stop is written with the straight apostrophe (1.4).")
    return findings
