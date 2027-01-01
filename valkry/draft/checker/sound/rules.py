import json, re
RULES = json.loads(r'''
{
 "digraphs": ["kh","th","sh","vh","nh","rr","ae","uu"],
 "vowels": ["a","e","i","o","u","ae","uu"],
 "shares": ["3 Verbs","4 Home","5 World","6 Work","7 Mind"],
 "High": {
   "begin": ["","d","dr","g","h","k","kh","kr","l","m","n","nh","s","sk","t","th","v","vh"],
   "begin_closed": {"sh":["shurn"], "nh":["nhar"]},
   "vowels": ["a","e","o","u"],
   "vowels_closed": {"ae":["vael"], "uu":["thuun","korvuun"]},
   "end": ["r","n","l","d","k","kh","th","sh","v","vh","rn","ln","rth"],
   "end_closed": {"rr":["norr"], "nn":["drenn"]},
   "shape": "B V E"
 },
 "First": {
   "begin": ["","t","k","d","g","h","s","n","l","th"],
   "begin_cluster": ["gr","kr","dr","tr","thr","kl","gl","sk","st"],
   "light": ["t","k","d","g","h","s","n","l","m"],
   "vowels": ["a","e","o","u"],
   "end": ["lk","rk","ld","rd","nd","lth","nth","lsh","rsh","nsh"],
   "shape": "B V E | light V cluster V E"
 },
 "Second": {
   "begin": ["","m","n","l","d","g","h","k","t","v","s","th"],
   "light": ["t","k","d","g","h","s","n","l","m"],
   "middle": ["mm","nn","ll","vv","dd","gg"],
   "vowels": ["a","o","u"],
   "end": ["m","n","l","rm","lm"],
   "shape": "B V middle V E | light V B V middle V E"
 },
 "Third": {
   "begin": ["","r","t","k","s","v","l","n","d","h","m","th"],
   "middle": ["t","k","s","v","l","r","n","d","m","th"],
   "vowels": ["i","e","a"],
   "end": ["s","t","k","sk","st"],
   "needs": "an i somewhere, or r at the front",
   "shape": "B V middle V E | B V middle V middle V E",
   "one_syllable_exception": ["rulth"]
 }
}
''')
V = set(RULES["vowels"])
HI, FI, SE, TH = (RULES[x] for x in ("High","First","Second","Third"))

def sounds(w):
    """Spelling to sounds. nh is one sound only at the head of a word."""
    w, out, i = w.lower().replace("-", "").rstrip("'"), [], 0
    while i < len(w):
        two = w[i:i+2]
        if two in RULES["digraphs"] and not (two == "nh" and i): out.append(two); i += 2
        else: out.append(w[i]); i += 1
    return out

def frame(w):
    """[consonants, vowel, consonants, vowel, ... , consonants] as strings."""
    out, run = [], ""
    for s in sounds(w):
        if s in V: out += [run, s]; run = ""
        else: run += s
    return out + [run]

def layer(w):
    """Which people a word is heard as. Four questions, asked in this order."""
    f = frame(w)
    if len(f) < 3: return None
    vs, end = f[1::2], f[-1]
    if f[0] == "r" or "i" in vs:                                    return "Third"
    if end in FI["end"]:                                            return "First"
    if len(vs) > 1 and f[-3] in SE["middle"] and end in SE["end"] \
       and not set(vs) - set(SE["vowels"]):                         return "Second"
    return "High"

