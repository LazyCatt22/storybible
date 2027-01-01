import re,sys
sys.path.insert(0,'/tmp/claude-0/s/069514039856/scratchpad/sound01/lib')
T=open('/home/user/storybible/valkry/archive/v1/DICTIONARY.md').read()
body=T.split('## The words',1)[1].split('## Set phrases',1)[0]
D={}
for m in re.finditer(r'^\*\*(.+?)\*\* — \*(.+?)\*(.*)$',body,re.M):
    f,p,r=m.groups()
    D[f]=dict(pos=p,rest=r.strip(),att='Attested' in r, reg=next((x for x in('High, ancient','High','Sacred','Common','Grammatical') if re.search(r'\*'+x+r'[.,]',r)),'-'))
