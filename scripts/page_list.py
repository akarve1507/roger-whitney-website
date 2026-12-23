"""Every page and document on the original website, one row each. Grade lists, student work and addresses are counted, not listed."""
import csv,os,re,json,pickle,collections,sys
from urllib.parse import unquote,urlsplit,quote
M=list(csv.DictReader(open('data/original-site/manifest.csv')))
cat={r['file']:r for r in csv.DictReader(open('data/catalog.csv'))}
C=json.load(open('data/courses.json'));R,core=pickle.load(open('/tmp/dataeng/priv.pkl','rb'))
js=open('site-1-professor/one-to-one/data.js').read();DOCS=json.loads(js[js.index('window.DOCS=')+12:].strip().rstrip(';'));on={d[0]:d for d in DOCS}
name={}
for c in C:
    m=re.search(r'courses/([a-z]+\d\d)/([a-z0-9_]+)',c.get('url') or '')
    if m: name[m.group(1)+'/'+m.group(2)]=(c.get('code'),c.get('title'))
hide=set().union(*[set(R[k]) for k in ('grade lists / Red ID / score tables (text)','files named grade*','assignment/exam "comments" (may quote student work)','possible student-named path or student project','personal/family/health phrases','secret-like tokens','mailing-list pages','other emails (any)')])
KEEP=('.html','.htm','.php3','.pdf','.ppt','.doc','.txt','.csv','.zip','.jar','.gz','.java','.st','')
T={'.pdf':'PDF','.ppt':'Slides','.doc':'Word','.txt':'Text','.csv':'Data','.zip':'Download','.jar':'Download','.gz':'Download','.java':'Code','.st':'Code'}
rows=[];skip=collections.Counter()
for m in M:
    if not m['status'].startswith(('copied','already')): continue
    p=unquote(urlsplit(m['url']).path).lstrip('/');e=os.path.splitext(p)[1].lower()
    if e not in KEEP: skip['pictures, styles and sound links']+=1;continue
    f=p if p and not p.endswith('/') else p+'index.html'
    if f in hide or re.search(r'grades?[^/]*\.|roster|/exams?/|exam|solution|ass?\d*sol',f,re.I): skip['kept private: grades, exams, solutions, student details']+=1;continue
    k=cat.get(f,{});part=p.split('/')[0]
    mm=re.match(r'courses/(spring|fall|summer)(\d\d)/([^/]+)',p);sec={'courses':'Courses','java-SDSU':'SDSU Java Library','SmalltalkCode':'SDSU Smalltalk Library','SmalltalkDocs':'SDSU Smalltalk Library'}.get(part,'Main pages')
    term=code=course=''
    if mm:
        y=int(mm.group(2));y+=1900 if y>50 else 2000;term=f'{mm.group(1).capitalize()} {y}';cc=name.get(f'{mm.group(1)}{mm.group(2)}/{mm.group(3)}');code,course=cc if cc else ('','')
        if not code: q=re.match(r'cs(\d+)',mm.group(3));code='CS '+q.group(1) if q else ''
    ttl=on[f][1] if f in on else (k.get('title') or '')
    rows.append([sec,term,code,course,ttl,k.get('kind',''),T.get(e,'Web page'),'Yes' if f in on and on[f][2]>=0 else 'No',m['url'],int(m['bytes'] or 0)])

from collections import Counter,defaultdict
base=lambda u:re.sub(r'\.(html?|pdf|ppt)$','',u.split('eli.sdsu.edu/')[1],flags=re.I)
yes={base(r[8]) for r in rows if r[7]=='Yes'}
out=[];seen=set()
for r in rows:
    if r[5]=='exam': skip['kept private: grades, exams, solutions, student details']+=1;continue
    u=re.sub(r'index\.html$','',r[8])
    if u in seen: continue
    seen.add(u);p=u.split('eli.sdsu.edu/')[1]
    if p in ('','courses/','Covid-19.html'): r[0]='Main pages';r[4]={'':'Home page','courses/':'Information about my courses'}.get(p,'Covid Dashboard')
    if '/j2me/' in p or '/docs/' in p and not r[7]=='Yes' or 'junit' in p: r[0]='Reference pages by others' if ('/j2me/' in p or 'junit' in p) else r[0]
    if r[7]=='No' and base(r[8]) in yes: r[7]='Yes, in another format'
    if r[7]=='No' and r[5]=='course page': r[7]='Replaced by our course box'
    if not r[4]: r[4]=os.path.basename(p.rstrip('/')) or p
    r[4]=re.sub(r'\s+',' ',re.sub(r'^CS ?-?\d+\S*:?\s*(Doc \d+[,:]?\s*)?','',r[4])).strip() or os.path.basename(p)
    r[5]={'':'Page','other':'Other'}.get(r[5],r[5].capitalize());out.append(r)
rows=out
json.dump(rows,open('/tmp/pages.json','w'));print(len(rows),dict(skip));T2=defaultdict(Counter)
for r in rows:T2[r[0]][r[7]]+=1
for k in T2:print(k,sum(T2[k].values()),dict(T2[k]))
n=[r for r in rows if r[7]=='No' and r[0]=='Courses'];print(len(n),Counter(r[5] for r in n))
import random;random.seed(5)
for r in random.sample(n,30):print(r[1],r[2],r[4][:50],r[5],r[6],r[8][-50:])
