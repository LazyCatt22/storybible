import re
s=open('data.py').read(); t=open('samples.py').read()
def root(o,n,line=None):
    global s
    s,c=re.subn(r"(?m)^(R=''')?"+o+r' \w+ ',lambda m:(m.group(1) or '')+o+' '+n+' ',s); assert c==1,(o,c)
for o,n in {'vhakh':'nal','vhend':'mun','kurd':'klurd','gurth':'skalth','nard':'tronth','dolth':'haggulm','mulk':'nallom','drolk':'tirik','nerk':'tesik','relth':'rivask','rolk':'rethak','rond':'rinat','vurd':'vikask'}.items(): root(o,n)
def rep(a,b,all=False):
    global s
    assert all or s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('dolth haggulm',"vhorn skern High a ship\ngelth trenth First a shield\nkolth stulth First the head\ndolth haggulm")
rep('tagrolth a','loskalth a'); rep('visenat','visanat'); rep('resinek','resinak'); rep('selikas','selikast')
rep('grolhar','skalhar',True); rep('grolkar','skalkar')
rep("vadkar vakkar'''","vadkar vakkar\nvhornkhar skernkhar'''")
open('data.py','w').write(s)
for a,b in {'krold':'klurd','grolth':'skalth','tagrolth':'loskalth','rinek':'rinat','selikas':'selikast','desik':'tesik','tirek':'tirik','vikesk':'vikask','rivesk':'rivask','visenat':'visanat','haggolm':'haggulm','dehen':'dekken','davekh':'davvekh','rethas':'rethak'}.items():
    t,c=re.subn(r'\b'+a+r'\b',b,t); print(a,c,end=' ')
open('samples.py','w').write(t)
