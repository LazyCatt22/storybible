from rules import *; from data import *; from samples import *; from chk import ROOTS
import json
GL=dict(gl); GL.update({'tark':'the ground underfoot','thalk':'the foot','thurk':'to hate'})
SH=RULES['shares']
def tbl(rows): return '\n'.join('| '+' | '.join(map(str,r))+' |' if r!='-' else '|'+'---|'*len(rows[0]) for r in rows)
def samp(L):
    w=SAMPLES[L]; out=[['word','meaning','word','meaning'],'-']
    h=(len(w)+1)//2
    for i in range(h):
        a=w[i]; b=w[i+h] if i+h<len(w) else ''
        m=lambda x: '' if not x else '`%s`%s'%(x,'' if x in KEEP else (' *' if x in [v[0] for v in RESH.values()] else ' †'))
        out.append([m(a),GL.get(a,''),m(b),GL.get(b,'') if b else ''])
    return tbl(out)
def resh(L):
    out=[['old','new','meaning','old','new','meaning'],'-']
    it=[(o,n,g) for o,(n,l,g) in RESH.items() if l==L]; h=(len(it)+1)//2
    for i in range(h):
        a=it[i]; b=it[i+h] if i+h<len(it) else None
        out.append([f'`{a[0]}`',f'`{a[1]}`',a[2]]+([f'`{b[0]}`',f'`{b[1]}`',b[2]] if b else ['','','']))
    return tbl(out)
def grid2(L):   # vowel x ending
    R=RULES[L]; out=[['last vowel']+['-'+e for e in R['end']],'-']
    for i,v in enumerate(R['vowels']): out.append([f'**{v}**']+[3+(i+j)%5 for j in range(len(R['end']))])
    return tbl(out)
def gridm(L):
    R=RULES[L]; out=[['middle']+['-'+e for e in R['end']],'-']
    for i,v in enumerate(R['middle']): out.append([f'**{v}**']+[3+(i+j)%5 for j in range(len(R['end']))])
    return tbl(out)
full=collections.Counter(ending(w) for w in ROOTS) if 0 else None
import collections
cnt=collections.defaultdict(list)
for w in ROOTS:
    if w not in('sa','to'): cnt[ending(w)].append(w)
def used(n): return '; '.join('-'+e+' ('+', '.join(v)+')' for e,v in sorted(cnt.items()) if len(v)==n or (n==4 and len(v)>4))
T=open('template.md').read()
sub={'S_FIRST':samp('First'),'S_SECOND':samp('Second'),'S_THIRD':samp('Third'),
 'R_HIGH':resh('High'),'R_FIRST':resh('First'),'R_SECOND':resh('Second'),'R_THIRD':resh('Third'),
 'G_HIGH':grid2('High'),'G_FIRST':grid2('First'),'G_SECOND':gridm('Second'),'G_THIRD':gridm('Third'),
 'FULL4':used(4),'FULL3':used(3),
 'KEEP_H':', '.join('`%s`'%w for w in KEEP if legal_root(w)[0]=='High'),
 'KEEP_O':', '.join('`%s`'%w for w in KEEP if legal_root(w)[0]!='High'),
 'CRESH':tbl([['old','new','meaning'],'-']+[[f'`{o}`',f'`{n}`',re.split(r'[.;]',D[o]['rest'])[0].strip()] for o,n in CRESH.items()]),
 'JSON':open('rules.json').read().strip(),'PY':open('rules_doc.py').read().strip(),'RUN':open('run.out').read().strip(),'PROVE':open('prove.out').read().strip(),
 'GLOSS':'; '.join('`%s` %s'%(w,re.split(r'[.;:]| —',D[w]['rest'])[0].strip()) for w in sorted(w for w in ROOTS if w in D and w not in('sa','to'))),
 'NR':str(len(RESH)),'NC':str(len(CRESH)),'NK':str(len(KEEP)),
 'TAKEN':', '.join(sorted({w for w in ROOTS}|set(CRESH.values())|set(WORN)|set(NUMS)|set(FOSS)|{f for f in D if not f.startswith('-') and not f.endswith('-') and f not in RESH and f not in CRESH},key=str.lower)),
 'RETIRED':', '.join(sorted(list(RESH)+list(CRESH)))}
for k,v in sub.items():
    assert '{{'+k+'}}' in T,k; T=T.replace('{{'+k+'}}',v)
assert '{{' not in T, T[T.index('{{'):][:40]
open('/home/user/storybible/valkry/source/01-sound.md','w').write(T)
print(len(T.split('\n')),'lines')
