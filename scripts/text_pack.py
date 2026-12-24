"""Every word of every file, page by page, for the search. Private-looking lines are taken out here, before anything is packed."""
import json,re,html,gzip,os,subprocess,base64,unicodedata,sys
O='/home/claude/one/'
D,C=json.loads(subprocess.check_output(['node','-e','global.window={};require("/home/claude/one/data.js");console.log(JSON.stringify([window.DOCS,window.COURSES]))']))
LEFT=re.compile(r" fn$|solution|course evaluation|^search course web|^register as|license$|^copyright|^(oodp ?[-:] ?)?lecture notes(,.*)?$|^assignments(,.*)?$|^(oodp: |.* - )?(assignments|lecture notes)$",re.I)
Q={'\u2018':"'",'\u2019':"'",'\u201c':'"','\u201d':'"','\u2013':'-','\u2014':'-','\u2026':'...','\ufb01':'fi','\ufb02':'fl','\ufb00':'ff','\ufb03':'ffi','\ufb04':'ffl','\u2022':' ','\u00a0':' ','\u2212':'-','\u2192':'->','\u00ad':''}
def norm(t):
    t=''.join(Q.get(c,c) for c in t)
    if any(ord(c)>255 for c in t): t=''.join(c if ord(c)<256 else (unicodedata.normalize('NFKD',c).encode('latin1','ignore').decode('latin1') or ' ') for c in t)
    t=re.sub(r'[\x00-\x1f\x7f-\x9f]+',' ',t)
    t=re.sub(r'Copyright ?(\(c\)|©|&copy;)?,? ?(\d{4} )?(All rights reserved\.? ?)?.{0,260}?(copyright on this document\.?|defines? the copyright.{0,20}document\.?)','',t,flags=re.I)
    return re.sub(r'\s+',' ',t).strip()
T=lambda h:html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>',' ',h,flags=re.S)))
PRIV=[('token',re.compile(r'\b(hf_[A-Za-z0-9]{16,}|sk-[A-Za-z0-9_-]{16,}|AKIA[A-Z0-9]{12,}|gh[pousr]_[A-Za-z0-9]{20,}|AIza[A-Za-z0-9_-]{20,})')),('ssn',re.compile(r'(?<![\d.-])\d{3}-\d{2}-\d{4}(?![\d-])')),('zoom',re.compile(r'\S*zoom\.us/\S+|meeting id:? ?[\d ]{9,}|passcode:? ?\S+',re.I)),('redid',re.compile(r'red ?id:? ?\d{9}',re.I)),('email',re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.-]+'))]
H={}
for f in os.listdir(O+'files/c'):
    if re.match(r'h\d+\.json',f): H.update(json.load(open(O+'files/c/'+f)))
seen={k:{} for k,_ in PRIV};docs=[]
def clean(t,where):
    for k,r in PRIV:
        def f(m):
            seen[k].setdefault(m[0],where)
            return m[0] if k=='email' and re.search(r'sdsu\.edu',m[0],re.I) else ' '
        t=r.sub(f,t)
    return re.sub(r' +',' ',t).strip()
for i,x in enumerate(D):
    if LEFT.search(x[1]): continue
    if x[4]=='p' and x[2]>=0:
        P=open('/tmp/wh/txt/'+x[0]+'.txt',errors='ignore').read().split('\f')
        if len(P)>1 and not P[-1].strip(): P=P[:-1]
    elif x[0] in H: P=[T(H[x[0]])]
    else: continue
    docs.append((i,[clean(norm(p),x[0]) for p in P]))
L=json.load(open(O+'files/list.json'))
for part in('art','java','smalltalk','course'):
    w=json.load(open(O+f'files/{part}.json'))
    for it in L:
        if it[1]!=part or it[0] not in w or it[4] in('zip',): continue
        v=w[it[0]];v=v['h'] if isinstance(v,dict) else v
        if it[0].endswith('.csv') or len(v)>400000: v=v[:3000]
        docs.append(([it[0],it[3],part,it[2]],[clean(norm(T(v) if it[4]!='text' else v),it[0])]))
for k in seen: print(k,len(seen[k]),list(seen[k].items())[:12] if k!='email' else [e for e in list(seen[k])[:60]])
if '--dry' in sys.argv: sys.exit()
for f in os.listdir(O):
    if re.match(r'text-\d\.js',f): os.remove(O+f)
tot=sum(sum(map(len,p)) for _,p in docs);N=4;k=0;acc=0;part=[];out=[]
docs.sort(key=lambda d:-(d[0] if isinstance(d[0],int) else -1))
for d in docs:
    part.append(d);acc+=sum(map(len,d[1]))
    if acc>tot/N and k<N-1: out.append(part);part=[];acc=0;k+=1
out.append(part)
for n,p in enumerate(out):
    b=json.dumps([d for d,_ in p],ensure_ascii=True)+'\n'+'\x1d'.join('\x0c'.join(P) for _,P in p)
    z=base64.b64encode(gzip.compress(b.encode('utf8'),9,mtime=0)).decode()
    open(O+f'text-{n}.js','w').write('(window.TEXT=window.TEXT||[])['+str(n)+']="'+z+'"');print(n,len(p),len(b),len(z))
