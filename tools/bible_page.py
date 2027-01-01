"""Builds the web copy of the story bible: index.html, with its pictures as separate files in img/.
Usage: python3 tools/bible_page.py OUTDIR      (OUTDIR outside the repo)
Picture files are named by their content, so a name that is already on the page has not changed."""
import io,json,re,base64,hashlib,os,sys
OUT=sys.argv[1]; os.makedirs(os.path.join(OUT,'img'),exist_ok=True); SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','story_mindmap.html')
s=io.open(SRC,encoding='utf-8').read(); i=s.index('const DEFAULTS=')+15; d,n=json.JSONDecoder().raw_decode(s[i:]); h,t=s[:i],s[i+n:]; F={}
ver=hashlib.md5(s[i:i+n].encode()).hexdigest()[:8]
def w(o):
    for k,v in (o.items() if isinstance(o,dict) else enumerate(o)):
        if isinstance(v,(dict,list)): w(v)
        elif isinstance(v,str) and v.startswith('data:image/'):
            m=re.fullmatch(r'data:image/(\w+);base64,([A-Za-z0-9+/=]+)',v); b=base64.b64decode(m[2]); f='img/%s.%s'%(hashlib.md5(b).hexdigest()[:10],{'jpeg':'jpg'}.get(m[1],m[1])); open(os.path.join(OUT,f),'wb').write(b); F[f]=len(b); o[k]=f
w(d)
# a saved browser copy belongs to the version of the bible it was made from
assert t.count("'sb9'")==3; t=t.replace("'sb9'","'sb9-%s'"%ver)
a='</title>'; assert h.count(a)==1
h=h.replace(a,a+'\n<meta name="claude:search" content="The story bible of a science-fiction saga: its characters, houses, peoples, places, languages, timeline and open questions. Read and search the entries from a side menu. Also called the story mindmap.">')
out=h+json.dumps(d,ensure_ascii=False,separators=(',',':'))+t; io.open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(out); print(len(out.encode())//1024,'KB',len(F),'images',sum(F.values())//1024,'KB',max(F.values())//1024,ver); print(json.dumps(sorted(F)))
