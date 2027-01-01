# Valkry — Corpus

Worked texts. Beside this file: **GRAMMAR.md** for the sound laws, word-building, syntax and
register, **DICTIONARY.md** for the words.

This is the file to open when a line of Valkry has to go on a page. Part One is every utterance
the bible records, which is the ground truth and does not change. Part Two is a checker that can
be run. Part Three is fourteen ordinary pieces of Velakhar life written out — a challenge on a
wall, an order, a burial, a chant, a prayer, a dressing-down, a letter, a bridge exchange, two
veterans, a Lan-kar, an oath, a shout, a catechism, a death. Part Four says what the language
still cannot do.

Nothing here is coined. Every word is in DICTIONARY.md and every construction is in GRAMMAR.md,
and the checker in Part Two enforces both.

---

## Part One — The attested corpus

Thirty-one utterances. Twenty-nine are in the bible's `valkry` entry; two are cut into the cliff
at the Fall and recorded in `marthar`. No other entry in the bible carries a Valkry sentence.
This is what the language had before any of it was built out, and nothing built since may
contradict it.

### The grammar drills

| Valkry | Gloss | Translation | What it shows |
|---|---|---|---|
| **Du' marth vesh.** | we / line / guard | We guard the line. | The core sentence. Subject, object, verb; the verb last and stressed (3.2). |
| **du kar** | PL / soldier | soldiers | The plural particle before the noun. The noun does not change shape (3.3). |
| **ve korth** | PAST / burn | burned | Tense in front of the verb (3.4). |
| **na korth** | NOW / burn | burning | |
| **sho korth** | FUT / burn | will burn | |
| **nu korth** | NEG / burn | does not burn | Negation next to the verb (3.4). |
| **To na drath ka?** | you / NOW / break / Q | Are you breaking? | `ka` closes the question and nothing follows it (3.11). |
| **Vaeleth khar** | Quiet-GEN / kin | Kin of the Quiet | The old genitive. Inflected word first, head second (2.8). The people's own name, before it wore down into `Velakhar` (H10). |
| **Du' vael** | we / Quiet | We are the Quiet. | The carved register, cited in the entry with the apostrophe the carved hand drops (3.5, 4.6). |

### The verb drills

| Valkry | Translation | What it shows |
|---|---|---|
| **ve dren** | died | A noun doing verb work with nothing but a particle in front of it (2.6). |
| **sho dren** | will die | |
| **nu dren** | does not die | And in the sacred register, of the dead, a tense claim (4.2). |
| **ve drok** | went | The go-and-come pair, past. |
| **sho drok** | will go | |

### The set phrases

| Valkry | Gloss | Translation | What it shows |
|---|---|---|---|
| **Vesh.** | watch | I stand. Understood. Held. | Subject dropped; a bare verb is a complete utterance (4.5). Acknowledgement, and the highest praise one soldier gives another (4.13). |
| **Vael to vesh.** | Quiet / you / watch | May the Quiet keep watch over you. | A timeless clause whose subject nobody can command, which is how Valkry blesses (3.15). |
| **Du' vesh.** | we / watch | We stand. | The reply to the blessing, and what is said where another language says thank you (4.13). |
| **Du' gan, du' vesh, du' korth.** | we swear, we watch, we burn | | Three clauses, nothing between them. The model for every joining in the language (3.12). |
| **Vesh ka?** | watch / Q | Standing? Are you all right? | Greeting and discipline check in one word, answered by its own verb (3.11, 4.13). |
| **Vael na vesh.** | Quiet / NOW / watch | The Quiet is watching. | The high greeting. The whole difference from the blessing is `na` (3.15). |
| **Sho vad.** | FUT / come | Until you come again. | Future, subject dropped. Not an order: there is no `ta` on it (3.10). |
| **Ve' gan.** | I / swear | I swear. | The one man's oath, against the creed's `du' gan` for the many. |
| **Nhar to vesh.** | enemy / you / watch | May the enemy keep watch over you. | The blessing with one word changed, and never said twice (4.13, 4.14). |
| **Sho drath.** | FUT / break | You will break. | A warning, not an instruction. |
| **Ordren!** | risen-dead | Risen! | A bare noun thrown at a person. Naming, not predication (3.5), and the pattern behind the whole cant alarm set (4.5). |

### Carved, and the sacred

| Valkry | Translation | What it shows |
|---|---|---|
| **DU VAEL, DU VESH** | We are the Quiet, we are the watch. | Left statue at the Fall. No apostrophe, no `te`, no particles (4.6). Spoken: **Du' te vael, du' te vesh.** |
| **DU DREN, DU SEVH** | We are the dead, we are the kept. | Right statue. Spoken: **Du' te dren, du' te sevh.** |
| **Ossarai-Vhen** | the world of Ossarai | The classifier. A world keeps its own name and Valkry adds `vhen` (4.12). The piece of the language outsiders learn first, and bolt onto the homeworld in their first week (4.14). |
| **Vaelthuun** | the Quiet Lord | The one word permitted the held vowel, and only in a priest's mouth in prayer (1.3, 4.2). Laymen clip it to **Vael**. |
| **Sev** | Sergeant | The address form of `Sevkar` and `Sevvurn`, clipped to the first syllable with the stress kept (2.7). Never available to `Sevthuun`. |

---

## Part Two — The validator

The checker below reads the lexicon out of DICTIONARY.md at run time rather than carrying a copy,
so it cannot drift from the dictionary. Every rule cites the section of GRAMMAR.md it enforces.

What it checks. **Sound:** the high-vowel merger, so that a word with an `i` in it is a name or it
is wrong; the initial-`r` rule, so that a word opening on a rolled `r` and marked high is wrong;
the onset clusters and the `sh` onset; the coda law, including the consonants that only ever begin
a syllable; `ae` outside the `vael` root; and a content word landing on a consonant. **Syntax:**
verb-final order; the two particle classes and the scope law, so that word particles stand in
front of what they affect and clause particles stand after the clause; `ka` and the evidentials in
final position; `-eth` on the five ancient high words and nowhere else; the collective `-y` on high
words only; the one slot that `du`, a numeral and a quantifier share; and that no evidential is
given on a subordinate clause. **Register:** the carved hand drops the apostrophe and all
particles; the bare-noun alarm belongs to cant; the classifier never goes on the order's oldest
ground. **Lexicon:** every token present in DICTIONARY.md.

Out-of-order verb particles are reported and not failed. Scope grows leftward (3.1), so `nu ve
korth` is not an error — it is a different sentence from `ve nu korth`, and the checker says so.

`check_word` tests a form that is not in the dictionary yet, for anyone coining under 2.9.

```python
# -*- coding: utf-8 -*-
"""Valkry validator, checked against GRAMMAR.md and DICTIONARY.md.

Every rule below cites the section of GRAMMAR.md it enforces. The lexicon is not
transcribed: it is read out of DICTIONARY.md at run time, so the checker cannot
drift from the dictionary.

    python3 valkry_check.py            run the corpus and the worked texts
    validate("Du' marth vesh.")        check one line
"""

