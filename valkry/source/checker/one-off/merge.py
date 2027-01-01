# -*- coding: utf-8 -*-
"""Merges the five word files into valkry/source/words-merged.json.
1 drops the second word for one meaning and puts the kept word in its place in every example;
2 moves tools from the ending -lekh to -rel; 3 reshapes words one sound apart; 4 holds back words
that wait on the author. Deterministic: run it again and it gives the same list."""
import json,re,io,os,sys,collections,itertools,random
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'..'); sys.path.insert(0,os.path.join(H,'sound')); import rules
F=['3-verbs','4-home','5-world','6-work','7-mind']; E=[]
for f in F:
    for e in json.load(io.open(os.path.join(D,'words',f+'.json'),encoding='utf-8')): e['file']=f; E.append(e)
DROP=dict(x.split(':') for x in '''renask:enik erisak:rasit nallun:radak hasithik:suvvalm mathavvorm:thonnalm tarherk:krad muklansh:dund duklursh:doskork
dunnol:saggalm dugaggon:gaggam kedasik:sanithast mogrulsh:moggun alimak:thelis hagrelk:guglalth rivilis:ilinit kukrenth:nuhoddal hukrurd:gugrorsh
hukralth:kathrark kaskalsh:kathrark nomuggun:mudrulsh vannam:toddan mugrelth:maggal nalovvun:onnulm krendtolsh:tolshkrelk gaskonth:vonnon ummarm:kosammal
gosavvun:thaddalm halommon:tuddun silatast:mirilat lestortark:storthalk helamit:anavik nalkrev:krarnkar kenadit:taddum gathlekh:lammurm mugrunsh:duskonth
hoklalsh:honsh hunonnurm:huvvartronth gammulm:mollarm makitisk:kinis sivit:ommom nustelk:linist sunustelk:sulinist rilik:lirisk glonshrel:kethik
talitanth:suldovval lisadat:solannan haklensh:lokronsh sovullalm:viladis tansh:nestalth lavinit:hilis amilit:kisak lotrurk:moskenth helimast:velanis
gadonnarm:sivathit ninakkar:nirathiskar davvon:keveris teskand:togrorsh hollal:lumallorm humaddal:mallam nogrursh:guddorm vamikanth:muskurd sakoganth:kethinak
kothrursh:gaskensh tirithak:riris husunnulm:hilathis itik:mimit nisivisk:hinimak silirist:vilivik itisask:hatisist hothrark:gothrord hulhaskunsh:tugrursh
sethalik:thisask muskund:daggan havovvalm:hathevisk moggom:sudamman gullalm:goggum hosuddol:lothrulsh huskorsh:rasivisk tallurm:lathik mirinis:nelvallon
tikitist:tikivik tethrelk:doklenth kelisak:malidisk tuthrelth:tukrorsh vaddom:hunovval hovaggun:goskulsh maluvvalm:melathit savinisk:hekrend hadummon:thovvul
mitikisk:tasimik'''.split())
GONE={'nallom krev','velit krev'}            # a chain with a plain word beside it
HOLD={}            # strong drink was held here until the author ruled it in
BY={e['v']:e for e in E}; 
bad=[k for k in list(DROP)+list(DROP.values()) if k not in BY]; assert not bad,bad
words=lambda s:re.findall(r"[A-Za-z']+(?:-[A-Za-z']+)*",s)
def sub(s,a,b):
    def r(m):
        x=m.group(0); return b[0].upper()+b[1:] if x[0].isupper() else b
    return re.sub(r"(?<![A-Za-z'-])%s(?![A-Za-z'-])"%re.escape(a),r,s,flags=re.I)
