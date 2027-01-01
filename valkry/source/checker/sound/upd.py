import re
s=open('data.py').read()
ch={'halth':'thush','venth':'mev','vonth':'sul','gelk':'krev','khald':'skov','kalth':'drud','nolth':'thern','tolk':'lurth',
'sarth':'skarsh','geld':'holth','vhelk':'dorsh','nard':'throlk','ralk':'klonth','kheld':'hulth','thurd':'drunsh','gond':'hanth','dorth':'trand','vorkh':'glenth','thokh':'glonsh','merk':'thersh','nurd':'kland','vend':'grald','vand':'drond',
'dolth':'haggolm','kelth':'tunnorm','larth':'vallon','nulth':'naggul','murth':'gummal','kelk':'tivast','rolk':'rethas','nerk':'desik','drolk':'tirek'}
for o,n in ch.items():
    s,c=re.subn(r'(?m)^(R=\'\'\')?'+o+r' \w+ ',lambda m:(m.group(1) or '')+o+' '+n+' ',s); assert c==1,(o,c)
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('dolth haggolm','nelk helsh First the eye\nvulth gulsh First the throat\ndolth haggolm')
rep('tikisat dice','tarikit dice'); rep('serimat good','visenat good'); rep('seliket a','selikas a')
rep('drentolk drentokh','drentolk drenlurth')
rep('gelkgath kovgath','gelkgath krevgath'); rep('gelkthend kovend','gelkthend krevend'); rep('tevikvhen','tivastvhen'); rep('nutevik','nutivast'); rep('nugelk nukov','nugelk nukrev')
rep('drostend kovend','drostend krevend')
open('data.py','w').write(s)