import re, io, os

GRAMMAR_DIR = os.path.dirname(os.path.abspath(__file__))
DICT = os.path.join(GRAMMAR_DIR, 'DICTIONARY.md')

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
```

### The run

The whole dictionary first — 335 entries put through the sound laws of Part One:

```
forms flagged by the sound laws: 0 of 335
```

Then the attested corpus and every line of Part Three:

```
========================================================================
PART ONE — THE ATTESTED CORPUS
  PASS  [spoken] Du' marth vesh.   <- Valkry // Grammar
  PASS  [phrase] du kar   <- Valkry // Grammar
  PASS  [phrase] ve korth   <- Valkry // Grammar
  PASS  [phrase] na korth   <- Valkry // Grammar
  PASS  [phrase] sho korth   <- Valkry // Grammar
  PASS  [phrase] nu korth   <- Valkry // Grammar
  PASS  [spoken] To na drath ka?   <- Valkry // Grammar
  PASS  [phrase] Vaeleth khar   <- Valkry // Grammar
  PASS  [phrase] ve dren   <- Valkry // Verbs
  PASS  [phrase] sho dren   <- Valkry // Verbs
  PASS  [phrase] nu dren   <- Valkry // Verbs
  PASS  [phrase] ve drok   <- Valkry // Verbs
  PASS  [phrase] sho drok   <- Valkry // Verbs
  PASS  [spoken] Vesh.   <- Valkry // Set Phrases
  PASS  [spoken] Vael to vesh.   <- Valkry // Set Phrases
  PASS  [spoken] Du' vesh.   <- Valkry // Set Phrases
  PASS  [spoken] Du' gan, du' vesh, du' korth.   <- Valkry // Set Phrases
  PASS  [spoken] Vesh ka?   <- Valkry // Oaths
  PASS  [spoken] Vael na vesh.   <- Valkry // Oaths
  PASS  [spoken] Sho vad.   <- Valkry // Oaths
  PASS  [spoken] Ve' gan.   <- Valkry // Oaths
  PASS  [spoken] Nhar to vesh.   <- Valkry // Oaths
  PASS  [spoken] Sho drath.   <- Valkry // Oaths
  PASS  [cant  ] Ordren!   <- Valkry // Oaths
  PASS  [carved] DU VAEL, DU VESH   <- Marthar // The Fall
  PASS  [carved] DU DREN, DU SEVH   <- Marthar // The Fall
  PASS  [spoken] Du' te vael, du' te vesh.   <- GRAMMAR 3.5 — the Fall, spoken
  PASS  [spoken] Du' te dren, du' te sevh.   <- GRAMMAR 3.5 — the Fall, spoken
  PASS  [phrase] Ossarai-Vhen   <- Valkry // Grammar
  PASS  [phrase] Vaelthuun   <- Valkry // The Sacred Word
  PASS  [phrase] Sev   <- Marthar // Ranks

  attested corpus: 31 pass, 0 fail

========================================================================
1. A sentry's challenge and the correct reply
  PASS  [cant  ] Ta skar.
  PASS  [spoken] To te ke kar ka?
  PASS  [spoken] Ve' te Kar Renn Drath.
  PASS  [spoken] Da ve' dekhkar la ha gurth vesh.
  PASS  [spoken] Vael to vesh.
  PASS  [spoken] Du' vesh.
========================================================================
2. The order given to a squad to hold a position
  PASS  [cant  ] Kar, ha thar ta sevh.
  PASS  [spoken] Nhar vad tho, ta nu vurd.
  PASS  [spoken] Mu kar su ha gurth drok.
  PASS  [spoken] Du' marth vesh.
  PASS  [cant  ] Vesh.
========================================================================
3. A burial rite over a dead soldier, naming him
  PASS  [spoken] Da sa sarn te Renn Drath.
  PASS  [spoken] Sa ve dren.
  PASS  [spoken] Du' sa sho korth.
  PASS  [spoken] Du' da sa sarn sho sarnkorth.
  PASS  [spoken] Du' dorn.
  PASS  [spoken] Vaelthuun, sa mo gath.
  PASS  [spoken] Sa nu dren.
  PASS  [carved] DU DREN, DU SEVH