def legal_root(w):
    """(layer, True/False, reason). Tests an unbuilt word against its own layer's shapes."""
    L, f = layer(w), frame(w)
    if L is None: return (None, False, "no vowel")
    vs, n = f[1::2], len(f)//2
    bad = lambda why: (L, False, why)
    if L == "Third":
        if w in TH["one_syllable_exception"]: return (L, True, "listed")
        if n not in (2, 3): return bad("Third roots have two or three syllables")
        if f[0] not in TH["begin"]: return bad("beginning " + f[0])
        if any(m not in TH["middle"] for m in f[2:-1:2]): return bad("middle")
        if set(vs) - set(TH["vowels"]): return bad("vowel")
        if f[-1] not in TH["end"]: return bad("ending")
        return (L, True, "") if "i" in vs or f[0] == "r" else bad("needs i or r-")
    if L == "First":
        if set(vs) - set(FI["vowels"]): return bad("vowel")
        if n == 1: return (L, True, "") if f[0] in FI["begin"]+FI["begin_cluster"] else bad("beginning " + f[0])
        if n == 2: return (L, True, "") if f[0] in FI["light"] and f[2] in FI["begin_cluster"] else bad("two-syllable shape")
        return bad("First roots have one or two syllables")
    if L == "Second":
        if n == 2: return (L, True, "") if f[0] in SE["begin"] else bad("beginning")
        if n == 3: return (L, True, "") if f[0] in SE["light"] and f[2] in SE["begin"] and f[2] else bad("shape")
        return bad("Second roots have two or three syllables")
    if n != 1: return bad("High roots have one syllable; longer High words are built")
    ok = f[0] in HI["begin"] or w in HI["begin_closed"].get(f[0], [])
    ok &= vs[0] in HI["vowels"] or w in HI["vowels_closed"].get(vs[0], [])
    ok &= f[-1] in HI["end"] or w in HI["end_closed"].get(f[-1], [])
    return (L, bool(ok), "" if ok else "shape")

BEGIN = set(HI["begin"]+FI["begin"]+FI["begin_cluster"]+SE["begin"]+TH["begin"]+["sh"])
CLOSE = set(HI["end"]+FI["end"]+SE["end"]+TH["end"]+["rr", "nn", ""])
def legal_built(w):
    """A compound, a worn word or an old name: every seam must split into a legal
    ending and a legal beginning, and the word must close on a consonant (or -y)."""
    for piece in w.lower().rstrip("'").split("-"):
        if piece.endswith("y"): piece = piece[:-1] + "e"; openok = True      # the collective
        else: openok = w.endswith("'")        # ve', du'
        f = frame(piece)
        if len(f) < 3 or f[0] not in BEGIN: return False
        if f[-1] not in CLOSE or (f[-1] == "" and not openok): return False
        for run in f[2:-1:2]:
            s, i, cons = run, 0, []
            cons = sounds(run) if run else []
            if not cons: return False
            if not any("".join(cons[:k]) in CLOSE and "".join(cons[k:]) in BEGIN
                       and cons[k:] for k in range(len(cons))): return False
    return True

def ending(w):
    """What the limit of four counts: from the last vowel in a one-syllable word,
    from the last vowel but one in a longer word."""
    f = frame(w)
    return "".join(f[1:]) if len(f) == 3 else "".join(f[-4:])

def owner(w):
    """Which of the five word-building shares may coin this root."""
    L, f = layer(w), frame(w)
    R = RULES[L]
    if L in ("High","First"): n = R["vowels"].index(f[-2]) + R["end"].index(f[-1])
    else: n = R["middle"].index(f[-3]) + R["end"].index(f[-1])
    return 3 + n % 5

def twins(a, b):
    """True if two words differ by one sound: changed, added or dropped."""
    a, b = sounds(a), sounds(b)
    if a == b or abs(len(a)-len(b)) > 1: return False
    if len(a) == len(b): return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b): a, b = b, a
    return any(b[:i]+b[i+1:] == a for i in range(len(b)))

def misread(w):
    """Spellings an English voice is known to read wrongly. Applies to new words only."""
    w, out = w.lower(), []
    if w[:2] in ("vh", "nh"):            out.append("opens on vh or nh: the letters get spelled out")
    if re.search("g[ei]", w):            out.append("g before e or i: said as j")
    if re.search("[ai](?!th|sh|kh|vh)[^aeiou]e", w): out.append("i or a, one consonant, e: the first vowel goes long")
    if re.search("[ao]lk$|ol(d|th|m)", w): out.append("the l goes silent or the o goes long")
    if w.endswith("as"):                 out.append("final -as: said with a z")
    return out
