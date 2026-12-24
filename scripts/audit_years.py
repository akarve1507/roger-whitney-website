import json,re,subprocess,os,html,collections
D,C=json.loads(subprocess.check_output(['node','-e','global.window={};require("/home/claude/one/data.js");console.log(JSON.stringify([window.DOCS,window.COURSES]))']))
B='/home/claude/roger-whitney-website/data/original-site/'
S={'s':'spring','f':'fall'}
print(C[-2:],D[-1])
bad=[];folder=collections.Counter()
txt=lambda d:(open('/tmp/wh/txt/'+d[0]+'.txt',errors='ignore').read()[:1500] if d[4]=='p' else html.unescape(re.sub(r'<[^>]+>',' ',open(B+d[0],errors='ignore').read()))[:2500] if d[4]=='h' and os.path.exists(B+d[0]) else '')
fold={}
stats=collections.Counter();A=[];Y=[]
for i,d in enumerate(D):
    if d[2]<0: stats['no course']+=1;continue
    c=C[d[2]];m=re.match(r'courses/(spring|fall|summer)(\d\d)/(cs)?(\d+)(_\d)?',d[0],re.I)
    if not m: stats['odd path']+=1;A.append((d[0],c[:4]));continue
    y=int(m[2]);y+=1900 if y>50 else 2000
    if (y,m[1][0],'CS '+m[4])!=(c[0],c[1],c[2]): stats['folder differs']+=1;A.append((d[0],c[:4]))
    else: stats['folder ok']+=1
    fold.setdefault(d[2],set()).add('/'.join(d[0].split('/')[1:3]))
    t=re.sub(r'\s+',' ',txt(d))
    q=re.search(r'(Spring|Fall|Summer)(?: Semester)?,? ?(\d{4})',t,re.I);n=re.search(r'\bCS ?(\d{3})\b',t)
    if q and d[3] in(0,1,2):
        if (int(q[2]),q[1][0].lower())!=(c[0],c[1]): Y.append((d[0],q[0],d[3]))
        else: stats['semester printed inside agrees']+=1
    if n and 'CS '+n[1]!=c[2] and d[3] in(0,1,2): stats['course no. inside differs']+=1
print(stats);print('FOLDER',A[:20]);print('PRINTED DIFFERENT',len(Y))
g=collections.defaultdict(list)
for p,q,k in Y: g['/'.join(p.split('/')[1:3])].append((p.split('/',3)[3],q))
for k,v in g.items(): print(k,len(v),v[:4])
print('two folders',{str(C[k][:3]):v for k,v in fold.items() if len(v)>1})
# courses without files, and folders on the site without a course
have={'/'.join(d[0].split('/')[1:3]) for d in D}
print('no files:',[f'{c[1]}{c[0]} {c[2]}' for i,c in enumerate(C) if not any(d[2]==i for d in D)])
for r in sorted(os.listdir(B+'courses')):
    if re.match(r'(spring|fall|summer)\d\d$',r):
        for q in sorted(os.listdir(B+'courses/'+r)):
            if os.path.isdir(B+'courses/'+r+'/'+q) and r+'/'+q not in have: print('site folder not used:',r+'/'+q,sum(len(f) for _,_,f in os.walk(B+'courses/'+r+'/'+q)))