========================================================================
4. The drill chant of a squad on the march
  PASS  [spoken] Du' gan, du' vesh, du' korth.
  PASS  [spoken] Du' dorn, du' sevh, du' nu drath.
  PASS  [spoken] Du' te vael, du' te vesh.
  PASS  [spoken] Du' te dren, du' te sevh.
========================================================================
5. A prayer of a Vaelkar at the pyre
  PASS  [spoken] Vaelthuun, ha dren mo gath.
  PASS  [spoken] Da du' drenkhar mo sevh.
  PASS  [spoken] Vaeleth khar na vaelvesh.
  PASS  [spoken] Vael la ha thar dalth.
  PASS  [spoken] Sa nu dren.
========================================================================
6. A sergeant dressing down a recruit who broke
  PASS  [phrase] Veln.
  PASS  [spoken] Ve' to ve sath ho.
  PASS  [spoken] To ve drath. To te nuvesh.
  PASS  [spoken] Da to dekhkar la ha thar ve vesh.
  PASS  [spoken] To ve vurd.
  PASS  [cant  ] Ta kanth. Ta nu drath. Sho vesh.
  PASS  [spoken] Vesh ka?
  PASS  [cant  ] Vesh.
========================================================================
7. A letter from a soldier to kin on another world
  PASS  [phrase] Mern.
  PASS  [spoken] Ve' vesh. Ve' nu drath.
  PASS  [spoken] Du' la Nomai-Vhen vesh.
  PASS  [spoken] Du' tesh dekhnoth ve vorth ho.
  PASS  [spoken] Vesren ve dren. Du' sa ve korth.
  PASS  [spoken] Ve' da sa sarn dorn.
  PASS  [spoken] Mo nu molth. Vha gorn mo tekh.
  PASS  [spoken] Ve' sho vad tho, du' sho sulk.
  PASS  [spoken] Vael to vesh.
========================================================================
8. A Kharvurn bridge exchange
  PASS  [spoken] Sevvurn, ke gond dalth ka?
  PASS  [phrase] Sevthuunvurn.
  PASS  [spoken] Thurd ve do dralk ho.
  PASS  [spoken] Lorn la vand tesh dalth ho.
  PASS  [spoken] Dav kar ve dren ho. Vor kar ve nurkh ho.
  PASS  [spoken] Marthuunvurn, vha Therrad ta drok.
  PASS  [spoken] Ta nu vorth.
  PASS  [cant  ] Vesh.
========================================================================
9. Two veterans talking about a third who died
  PASS  [spoken] To la Kavren ve vesh lo kar gelk ka?
  PASS  [spoken] Tha. Renn Drath. Ve' sa ve sath ho.
  PASS  [spoken] Sa ve drath ka?
  PASS  [spoken] Ne. Sa nu drath.
  PASS  [spoken] Sa ve vorth. Sa ve nurkh.
  PASS  [spoken] Du' sa ve korth tho, ve' ve molth.
  PASS  [spoken] Ve' da sa sarn dorn.
  PASS  [spoken] Sa nu dren.
========================================================================
10. A Lan-kar speaking to the nine of his Order
  PASS  [phrase] Lan-kary.
  PASS  [spoken] Kho vhen te nharvhen.
  PASS  [spoken] Du' vha kho vhen sho drok.
  PASS  [spoken] Du' te huln. Nhar la du' mu gond sho vond.
  PASS  [cant  ] Ta nu gurkh. Ta nu drath.
  PASS  [spoken] Du' gan, du' vesh, du' korth.
  PASS  [spoken] Vael to vesh.
========================================================================
11. An oath sworn on joining
  PASS  [spoken] Ve' gan.
  PASS  [spoken] Ve' me gan gan.
  PASS  [spoken] Ve' ge drenkhar gan.
  PASS  [spoken] Ve' marth vesh. Ve' nu hesh. Ve' nu drath.
  PASS  [spoken] Ve' mo sath.
  PASS  [spoken] Du' gan, du' vesh, du' korth.
========================================================================
12. A warning shouted in combat
  PASS  [cant  ] Nhar!
  PASS  [cant  ] Halk!
  PASS  [cant  ] Ta nurkh.
  PASS  [cant  ] Ta kheld.
  PASS  [cant  ] Vol!
  PASS  [cant  ] Ta nu mulk.
  PASS  [cant  ] Ordren!
  PASS  [spoken] Du' eth sevh.
  PASS  [spoken] Nhar su halk ve vad ho.
========================================================================
13. A child being taught the creed
  PASS  [spoken] Telk, ta tekh.
  PASS  [spoken] Du' gan, du' vesh, du' korth.
  PASS  [spoken] Du' te ke khar ka?
  PASS  [spoken] Du' te Vaeleth khar.
  PASS  [spoken] Tha. Sarnvesh ta tekh.
  PASS  [phrase] Vesren Drath. Tessen Drath.
  PASS  [cant  ] Vesh.
========================================================================
14. The last words of someone dying
  PASS  [spoken] Da to sarn mo tekh.
  PASS  [spoken] Ve' te Renn Drath.
  PASS  [spoken] Ve' nu drath. Ve' ve vesh.
  PASS  [spoken] Vha da ve' mern mo tekh.
  PASS  [spoken] Vael to vesh.
  PASS  [spoken] Ve' to vesh.
  PASS  [spoken] Eth na skar.
  PASS  [spoken] Vaelthuun, sa mo gath.
  PASS  [spoken] Sa nu dren.

  worked texts: 99 lines pass, 0 fail
  TOTAL: 130 pass, 0 fail, of 130 lines
