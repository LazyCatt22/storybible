from tts import say1
from samples import *; from data import *; from chk import ROOTS
from rules import legal_root
import re,collections
def hear(p):
    p=re.sub('[ˈˌː]','',p).replace('ɝ','ɜɹ').replace('ɚ','əɹ').replace('ɜ','ɜ')
    n=len(re.findall('aɪ|eɪ|oʊ|[aæɑɛɪiɔʌʊuəɜɐᵻ]',p))
    if p[0]=='ɹ' or re.search('[ɪᵻ]',p): return 'Third'
    if re.search('(l|ɹ|n|ɜ)(k|d|ʃ)$|(l|n)θ$',p): return 'First'
    if n>1 and re.search('(m|n|l)$',p): return 'Second'
    return 'High'
if __name__=='__main__':
    S=[(w,L) for L,ws in SAMPLES.items() for w in ws]
    for nm,T in(('75 samples',S),('24 blind',BLIND),('all roots',[(w,legal_root(w)[0]) for w in ROOTS if legal_root(w)[1]])):
        bad=[(w,L,hear(say1(w)),say1(w)) for w,L in T if hear(say1(w))!=L]
        print('VOICE',nm,len(T)-len(bad),'of',len(T),bad)
