# Makes the public copy of website 1 for GitHub Pages: python3 build_github.py OUT
# Left out: the admin, papers and manuals by other makers, real people's emails, and pages about student work.
import time,re,json,gzip,base64,os,shutil,sys,pymupdf
S='/home/claude/one/';O=sys.argv[1].rstrip('/')+'/'
for n in os.listdir(O) if os.path.isdir(O) else []:
    if n!='.git': (shutil.rmtree if os.path.isdir(O+n) else os.remove)(O+n)
shutil.copytree(S,O,dirs_exist_ok=True,ignore=shutil.ignore_patterns('admin.html','admin.js','home.html','edit.js','manuals.json','cut-data.js','selfie_*','mediapipe*','photo.js','__pycache__'))
rd=lambda f:open(O+f,encoding='utf8').read()
def wr(f,t): open(O+f,'w',encoding='utf8').write(t)
def sub(t,a,b,n=1):
    assert t.count(a)>=1,a; return t.replace(a,b) if n==0 else t.replace(a,b,n)
d=rd('data.js');DOCS=json.loads(d[d.find('window.DOCS=')+12:].strip().rstrip(';'))
C=re.compile(r'(?i)(com+ents? on (assign|home)|assign\w* [\w ,&-]*com+ent|solution|course evaluation)');gone={i:r for i,r in enumerate(DOCS) if C.search(r[1]) or re.search(r'fall12/cs580/notes/(D08Assignment2|D07AndroidConcurrency)|fall10/cs696/notes/Animation',r[0])};keys={r[0] for r in gone.values()}
# 1. the lectures about student work: page text, search text and PDF pages
for h in range(13):
    f=f'files/c/h{h}.json';j=json.loads(rd(f));k=keys&set(j)
    if k:
        for x in k: del j[x]
        wr(f,json.dumps(j,ensure_ascii=False))
mp=json.loads(rd('files/c/map.json'));by={}
for r in gone.values():
    if r[0] in mp: k=mp.pop(r[0]);by.setdefault(f'files/c/{r[2]}-{k[0]}.pdf',[]).append(k[1:])
wr('files/c/map.json',json.dumps(mp))
for f,l in by.items():
    p=pymupdf.open(S+f);W=p[0].rect
    for a,c in l:
        for q in range(a,a+c): w=p[q].rect;p.delete_page(q);p.new_page(q,w.width,w.height)
    p.save(O+f,garbage=4,deflate=True);p.close()
for n in range(4):
    f=f'text-{n}.js';t=rd(f);m=re.search(r'"(H4s[^"]+)"',t);s=gzip.decompress(base64.b64decode(m[1])).decode();k=s.index('\n');ids=json.loads(s[:k]);b=s[k+1:].split('\x1d');ch=0
    assert len(ids)==len(b),(n,len(ids),len(b))
    for i,x in enumerate(ids):
        if (x[0] if isinstance(x,list) else x) in gone: b[i]='\f'.join('' for _ in b[i].split('\f'));ch=1
    if ch: wr(f,t[:m.start(1)]+base64.b64encode(gzip.compress((s[:k+1]+'\x1d'.join(b)).encode(),9)).decode()+t[m.end(1):])
for i in gone: DOCS[i][1]='Assignment solution'
i=d.find('window.DOCS=');wr('data.js',d[:i]+'window.DOCS='+json.dumps(DOCS,ensure_ascii=False,separators=(',',':'))+';\n')
# 2. the library: no manuals by other makers, no data sets with real people's addresses
L=json.loads(rd('files/list.json'));out=[r for r in L if r[1]=='manuals' or re.search('SpamAssassin|itcont_2016',r[0])]
for r in out:
    if len(r)>5 and str(r[5]).startswith('files/'): os.remove(O+r[5])
wr('files/list.json',json.dumps([r for r in L if r not in out],ensure_ascii=False))
s=rd('site.js')
s=sub(s,", part('manuals', 'Reference manuals', 'Manuals he kept close at hand for his students', '485 pages')",'');s=sub(s,"'100 files'",f"'{sum(r[1]=='course' for r in L)-2} files'")
m=re.search(r"const LEFT = (/(?:[^/\\]|\\.)+/)i?",s);assert m,'LEFT'
s=re.sub(r"(, )manuals: \['Reference manuals', '[^']*'\]",'',s,count=1)
wr('site.js',s)
# 3. not in search engines yet, and no way into an admin that is not here
pass
shutil.copy(O+'right.jpg',O+'left.jpg')  # the SDSU seal needs the university's permission
wr('files/c/where.json','{}')
os.remove(O+'files/main.json')
# 4. readable files go in source/, and the visitor's copy is built from them by the project's own command
import subprocess
K='/home/claude/kit/'
os.makedirs(O+'source/site');os.makedirs(O+'source/admin')
CODE=['site.js','world.js','kit.js','mix.js','live.js','rule.js','page.js','fonts.js','index.html','page.html']
for f in CODE: shutil.move(O+f,O+'source/site/'+f)
for f in ('admin.html','admin.js','edit.js','photo.js','cut-data.js','selfie_segmentation.js','selfie_segmentation_solution_simd_wasm_bin.js','mediapipe-LICENSE.txt'): shutil.copy(S+f,O+'source/admin/'+f)
A=O+'source/admin/admin.js';a=open(A,encoding='utf8').read()
a=sub(a,"return '/_blob/' + (await assets.upload(ownBlob(blob))).id;","const r = await assets.upload(ownBlob(blob)); return r.href || '/_blob/' + r.id;")
for x in (r"/^\/_blob\//.test(",r"/^\/_blob/.test("): a=sub(a,x,r"/^\/_blob\/|\/object\/public\/website\//.test(",0)
open(A,'w',encoding='utf8').write(a)
shutil.copytree(K,O,dirs_exist_ok=True,ignore=shutil.ignore_patterns('node_modules','__pycache__'))
if os.environ.get('ADDRESS'):
    w=json.loads(rd('source/website.json'));w['address']=os.environ['ADDRESS'];wr('source/website.json',json.dumps(w,indent=2,ensure_ascii=False)+'\n')
os.symlink('/tmp/min/node_modules',O+'node_modules')
print(subprocess.run(['node','tools/build.mjs'],cwd=O,capture_output=True,text=True,check=True).stdout)
os.remove(O+'node_modules')
print('left out',len(gone),'lectures,',len(out),'library files')