```

The teeth, shown on the errors GRAMMAR 4.14 says an outsider makes:

```
--- the learner errors of GRAMMAR 4.14, and a few more ---
  "Du' vesh marth."                the verb in the middle
      - S2 ORDER: 'Du' vesh marth' does not land on a verb. The word that could be one is not last, so it is read as a noun (2.6, 3.2).
  "Du' vael."                      the carved form in the mouth
      - S2 NO VERB: 'Du' vael' has no verb. The verbless equation is the carved register (3.5); a bare noun is the cant alarm (4.5).
  'To vha drok.'                   a relational particle read as a preposition on a verb
      - S3 NOUN PARTICLE: 'vha' is not in front of a noun in 'To vha drok' (3.1, 3.7).
  'Ka to na drath?'                ka not final
      - S4 CLAUSE PARTICLE: 'ka' is not at the end of 'Ka to na drath'. Clause particles follow the clause (3.1).
      - S4 KA: 'ka' closes every question and nothing follows it but a name in address (3.11): 'Ka to na drath'.
  "Du' dav du kar vesh."           a numeral and du in one slot
      - S8 SLOT: 'dav' and 'du' compete for one slot before the noun (3.9): 'Du' dav du kar vesh'.
  "Nhar ve vad ho so, du' vesh."   an evidential on a subordinate clause
      - S9 EVIDENTIAL: 'ho' on a subordinate clause. A clause hung off another is not an assertion (3.13).
  'Sa te.'                         te with no predicate
      - S10 COPULA: 'te' stands before its predicate (3.5): 'Sa te'.
      - S3 VERB PARTICLE: 'te' has nothing after it in 'Sa te' (3.1).
  "DU' VAEL"                       the carved hand keeping the apostrophe
      - C1 CARVED: the carved hand drops the apostrophe (1.4, 4.6).
  'Therrad-Vhen'                   the classifier on the order's oldest ground
      - R1 CLASSIFIER: 'Therrad-Vhen'. The order's oldest ground has never carried -Vhen; using it says the homeworld is an acquisition (4.10, 4.14).
  'Nu ve korth.'                   legal, and a different sentence from ve nu korth
      - S5 SCOPE (not an error): the verb particles in 'Nu ve korth' run nu ve, outside the default order of 3.4. Scope grows leftward (3.1); read it as written.

--- check_word, for anyone coining under 2.9 ---
  mirk        ["P1 MERGER: 'mirk' carries an i. An i means a name (1.5)."]
  shelk       ["P3 SH-ONSET: 'shelk' opens on sh; reserved to sho and the shurn family (1.1)."]
  rekh        ["P3 INITIAL R: 'rekh' opens on a rolled r and is marked high. An initial r marks a word substrate (reconciliation, Initial r)."]
  grast       ["P4 CODA: 'grast' closes on st; a two-consonant coda opens on a sonorant (1.6).", "P4 CODA: 'grast' closes a syllable on 's', which only ever begins one (1.1, 1.6).", "P4 CODA: 'grast' closes a syllable on 't', which only ever begins one (1.1, 1.6)."]
  vaelorn     (clean)
  korthnoth   (clean)
