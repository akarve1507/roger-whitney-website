"""Puts back the 99 files that were held for harmless reasons, in the right semester and the right order."""
import json,re,pickle,os,sys,collections,gzip,base64,subprocess,fitz
R='/home/claude/roger-whitney-website/';O=R+'data/original-site/';W='/home/claude/one/';C_=W+'files/c/'
os.chdir(R)
exec(open('scripts/pack_files.py').read().split("MIN={'schoolWork'")[0].replace("shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)",""))
src=open('scripts/build_data.py').read();ns={'re':re};exec(src[src.index('def kind(r):'):src.index("docs=[d for d in docs if not(")],ns);kind,title,order=ns['kind'],ns['title'],ns['order']
T={d['rel']:d for d in pickle.load(open('/tmp/dataeng/docs.pkl','rb'))}
raw=open('/tmp/bk11/data.raw.before-restore.js').read();CS,DS=json.loads(subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("/tmp/bk11/data.raw.before-restore.js","utf8"));console.log(JSON.stringify([window.COURSES,window.DOCS]))'],))
back=json.load(open('/tmp/back.json'));key={}
for d in DS:
    if d[2]>=0: key['/'.join(d[0].split('/')[1:3])]=d[2]
ZOOM=re.compile(r'zoom\.us|meeting id|passcode',re.I)
NAMES={'Project':'Project','Checkers':'Checkers Project','project':'Project Descriptions'}
mp=json.load(open(C_+'map.json'));H={}
for f in os.listdir(C_):
    if re.match(r'h\d+\.json',f): H[f]=json.load(open(C_+f))
mp={k:v for k,v in mp.items() if k not in set(back)}
group=collections.defaultdict(list);new=[];red=[]
for p in back:
    ci=key['/'.join(p.split('/')[1:3])];d=T[p];k=kind(p)
    if '/project/' in p or p.endswith(('project.html','Project.html','ChessProtocol.pdf')): k=2
    if 'protocol/FirstProtocol' in p: k=3
    t=title(d);fmt=p.rsplit('.',1)[1][0].lower()
    new.append([p,t,ci,k,fmt])
    if fmt=='p':
        doc=fitz.open(O+p)
        if ZOOM.search(d['text']):
            n=0
            for pg in doc:
                for x in pg.get_text('dict')['blocks']:
                    for l in x.get('lines',[]):
                        s=''.join(q['text'] for q in l['spans'])
                        if ZOOM.search(s) or re.search(r'\b\d{3} \d{3,4} \d{3,4}\b',s): 
                            for q in l['spans']:
                                if ZOOM.search(q['text']) or re.search(r'\d{3} \d{3,4} \d{3,4}|\d{9,}',q['text']): pg.add_redact_annot(fitz.Rect(q['bbox']));n+=1
                for a in pg.get_links():
                    if 'zoom' in (a.get('uri') or ''): pg.delete_link(a)
                pg.apply_redactions()
            txt='\f'.join(pg.get_text() for pg in doc);assert not ZOOM.search(txt) and not re.search(r'914 ?283 ?418|834 ?6805 ?0874',txt),p
            open('/tmp/wh/txt/'+p+'.txt','w').write(txt+'\f');d['text']=txt;red.append((p,n))
        group[ci].append((p,doc))
    else:
        h=clean(p,read(O+p));H.setdefault(f'h{ci>>3}.json',{})[p]=h
        if len(re.sub(r'<[^>]+>|\s','',h))<60: print('thin',p,len(h))
sz=0
for ci,l in sorted(group.items()):
    b=fitz.open();n=8
    for p,doc in l: mp[p]=[n,b.page_count,doc.page_count];b.insert_pdf(doc)
    f=C_+f'{ci}-{n}.pdf';b.save(f,garbage=4,deflate=True,use_objstms=1);sz+=os.path.getsize(f)
json.dump(mp,open(C_+'map.json','w'))
for f,v in H.items(): json.dump(v,open(C_+f,'w'),ensure_ascii=False)
# into the list, in lecture order
def od(d):
    x=T.get(d[0]);return (order(x) if x else 999,d[0])
have={d[0] for d in DS};L=list(DS)
for d in sorted(new,key=lambda d:od(d)):
    assert d[0] not in have,d
    idx=[i for i,x in enumerate(L) if x[2]==d[2] and x[3]==d[3]]
    if idx: at=next((i for i in idx if od(L[i])>od(d)),idx[-1]+1)
    else:
        idx=[i for i,x in enumerate(L) if x[2]==d[2] and x[3]<d[3]] ;at=idx[-1]+1 if idx else next(i for i,x in enumerate(L) if x[2]==d[2])
    L.insert(at,d)
open('/tmp/bk11/data.raw.js','w').write('window.COURSES='+json.dumps(CS,ensure_ascii=False,separators=(',',':'))+';window.DOCS='+json.dumps(L,ensure_ascii=False,separators=(',',':')))
# the word list, with the new numbers
tok=re.compile(r'[a-z][a-z0-9]*(?:\+\+|#)?|\d{2,4}');post=collections.defaultdict(dict);miss=0
for i,d in enumerate(L):
    x=T.get(d[0])
    if not x: miss+=1;continue
    for t in tok.findall(re.sub(r'(\d[\d,]*\s*)?visitors\s+since[^\n]*|visitors\s*$',' ',x['text'].lower())):
        if len(t)<=24: post[t][i]=post[t].get(i,0)+1
post={t:v for t,v in post.items() if len(v)>1 or len(t)>3};b=bytearray()
def vi(n,o):
    while n>127:o.append(n&127|128);n>>=7
    o.append(n)
ts=sorted(post)
for t in ts:
    v=post[t];vi(len(v),b);p=0
    for i in sorted(v):vi(i-p,b);p=i;vi(min(v[i],255),b)
voc='\n'.join(ts).encode();open(W+'index-data.js','w').write('window.INDEX="'+base64.b64encode(gzip.compress(len(voc).to_bytes(4,'little')+voc+bytes(b),9)).decode()+'"')
print('docs',len(DS),'->',len(L),'no text for',miss,'new pdf MB',sz/1e6,'zoom removed',red)
for d in new: print(d[1],'|',CS[d[2]][:3],d[3])