taken=[l.strip() for l in io.open(os.path.join(D,'taken.txt'),encoding='utf-8') if l.strip()]
# a dropped root that other entries are built on keeps its place in them only by note
uses=lambda w:[e['v'] for e in E if e['v']!=w and re.search(r"(?<![A-Za-z'-])%s(?![A-Za-z'-])"%w,e.get('from','') or '')]
orphans={w:[u for u in uses(w) if u not in DROP] for w in DROP}; orphans={k:v for k,v in orphans.items() if v}
rename=dict(DROP)

TOOL={'hoddulekh':('hoddulrel','`hoddul` (to serve) + `-rel`'),'rasilekh':('rasivrel','`rasivisk` (to sweep) + `-rel`, worn')}
for w,(n,fr) in TOOL.items(): BY[w]['from']=fr; rename[w]=n; BY[w]['v']=n; BY[w]['layer']='built'
keep=[e for e in E if e['v'] not in DROP and e['v'] not in GONE and e['v'] not in HOLD]
for a,b in DROP.items():               # the kept word takes on every part of speech the pair had
    k=BY[b]; have=re.split(r'[,/ ]+',k['pos'].strip()); k['pos']=', '.join(dict.fromkeys(have+[x for x in re.split(r'[,/ ]+',BY[a]['pos'].strip()) if x not in have]))
    k.setdefault('more',[]).append({'ex':BY[a]['ex'],'gl':BY[a]['gl'],'en':BY[a]['en']})
def rewrite(a,b):
    for e in keep:
        e['ex']=sub(e['ex'],a,b)
        for m in e.get('more',[]): m['ex']=sub(m['ex'],a,b)
        for k in ('from','note'):
            if e.get(k): e[k]=sub(e[k],a,b)
for a,b in rename.items(): rewrite(a,b)
# ruled by the author: the mother's side and the father's side are named apart. The sister of a mother
# and the brother of a father keep the two old roots, which already echo ommal and thaddun.
def setm(v,m,note): e=next(x for x in keep if x['v']==v); e['m']=m; e['note']=note
setm('sadommun',"an aunt on the mother's side, a mother's sister","The father's sister is `thasovvon`.")
setm('kothaddal',"an uncle on the father's side, a father's brother","The mother's brother is `mosovvon`.")
for v,m,fr,ex,gl,en in (
 ('mosovvon',"an uncle on the mother's side, a mother's brother",'worn from `ommal` (mother) + `sovvon` (sibling)',"Da ve' mosovvon ma kelivit krev khe, ma noth en kelivit telik.","of me mother's.brother all joke know BUT all night one joke speak","My uncle knows every joke there is, but he tells the same one every night."),
 ('thasovvon',"an aunt on the father's side, a father's sister",'worn from `thaddun` (father) + `sovvon` (sibling)',"Da ve' thaddun mu nhar ve dreld khe, da ve' thasovvon sa na dreld.","of me father none enemy PAST fear BUT of me father's.sister he NOW fear","My father never feared an enemy, but he's afraid of my aunt.")):
    keep.append(dict(v=v,pos='n.',m=m,layer='built',reg='common',**{'from':fr},note='',ex=ex,gl=gl,en=en,file='4-home'))
# ---- words one sound apart
base=[w for w in taken if rules.layer(w)]
roots=[e for e in keep if e['layer']!='built' and ' ' not in e['v']]
allforms=lambda:{w.lower() for w in taken}|{e['v'].lower() for e in keep}
builton=collections.Counter(w for e in keep for w in set(words(e.get('from') or '')))
try:
    import wordfreq; eng=lambda w:wordfreq.zipf_frequency(w,'en')>=1.5
except ImportError: eng=lambda w:False
AB='abcdefghijklmnopqrstuvwxyz'
def nearenglish(w):       # one letter from a common English word
    return any(wordfreq.zipf_frequency(w[:i]+c+w[i+1:],'en')>=3.4 for i in range(len(w)) for c in ['']+list(AB))