```

---

## Part Three — The fourteen texts

Every line below is checked by Part Two. Where a text is short of something, it is said at the
foot of the text and counted in Part Four.

### 1. A sentry's challenge and the correct reply

A `veln` on a gate, and a man walking out of the mist.

> **Ta skar.**
> ORDER-borne / stop
> *Stop.*
>
> **To te ke kar ka?**
> you / COP / which / one / Q
> *Who are you?*
>
> **Ve' te Kar Renn Drath.**
> I / COP / Kar / Renn Drath
> *I am Kar Renn Drath.*
>
> **Da ve' dekhkar la ha gurth vesh.**
> of / me / squad / at / this / wall / stand
> *My squad holds this wall.*
>
> **Vael to vesh.** — **Du' vesh.**
> *May the Quiet keep watch over you.* — *We stand.*

`ta` and not `mo`: a sentry challenging a stranger is answerable for what happens next, which is
the whole of the difference (3.10). `ke kar` is the language's *who* — it asks *which one*, and in
the order's mouth those are the same question (3.11). The blessing and its answer do the work a
countersign does elsewhere; a man who cannot give the second half has told the gate what it needed
to know.

**Complete.**

### 2. The order given to a squad to hold a position

> **Kar, ha thar ta sevh.**
> soldier / this / held-ground / ORDER-borne / hold
> *Soldier — hold this ground.*
>
> **Nhar vad tho, ta nu vurd.**
> enemy / come / WHEN, ORDER-borne / NEG / flee
> *When the enemy comes, do not run.*
>
> **Mu kar su ha gurth drok.**
> none / soldier / from / this / wall / go
> *No soldier leaves this wall.*
>
> **Du' marth vesh.**
> *We guard the line.*

The address is the rank and nothing else, which is what downward address is (4.9). The condition
leads and the main clause lands, because nothing may follow the verb but a clause particle (3.12).
The last line is attested and is doing the work an exhortation would do in another army: the
sergeant stops ordering and states what the squad is.

**Complete.**

### 3. A burial rite over a dead soldier, naming him

A Vaelkar at the `korth`. The dead are named in full and take no rank (4.9).

> **Da sa sarn te Renn Drath.**
> of / him / name / COP / Renn Drath
> *His name is Renn Drath.*
>
> **Sa ve dren.**
> he / PAST / die
> *He died.*
>
> **Du' sa sho korth.**
> we / him / FUT / burn
> *We will burn him.*
>
> **Du' da sa sarn sho sarnkorth.**
> we / of / him / name / FUT / name-burn
> *We will burn his name into the Register.*
>
> **Du' dorn.**
> *We carry.*
>
> **Vaelthuun, sa mo gath.**
> Quiet Lord, / him / ORDER-asked / take
> *Quiet Lord — take him.*
>
> **Sa nu dren.**
> *He does not die.*
>
> **DU DREN, DU SEVH** *(cut above the seat)*
> *We are the dead, we are the kept.*

`ve dren` is said once, here, and after this the `sarn` is spoken in the unmarked clause, which is
the form the language keeps for what is simply the case (4.9). `mo` and not `ta` because nobody
underwrites an order given to the Quiet (3.10). The last spoken line is the sacred register's
posture and it is a tense claim, not a consolation (4.2).

**Complete** — with one thing the bible has not settled rather than the language: `tor` and
`korth` have never been set beside each other, so nothing states which dead are burned and which
are buried. This is written as a `korth`. A burial into a `tor` has the words — `tor`, `geld`,
`drenharn` — and no rite.

### 4. The drill chant of a squad on the march

> **Du' gan, du' vesh, du' korth.**
> *We swear, we watch, we burn.*
>
> **Du' dorn, du' sevh, du' nu drath.**
> we carry, we hold, we do not break
> *We carry, we hold, we do not break.*
>
> **Du' te vael, du' te vesh.**
> *We are the Quiet, we are the watch.*
>
> **Du' te dren, du' te sevh.**
> *We are the dead, we are the kept.*

The prosody is the point. Every unit is a throat-stopped weak beat and a stressed stop, the same
shape nine times over; a thousand people can say it at once and nobody can sing it (1.9). The
second triad is built on the first by exchanging the verbs, which is what the creed's own
construction invites. The last two are the spoken form of the Fall inscriptions, which is a
four-word sentence every Velakhar says every day — what is forbidden is the stone form in the
mouth, not the thought (4.6).

**Complete.** The one thing a marching cadence wants and cannot have is a count-off: the ten
numerals exist, and a bare numeral standing on its own is not licensed anywhere. The bare-noun
alarm covers nouns (4.5) and the numerals are not nouns.

### 5. A prayer of a Vaelkar at the pyre

> **Vaelthuun, ha dren mo gath.**
> Quiet Lord, / this / dead / ORDER-asked / take
> *Quiet Lord — take this dead man.*
>
> **Da du' drenkhar mo sevh.**
> of / us / own-dead / ORDER-asked / keep
> *Keep our own dead.*
>
> **Vaeleth khar na vaelvesh.**
> Quiet-GEN / kin / NOW / pray
> *The Kin of the Quiet are at prayer.*
>
> **Vael la ha thar dalth.**
> Quiet / at / this / held-ground / there-is
> *The Quiet stands on this ground.*
>
> **Sa nu dren.**
> *He does not die.*

A Vaelkar is a confirmed priest and may say `Vaelthuun` whole, at its written length, with a tone
on it (1.3, 4.2). He petitions with `mo`, which is the heavier imperative because nobody is
underwriting it, and it is the only one anyone may send to the Quiet (3.10, 4.9). `-eth` appears
because a priest uses it daily and almost nobody else does (4.8).

**Complete.**

### 6. A sergeant dressing down a recruit who broke

> **Veln.**
> *Recruit.*
>
> **Ve' to ve sath ho.**
> I / you / PAST / see / SEEN
> *I saw you.*
>
> **To ve drath. To te nuvesh.**
> you / PAST / break. you / COP / no-watch
> *You broke. You did not stand.*
>
> **Da to dekhkar la ha thar ve vesh.**
> of / you / squad / at / this / held-ground / PAST / stand
> *Your squad held this ground.*
>
> **To ve vurd.**
> *You ran.*
>
> **Ta kanth. Ta nu drath. Sho vesh.**
> *Get up. Do not break. You will stand.*
>
> **Vesh ka?** — **Vesh.**
> *Standing?* — *Held.*

`nuvesh` is the flat accusation of cowardice and it is a noun, so it goes through `te` like any
other predicate (3.5). The evidential on the first line is not decoration: a report with nothing
on the end of it is a report nobody is standing behind (3.13), and a sergeant who says `ho` has
closed the only door the recruit had. The last exchange is the ordinary greeting, and in this
scene it is a discipline check with the teeth put back in (4.13).

**Complete.** Nothing grades the failure — there are no adjectives and no adverbs of degree — but
that is a ruling of 3.6 rather than a hole: the sergeant names what happened and does not rank it.

### 7. A letter from a soldier to kin on another world

> **Mern.**
> *Mother.*
>
> **Ve' vesh. Ve' nu drath.**
> *I stand. I have not broken.*
>
> **Du' la Nomai-Vhen vesh.**
> *We are on watch at Nomai-Vhen.*
>
> **Du' tesh dekhnoth ve vorth ho.**
> we / three / ten-night / PAST / fight / SEEN
> *We fought three ten-nights.*
>
> **Vesren ve dren. Du' sa ve korth.**
> *Vesren died. We burned him.*
>
> **Ve' da sa sarn dorn.**
> *I carry his name.*
>
> **Mo nu molth. Vha gorn mo tekh.**
> ORDER-asked / NEG / weep. to / father / ORDER-asked / speak
> *Do not weep. Speak to father.*
>
> **Ve' sho vad tho, du' sho sulk.**
> I / FUT / come / WHEN, we / FUT / drink
> *When I come, we will drink.*
>
> **Vael to vesh.**
> *May the Quiet keep watch over you.*
>
> **Renn**

`mo` throughout and not `ta`: a son has no standing to compel his mother, and the particle says so
before the verb arrives (4.9). The classifier stays on `Nomai-Vhen` because the frontier strata
have not earned the right to drop it, and a man writing home to a world that still carries it does
not drop it in a letter (4.10). `Ve' to vesh.` is not used and that is deliberate: the frame is
spent perhaps three times in a life, on a child, on a spouse at a deployment, and on a man who is
dying (4.13), and a son does not spend it on a letter.

