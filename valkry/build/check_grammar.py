"""Every Valkry form and line in the built grammar: unknown words, and lines the checker refuses."""
import io,os,re,sys,collections
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../source/checker')); import v2,lexicon
t=io.open(sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'../GRAMMAR.md'),encoding='utf-8').read(); unk=collections.defaultdict(list); bad=[]; n=0; part=''
for k,l in enumerate(t.split('\n'),1):
    if l.startswith('#'): part=l
    c=re.findall(r'`([^`]+)`',l)
    m=re.match(r"^    (?! )([^\"|→\[]+?)(?:\s{2,}.*)?$",l)
    if m and not re.match(r'^[a-z ,/.]+$',m.group(1)) : c.append(m.group(1))
    for x in c:
        if re.search(r'[/ʔɾ*=(]|^-|-$|^[A-Z ,\']+$|[+→]|\.md|V$',x): continue
        for w in v2.toks(x):
            if not v2.classes(w) and not v2.classes(w.lower()): unk[w].append(k)
        if re.search(r'[.!?]$',x) and x[0].isupper() and ' ' in x:
            n+=1; f=v2.bad(v2.validate(x,'talk'))
            if f and not any('UNKNOWN' in y for y in f): bad.append((k,x,f[0][:80]))
print(n,'lines tried'); print('unknown:',dict(unk)); [print(b) for b in bad]
