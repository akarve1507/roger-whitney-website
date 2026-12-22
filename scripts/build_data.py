import pickle,re,collections,gzip,json,base64,urllib.parse
D=pickle.load(open('/tmp/dataeng/docs.pkl','rb'));R,core=pickle.load(open('/tmp/dataeng/priv.pkl','rb'))
C=json.load(open('/home/claude/roger-whitney-website/data/courses.json'))
third={d['rel'] for d in D if re.search(r'/papers/|bulletin|salary-survey|Cheat Sheet',d['rel'])}
bad=core|third|R['Covid-19 page']|R['possible student-named path or student project']|R['other emails (any)']
zoom={d['rel'] for d in D if re.search(r'zoom\.us|meeting id',d['text'],re.I)}
bad|=zoom|{d['rel'] for d in D if re.search(r'grading sheet',d['title']+d['text'][:400],re.I)}
S=[d for d in D if d['rel'] not in bad and d['rel'].startswith(('courses/','Smalltalk','java')) and len(re.sub(r'\s','',d['text']))>=200]
G={}
for d in S:G.setdefault(re.sub(r'\.(pdf|html?)$','',d['rel'],flags=re.I),[]).append(d)
docs=[max(v,key=lambda d:d['fmt']=='pdf') for v in G.values()]
key={}
for i,c in enumerate(C):
    if c['url']:
        m=re.search(r'courses/([a-z]+\d\d)/([a-z0-9_]+)',c['url']);
        if m and m.group(1)[:-2]==c['semester'] and int(m.group(1)[-2:])==c['year']%100: key[m.group(1)+'/'+m.group(2)]=i
def cid(r):
    m=re.match(r'courses/([a-z]+\d\d)/([^/]+)',r);return key.get(m.group(1)+'/'+m.group(2),-1) if m else -1
def kind(r):
    l=r.lower()
    if 'syllabus' in l:return 1
    if 'assign' in l or 'homework' in l:return 2
    if '/notes/' in l or 'lecture' in l:return 0
    return 3
def title(d):
    t=re.sub(r'\s+',' ',d['title']).strip()
    t=re.sub(r'^(CS ?-?\d+\S*:?\s*)',' ',t).strip();t=re.sub(r'^(Doc\s*\d+[,:]?\s*)','',t,flags=re.I).strip(' -:,.')
    t=re.sub(r'\s*slide\s*#?\s*\d+$','',t,flags=re.I)
    t=re.sub(r'[,\s]*(slide)?\s*#\s*\d*$','',t,flags=re.I).strip()
    if ' ' not in t:t=re.sub(r'([a-z])([A-Z])',r'\1 \2',re.sub(r'([a-z])(\d+)$',r'\1 \2',t))
    fn=d['rel'].split('/')[-1].rsplit('.',1)[0]
    if len(t)<3 or re.match(r'^((Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d|Doc|untitled|index|Slide|Title)',t,re.I):
        t=re.sub(r'^[DA]?\d+\s*','',fn);t=re.sub(r'^ass?(\d+)$',r'Assignment \1',t);t=re.sub(r'([a-z])(\d+)$',r'\1 \2',t);t=re.sub(r'([a-z])([A-Z])',r'\1 \2',t).replace('_',' ').strip() or fn
    return t[:90].strip(' ,;:-')
def order(d):
    m=re.search(r'Doc\s+(\d+)',d['text'][:1500]+d['title']) or re.search(r'/D?(\d+)[^/]*$',d['rel']);return int(m.group(1)) if m else 999
docs=[d for d in docs if not(d['rel'].endswith('index.html') and d['rel'].count('/')==3)]
docs.sort(key=lambda d:(cid(d['rel']),kind(d['rel']),order(d),d['rel']))
tok=re.compile(r'[a-z][a-z0-9]*(?:\+\+|#)?|\d{2,4}')
post=collections.defaultdict(dict)
for i,d in enumerate(docs):
    for t in tok.findall(re.sub(r'(\d[\d,]*\s*)?visitors\s+since[^\n]*|visitors\s*$',' ',d['text'].lower())):
        if len(t)<=24: post[t][i]=post[t].get(i,0)+1
post={t:v for t,v in post.items() if len(v)>1 or len(t)>3}
def vi(n,o):
    while n>127:o.append(n&127|128);n>>=7
    o.append(n)
b=bytearray();terms=sorted(post)
for t in terms:
    v=post[t];vi(len(v),b);p=0
    for i in sorted(v):vi(i-p,b);p=i;vi(min(v[i],255),b)
voc='\n'.join(terms).encode();raw=len(voc).to_bytes(4,'little')+voc+bytes(b);gz=gzip.compress(raw,9)
W='/home/claude/one/'
open(W+'index-data.js','w').write('window.INDEX="'+base64.b64encode(gz).decode()+'"')
pre={'Object-oriented design':0,'Mobile':1,'Networks and emerging technology':2,'Data and language models':3,'Languages and functional programming':4,'Algorithms':5}
names={'OO Prog. (w C++)':'Object-Oriented Programming in C++','OO Prog. (w Java)':'Object-Oriented Programming in Java','Client-Server (w C/C++)':'Client-Server Programming in C and C++','Client-Server (w Java)':'Client-Server Programming in Java','Advanced OO':'Advanced Object-Oriented Programming'}
def nm(t):
    t=names.get(t,t);return re.sub(r'\bOO\b','Object-Oriented',t).replace('Programming & Design','Programming and Design').replace('Intro to','Introduction to')
cs=[[c['year'],c['semester'][0],c['course'],nm(c['title']),pre[c['subject']],(c['url'] or '') if (i in key.values()) else ''] for i,c in enumerate(C)]
ds=[[d['rel'],title(d),cid(d['rel']),kind(d['rel']),d['fmt'][0]] for d in docs]
open(W+'data.js','w').write('window.COURSES='+json.dumps(cs,ensure_ascii=False,separators=(',',':'))+';window.DOCS='+json.dumps(ds,ensure_ascii=False,separators=(',',':')))
print(len(docs),'terms',len(terms),'gz',len(gz),'unmatched',sum(x[2]<0 for x in ds),'zoom',len(zoom),'courses with docs',len({x[2] for x in ds if x[2]>=0}))

import random;random.seed(2)
for x in random.sample(ds,28):print(x)