**Complete** as a letter. The genre has no formulae yet — no opening, no sign-off but the blessing,
no word for the thing itself. `nerk` is a written thing and `rolk` is to send, and nothing joins
them.

### 8. A Kharvurn bridge exchange

An order, an acknowledgement, a report of damage.

> **Sevvurn, ke gond dalth ka?**
> Sevvurn, / which / thing / there-is / Q
> *Ensign — what is it?*
>
> **Sevthuunvurn.**
> *Captain.*
>
> **Thurd ve do dralk ho.**
> hull / PAST / UNDERGONE / break / SEEN
> *The hull is broken. Seen.*
>
> **Lorn la vand tesh dalth ho.**
> fire / at / deck / three / there-is / SEEN
> *There is fire on the third deck.*
>
> **Dav kar ve dren ho. Vor kar ve nurkh ho.**
> *Two dead. Four down.*
>
> **Marthuunvurn, vha Therrad ta drok.**
> Marthuunvurn, / to / Therrad / ORDER-borne / go
> *Lieutenant — make for Therrad.*
>
> **Ta nu vorth.**
> *Do not engage.*
>
> **Vesh.**
> *Held.*

Upward address is the title alone with no name on it; downward is the rank or nothing (4.9). The
ensign carries an evidential on every line, because a deck does not take a report without one
(3.13), and he uses `do` on the hull, which is the one place `do` is honest — nobody broke it on
purpose and there is no actor to name (3.14). `vand tesh` is the third deck: a numeral after the
noun ranks it where a numeral before it counts (3.9).

**Partial.** The three moves are all writable and the thing a damage report exists to carry is
not. There is no word for *can* and none for *may* — ability and permission are not things this
language discusses (3.4) — so the engineer cannot say the drive will not answer, and the captain
cannot ask whether she can still fight the ship. There is no degree either: no comparative, no
superlative, and no interrogative for *how much* or *how many*, so *how bad* has no shape. A
Kharvurn officer can say what broke and how many are down. He cannot say what the ship has left.

### 9. Two veterans talking about a third who died

> **To la Kavren ve vesh lo kar gelk ka?**
> you / at / Kavren / PAST / stand / THAT / one / know / Q
> *Did you know the one who stood at Kavren?*
>
> **Tha. Renn Drath. Ve' sa ve sath ho.**
> *Yes. Renn Drath. I saw him.*
>
> **Sa ve drath ka?** — **Ne. Sa nu drath.**
> *Did he break?* — *No. He did not break.*
>
> **Sa ve vorth. Sa ve nurkh.**
> *He fought. He fell.*
>
> **Du' sa ve korth tho, ve' ve molth.**
> we / him / PAST / burn / WHEN, I / PAST / weep
> *When we burned him, I wept.*
>
> **Ve' da sa sarn dorn.**
> *I carry his name.*
>
> **Sa nu dren.**
> *He does not die.*

The relative clause stands in front of its head and closes with `lo`, and the gap is the head
itself (3.12). `Sa nu drath.` is the highest thing either man says and it is a negation; it is also
unmarked for tense, because the dead take no tense particle and the unmarked clause is what the
language keeps for what is simply the case (4.9). There is no verb for remembering: the language
carries instead, and `dorn` is doing that work in the second-to-last line.

**Complete.**

### 10. A Lan-kar speaking to the nine of his Order

> **Lan-kary.**
> *Lan-kary.*
>
> **Kho vhen te nharvhen.**
> that / world / COP / enemy-world
> *That world is the enemy's.*
>
> **Du' vha kho vhen sho drok.**
> *We will go to that world.*
>
> **Du' te huln. Nhar la du' mu gond sho vond.**
> we / COP / hollow. enemy / at / us / none / thing / FUT / find
> *We are hollow. The enemy will find nothing in us.*
>
> **Ta nu gurkh. Ta nu drath.**
> *Do not fear. Do not break.*
>
> **Du' gan, du' vesh, du' korth.**
>
> **Vael to vesh.**

`kho` is not neutral: it carries the whole weight of a frontier culture that screens strangers for
years, and on a world it is already most of the argument (3.8). The third line is the dictionary's
own gloss of `huln` turned back into a sentence — the state in which the Nhar find nothing to take.

**Partial**, and the thing missing is an address rather than a word. The Lan-kary sit outside the
ladder and no rank word exists to attach, so a Lan-kar can name the whole body and cannot name the
nine in front of him; how one Lan-kary addresses another inside an Order waits on the Order
structure (4.9). `lan kar` is nine soldiers (3.9) and `Lan-kar` is the title of the man speaking,
and whether the two are the same two words has never been stated.

