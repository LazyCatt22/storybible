import re
s=open('data.py').read()
for o,n in {'kheld':'lunth','geld':'grunth','nelk':'nelsh','tulk':'trulk'}.items():
    s,c=re.subn(r'(?m)^'+o+r' \w+ ',o+' '+n+' ',s); assert c==1
open('data.py','w').write(s)
