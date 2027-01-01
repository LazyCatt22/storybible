from tts import say1
from samples import *; from data import *; import re
ws=[v[0] for v in RESH.values()]+[w for _,w,_ in NS]+KEEP+list(CRESH.values())+WORN+['kuln']+NUMS+FOSS
for w in dict.fromkeys(ws):
    p=say1(w); fl=re.findall('aɪ|eɪ|iː|oʊ|juː|uː|z|ʒ|aʊ|ɔɪ|tʃ|dʒ',p)
    if fl or ('l' in w and 'l' not in p): print(w,p,fl)
print('--')
for w in 'rinik tirik tirak tirisk vikask vikitt rivask visanat detik lesik lessik tesik desit desisk nesisk haggulm skalth loskalth skalhar skalkar tronth khahr kahr hhar hahr xar chhar khhar ghar harr kharr qar rinas rinat tirast hirast fehn nesk tamisk'.split(): print(w,say1(w),end='; ')