### 11. An oath sworn on joining

> **Ve' gan.**
> *I swear.*
>
> **Ve' me gan gan.**
> I / by-means-of / blood / swear
> *I swear by blood.*
>
> **Ve' ge drenkhar gan.**
> I / for / own-dead / swear
> *I swear in the name of my dead.*
>
> **Ve' marth vesh. Ve' nu hesh. Ve' nu drath.**
> *I guard the line. I do not walk away. I do not break.*
>
> **Ve' mo sath.**
> me / ORDER-asked / see
> *See me.*
>
> **Du' gan, du' vesh, du' korth.**

The one man's oath first and the many's creed after, which is the distinction the Oaths material
was written to make. The three middle clauses are unmarked for tense, because the bare timeless
clause already carries the general truth and in this culture what a soldier does and what a soldier
must do are not two statements (3.4). `mo` and not `ta`: a `veln` sending `ta` upward would be
claiming to be answerable for his superiors' act, and there is no way to take that back inside the
sentence (4.9).

**Complete.**

### 12. A warning shouted in combat

> **Nhar!** — *Contact.*
> **Halk!** — *Left.*
> **Vol!** — *Voice.*
> **Ordren!** — *Risen.*
>
> **Ta nurkh.** — *Get down.*
> **Ta kheld.** — *Take cover.*
> **Ta nu mulk.** — *Do not listen.*
>
> **Nhar su halk ve vad ho.**
> enemy / from / left / PAST / come / SEEN
> *They came from the left. Seen.*
>
> **Du' eth sevh.**
> *We keep the breath.*

**Complete**, and the two things that used to stop it are both answered.

`Ordren!` is licensed. A bare noun thrown at somebody is not an equation and takes no particle
(3.5), and the bare-noun alarm is a named feature of soldiers' cant with three members rather than
one exception with none (4.5).

And the alarm now lands on the right word. The signature of the language is that meaning arrives
on the last hard beat, which is the opposite of what a shout needs — so the register does not fight
it, it shortens the utterance until the last beat is the first. `Nhar!` is one stressed syllable
and the payload is the whole word. An order is an unstressed particle and a stressed verb, so
`Ta nurkh` lands on NURKH in two beats, with nothing in front of it but a syllable that carries no
information and takes no time (1.9). The full sentence comes afterwards, with the direction and
the evidential, when there is room for it.

`Ta nu mulk.` — *do not listen* — is a combat order in a war against a voice, and it is three
words.

### 13. A child being taught the creed

> **Telk, ta tekh.**
> child, / ORDER-borne / speak
> *Child — say it.*
>
> **Du' gan, du' vesh, du' korth.**
>
> **Du' te ke khar ka?**
> we / COP / which / kin / Q
> *What kin are we?*
>
> **Du' te Vaeleth khar.**
> *We are the Kin of the Quiet.*
>
> **Tha. Sarnvesh ta tekh.**
> yes. recitation / ORDER-borne / speak
> *Yes. Now the names.*
>
> **Vesren Drath. Tessen Drath.**
>
> **Vesh.**

The catechism runs on the one interrogative the language has: `ke` plus a noun, in the slot where
the answer will sit (3.11). The child answers with the people's own name, which is `Vaeleth khar`
worn down into `Velakhar` everywhere else and kept whole in the Temple's mouth (H10) — so the
first thing a Velakhar child is taught to say is the phrase their own name came from, and nobody
in the room knows it. `sarnvesh` is the daily recitation, and children learn the names before
letters (4.9). The priest's praise is `Vesh.` and there is nothing to add to it (4.13).

**Complete.**

### 14. The last words of someone dying

A Vaelkar asks a dying man for his `sarn`, never his `nakh` (4.8, 4.12).

> **Da to sarn mo tekh.**
> of / you / name / ORDER-asked / speak
> *Say your name.*
>
> **Ve' te Renn Drath.**
> *I am Renn Drath.*
>
> **Ve' nu drath. Ve' ve vesh.**
> *I did not break. I stood.*
>
> **Vha da ve' mern mo tekh.**
> to / of / me / mother / ORDER-asked / speak
> *Speak to my mother.*
>
> **Vael to vesh.**
> *May the Quiet keep watch over you.*
>
> **Ve' to vesh.**
> *I keep watch over you.*
>
> **Eth na skar.**
> breath / NOW / stop
> *The breath is stopping.*
>
> **Vaelthuun, sa mo gath.**
> *Quiet Lord — take him.*
>
> **Sa nu dren.**
> *He does not die.*

`Ve' to vesh.` is the blessing frame with the speaker standing where the Quiet stands, and because
`ve'` is a subject that can be commanded it is not a wish at all — it is a flat statement of fact
made in the frame where everyone is braced for a blessing (4.13). It is one of the three times in
a life the frame is spent, and this is the third of them. The dying man blesses first and is
answered with the thing that is not a blessing.

`Eth na skar.` is the sentence said over a dying man, and the two lines after it are the Vaelkar
taking over from the Marthar in the middle of a death.

**Complete.**

---

## Part Four — The verdict

### The score

| | complete | partial | impossible |
|---|---|---|---|
| **Before** | 3 | 9 | 2 |
| **Now** | **12** | **2** | **0** |

Eleven of the fourteen could not be written as asked. Two now fall short, and neither is
impossible: the Kharvurn bridge exchange, which can report damage and cannot report capacity; and
the Lan-kar before his Order, which can say everything except the word for the men he is saying it
to.

