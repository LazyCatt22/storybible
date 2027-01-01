# -*- coding: utf-8 -*-
"""The words the checker knows: form -> (part of speech, register).

  1. valkry/archive/v1/DICTIONARY.md, with every reshaped word moved to the form given in
     01-sound.md part 6; the old forms are dropped;
  2. the new words 01-sound.md made itself (its daggered words, numerals, fossils);
  3. every entry in valkry/source/words/*.json, by its pos field.
"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import base
DRAFT = os.path.join(H, '..')

def moves():
    md = open(os.path.join(DRAFT, '01-sound.md'), encoding='utf-8').read()
    out = {}
    for part in (md[md.index('### 6.3'):md.index('**Kept, 29')],
                 md[md.index('### 6.4'):md.index('### 6.5')]):
        for line in part.splitlines():
            c = [x.strip() for x in line.strip('|').split('|')]
            for k in range(0, len(c)-2, 3):
                if c[k].startswith('`') and c[k+1].startswith('`'):
                    out[c[k].strip('`')] = c[k+1].strip('`')
    return out
MOVES = moves()

SOUND = {'n': '''magrund dakrulk kodrelth gothrunsh naskorsh loskalth motrelsh halunnom namommal lamullan
  hollurm luggorm tovvan selikast salidak sikat keravis rilithat tarikit tirivis havisat visanat
  kuln kullum skalkar thalarsh kretark khem vos tovveth olknoth theshkar veshkrend norrvor nimmol
  summorm rinisk resinak hov-hov vesh-en-vesh''',
  'num': 'dekken deddav dettesh davvekh deddekh'}

LEX = {MOVES.get(f, f): v for f, v in base.LEX.items()}
for pos, l in SOUND.items():
    for w in l.split(): LEX[w] = (pos, 'common')

def read_pos(p):
    """a free-text pos field -> the kinds the parser uses"""
    p = (p or '').lower()
    t = set(re.findall(r'[a-z]+', p))
    out = set()
    if t & {'n', 'noun', 'state', 'measure', 'adj', 'adjective'}: out.add('n')
    if t & {'v', 'verb', 'vt', 'vi'}: out.add('v')
    if t & {'num', 'numeral'}: out.add('num')
    if t & {'name'}: out.add('name')
    if t & {'foc', 'focus', 'adv', 'adverb', 'limiter'}: out.add('foc')
    if t & {'quant', 'quantifier', 'quantity', 'amount', 'det'}: out.add('amt')
    if t & {'interj', 'interjection', 'cry', 'phrase', 'phr', 'excl'}: out.add('interj')
    return out

NEWWORDS, ODD = {}, []
def add_file(path):
    try: d = json.load(open(path, encoding='utf-8'))
    except Exception as e: ODD.append((os.path.basename(path), str(e))); return
    rows = d if isinstance(d, list) else d.get('words') or d.get('entries') or \
           [dict(v, form=k) for k, v in d.items() if isinstance(v, dict)]
    for r in rows:
        if not isinstance(r, dict): continue
        f = r.get('v') or r.get('form') or r.get('word') or r.get('w') or r.get('valkry')
        pos = r.get('pos'); pos = '/'.join(pos) if isinstance(pos, list) else pos
        k = read_pos(pos)
        if not f or not k: ODD.append((os.path.basename(path), f, pos)); continue
        NEWWORDS[f] = os.path.basename(path)
        old = set(LEX[f][0].split('/')) if f in LEX else set()
        LEX[f] = ('/'.join(sorted(k | old)), str(r.get('reg', r.get('register', 'common'))).lower())
MERGED = os.path.join(DRAFT, 'words-merged.json')
for p in ([MERGED] if os.path.exists(MERGED) else sorted(glob.glob(os.path.join(DRAFT, 'words', '*.json')))): add_file(p)
add_file(os.path.join(DRAFT, 'words-extra.json'))      # words the scenes needed, and the slang
LEX['nuvesh'] = ('n/v', LEX['nuvesh'][1])      # Ve' nuvesh: I did not stand

dic = open(base.DICT, encoding='utf-8').read()
ATTESTED = {m.group(1) for m in re.finditer(r'^\*\*(.+?)\*\* — (.*)$', dic, re.M) if 'Attested' in m.group(2)}
LOW = {k.lower(): v for k, v in LEX.items()}
def lookup(tok):
    t = tok.strip('.,!?;:—')
    for c in (t, t.lower(), t.capitalize()):
        if c in LEX: return LEX[c]
    if t.lower() in LOW: return LOW[t.lower()]
    if t in base.NAMES or t.lower() in base.NAMES_LC: return ('name', 'name')
    if t.lower().endswith('-vhen') and t.split('-')[0] in base.NAMES: return ('name', 'name')
    return (None, None)

if __name__ == '__main__':
    taken = set(open(os.path.join(DRAFT, 'taken.txt'), encoding='utf-8').read().split())
    have = {k for k in LEX if not k.startswith('-') and not k.endswith('-')}
    print(len(LEX), 'forms;', len(MOVES), 'moved;', len(NEWWORDS), 'from words/')
    print('in taken.txt and not here:', sorted(t for t in taken - have if len(t) > 3 and "'" not in t))
    print('here and not in taken.txt:', sorted(have - taken - set(NEWWORDS)))
    print('entries not understood:', ODD[:20])
