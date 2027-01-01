from tts import say1
from samples import *; from data import *; from chk import ROOTS,twins
import re,collections,itertools
ws=ROOTS+list(CRESH.values())+WORN+NUMS+[f for f in D if D[f]['att'] and f.lower() not in ROOTS and '-' not in f]+[c for c in comp if c not in CRESH]
g=collections.defaultdict(list)
for w in dict.fromkeys(ws): g[re.sub('[ˈˌ]','',say1(w))].append(w)
print('SAME TO ENGLISH VOICE',[v for v in g.values() if len(v)>1])
for w in dict.fromkeys([v[0] for v in RESH.values()]+[w for _,w,_ in NS]+KEEP+WORN+NUMS):
    p=say1(w); fl=re.findall('aɪ|eɪ|iː|oʊ|juː|uː|z|ʒ|aʊ|ɔɪ|tʃ|dʒ',p)
    if fl or ('l' in w and 'l' not in p): print('FLAG',w,p)