**Seventy-nine per cent of these fourteen pieces of ordinary Velakhar life was unsayable. Fourteen
per cent is now short of something, and nothing is out of reach.**

What closed it is not mainly vocabulary. The dictionary went from 68 words to 335, and the eight
things that were blocking the most texts were seven pieces of grammar and one noun: the two
imperatives, the relational particles, the spoken copula, subordination, the evidentials, the
quantifiers and `dalth`, the interrogative `ke` with its three nouns — and `sarn`, the name, which
on its own unblocked six.

The three texts that worked before — the chant, the oath, the last words — worked because they
were liturgy, first-person and declarative, with no addressee to name and nothing to ask for. All
eleven of the others needed a second person in the room. That is what `ta` and `mo` bought, and it
is why one particle pair shows up in eight of the fourteen.

### What the language still cannot do

Ranked by how many of the fourteen each shortfall bit. Nothing here blocked a text outright except
the first entry in the table and the fourth.

| | Missing | Bit | Which |
|---|---|---|---|
| 1 | **Capacity and permission.** No *can*, no *may*, no *able to*. Ruled out on purpose in 3.4 — ability and permission are not things this language discusses — which is a good ruling and leaves an army unable to report whether it can still do a thing. | 4 | 1, 2, 8, 12 |
| 2 | **Degree.** No comparative, no superlative, no intensifier, and no interrogative for *how much* or *how many*. 3.6 settles intensity as the clause said again and comparison as two clauses with one negated; a true gradient is unavailable, and the open questions say so. | 5 | 2, 6, 8, 9, 12 |
| 3 | **Purpose.** `go` gives the reason a thing happened and nothing gives the reason a thing is being done. An army issues more purposes than causes. | 4 | 2, 8, 10, 11 |
| 4 | **An address for the Lan-kary.** They sit outside the ladder and no rank word attaches, so a Lan-kar has no word for his own men. It waits on the Order structure, which is pending in the bible. | 1 | 10 |
| 5 | **Adverbs of manner.** `sketh` and `nusketh` are nouns and the unmarked clause carries always and never without them; *quickly*, *quietly*, *again* have no shape at all, and a sergeant repeating an order has no word for the repetition. | 4 | 2, 6, 12, 13 |
| 6 | **`tor` against `korth`.** The language has a pyre-rite, a dug grave, a verb for digging and a word for carried bones, and nothing states which dead get which. Every funerary formula depends on the answer. | 3 | 3, 5, 14 |
| 7 | **`-eth` on the coined high roots.** `sarn`, `harn`, `lekh`, `dorn`, `gath`, `kherth`, `molk` and `vorth` are marked high and no ruling reaches them. `sarneth` — *of the name* — is the one the liturgy wants first. | 3 | 3, 5, 13 |
| 8 | **Formulae.** The words for a letter, a bridge log and a muster all exist and the forms do not. A letter has no opening and no close but the blessing. | 2 | 7, 8 |
| 9 | **The bare numeral.** Ten numerals, and a numeral standing alone is licensed nowhere; the bare-utterance rule covers nouns. A count-off on the march has no grammar. | 1 | 4 |
| 10 | **No word for victory, and none for a temple building.** `thar` is the ground held and `hekh` is the losing, and the compound the language would reach for lands one letter from `Vaeltharn`. | 2 | 5, 10 |

### Four things worth fixing in the files

These are inconsistencies between GRAMMAR.md and DICTIONARY.md, found by running the checker over
both.

**`korthnoth` and `drenthar` are used in Part Four of the grammar and are not in the dictionary.**
Both pass the sound laws. `korthnoth`, the burn-night, is named there as the only wholly new
compound in Part Four; `drenthar` is re-glossed there as ground the order holds because its dead
are in it.

**The dictionary's Names list is shorter than the bible's.** `Maugrath`, `Vesari` and `Olethan` are
discussed at length in GRAMMAR 4.12 and are not listed, and `Renth` and `Sarth` are used as worked
examples in 4.11 and 4.12. The checker carries them so that the worked texts can use a name.

**`Ta sarn dorn.` is still two things at once.** The dictionary gives it as a set phrase with `ta`
clause-initial and an object between the particle and the verb. Under 3.4 and 3.10 the imperative
stands leftmost in the verb stack and the stack sits in front of the verb, which would make it
`Sarn ta dorn.` The checker reads 3.4 and flags the dictionary's form. Either it is a frozen
formula outside the grammar — which is plausible for something said at a fitting — or the
dictionary entry should move.

**1.6's list of vowel-final words is short**, as the open questions note: it names nine, and the
language now has thirty-five particles. The principle is untouched.

### The two things that were watched for

**`Ordren!` is licensed.** It was the only verbless utterance in the language and the grammar did
not permit it. 3.5 now rules that a bare noun thrown at somebody is naming rather than predication
and takes no particle, and 4.5 makes the bare-noun alarm a named feature of soldiers' cant with
`Vol!` and `Nhar!` beside it. The checker passes all three in cant and fails them in plain speech,
which is exactly the distribution the register material describes.

**A shout can now land on its payload.** The fix is not a change to the stress rule, which is the
signature of the language and should not move. It is that the alarm register shortens the utterance
until the last beat is the only beat: `Nhar!` is one stressed syllable and carries everything.
Where an instruction is needed, the imperative puts an unstressed particle in front of a stressed
final verb, so `Ta nurkh.` delivers *get down* in two beats with the information on the second.
The language that cannot front-load its meaning answered by making the sentence one word long.