CRUDE=re.compile('hagg|lund|gand|rand|chut|bhos|gaand|tatti|haram|mut|kutt|shit|fuk|fuc|dik|cok|kok|pis|tit|cum|kum|sex|rap|nig|fag|hak[lr]')
def variants(w,e):
    """near spellings in the same people: one sound moved twice, so the shape and weight are kept"""
    s=rules.sounds(w); L=rules.layer(w); R=rules.RULES[L]; V=rules.V
    mid=R.get('middle',[]); cons=sorted(set(c for c in R['begin'] if c)|{m for m in mid if len(m)<3}); vow=[v for v in R['vowels'] if len(v)==1]
    idx=[i for i in range(len(s))]
    for i,j in itertools.combinations(idx,2):
        for a in (vow if s[i] in V else cons):
            for b in (vow if s[j] in V else cons):
                if a==s[i] or b==s[j]: continue
                t=s[:]; t[i]=a; t[j]=b
                if i and s[i-1]==s[i]: t[i-1]=a
                if j and s[j-1]==s[j] and s[j] not in V: t[j-1]=b
                x=''.join(t)
                if rules.legal_root(x)[:2]==(L,True): yield x
def twins_of(w,pool): return [x for x in pool if x!=w and rules.twins(w,x)]
pool=[w for w in base]+[e['v'] for e in roots]
pairs=[(a,b) for a,b in itertools.combinations(sorted(set(pool)),2) if rules.twins(a,b)]
newset={e['v']:e for e in roots}; fix={}
load=collections.Counter(x for p in pairs for x in p)
PET={'duvvurm','hannorm','krorn','nuvh','kruvh'}
def weight(w): return (w not in newset, w in PET, builton[w], -load[w], len(w)*-1)
changed=[]
for a,b in pairs:
    a2,b2=fix.get(a,a),fix.get(b,b)
    if not rules.twins(a2,b2): continue
    if 'nuvh' in (a,b): continue        # a shadow; the old word it sits near is never in the same place
    w=min((x for x in (a,b) if x in newset and x not in fix),key=weight,default=None)
    if not w: continue
    forms=allforms()|set(fix.values())|set(DROP)|{e['v'] for e in E}; cur=[fix.get(x,x) for x in pool]; ends=collections.Counter(rules.ending(x) for x in cur if rules.layer(x))
    opts=sorted(set(variants(w,newset[w]))); random.Random(w).shuffle(opts)   # no run of words on one opening
    for x in opts:
        if x.lower() in forms or rules.misread(x) or eng(x) or nearenglish(x) or CRUDE.search(x) or ends[rules.ending(x)]>=4 or twins_of(x,cur): continue
        fix[w]=x; changed.append((w,x,newset[w]['m'])); break
for a,b in fix.items():
    newset[a]['v']=b; newset[a]['was']=a; rewrite(a,b)
if __name__=='__main__':
    if os.path.exists(os.path.join(D,'words-extra.json')) and '--again' not in sys.argv:
        sys.exit('The merged list has been corrected by hand since (fixes.json, finish.py). Running this would undo that. Pass --again if you mean it.')
    print('from',len(E),'kept',len(keep),'| dropped for a double',len(DROP),'| held',list(HOLD),'| chains removed',len(GONE))
    print('pairs one sound apart before',len(pairs),'| words reshaped',len(changed))
    pool=base+[e['v'] for e in roots]; left=[(a,b) for a,b in itertools.combinations(sorted(set(pool)),2) if rules.twins(a,b) and not(a in base and b in base)]
    print('pairs left that involve a new word',len(left),left[:12])
    dup=[k for k,n in collections.Counter(e['v'].lower() for e in keep).items() if n>1]; print('duplicates',dup)
    ends=collections.Counter(rules.ending(x) for x in pool); print('endings over four',{k:n for k,n in ends.items() if n>4})
    io.open(os.path.join(D,'words-merged.json'),'w',encoding='utf-8').write(json.dumps(keep,ensure_ascii=False,indent=0)+'\n')
    print('sample of reshaped:',changed[:14])
