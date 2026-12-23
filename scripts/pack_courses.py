"""Every lecture, assignment and syllabus our course box shows, packed course by course, plus the class schedule."""
import json,os,re,shutil,collections
exec(open('scripts/pack_files.py').read().split("MIN={'schoolWork'")[0].replace("shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)",""))
OUTC=OUT+'c/';shutil.rmtree(OUTC,ignore_errors=True);os.makedirs(OUTC)
js=open('/home/claude/one/data.js').read();D=json.loads(js[js.index('window.DOCS=')+12:].strip().rstrip(';'))
M=json.load(open('/tmp/pdfmap.json'))
mine={d[0] for d in D if d[2]>=0}|{unquote(d[0]) for d in D if d[2]>=0}
P=collections.defaultdict(dict);bad=[]
for d in D:
    if d[2]<0 or d[3]==4 or d[4]!='h':continue
    q=unquote(d[0]);h=clean(q,read(SRC+q))
    if len(re.sub(r'<[^>]+>|\s','',h))<25:bad.append(q)
    P[d[2]][d[0]]=h
for k,v in P.items():json.dump(v,open(f'{OUTC}{k}.json','w'),ensure_ascii=False)
for f in os.listdir('/tmp/cpdf'):shutil.copy('/tmp/cpdf/'+f,OUTC+f)
json.dump(M,open(OUTC+'map.json','w'))
s=lambda e:sum(os.path.getsize(OUTC+f) for f in os.listdir(OUTC) if f.endswith(e))/1e6
print('html courses',len(P),'MB',s('.json'),'pdf MB',s('.pdf'),'files',len(os.listdir(OUTC)),'thin',len(bad),bad[:8]);print(sorted(((os.path.getsize(OUTC+f)/1e6,f) for f in os.listdir(OUTC)),reverse=True)[:4])
# the class schedule he made: only what his page shows
S=json.load(open('/tmp/sch/schedule_spring_.json')),json.load(open('/tmp/sch/schedule_fall_.json'))
for n,x in zip(('spring','fall'),S):
    r=[[a[k].strip() for k in('Class Nbr','Subject','Catalog Nbr','Title','Class Section','Facility ID','Meeting Start','Meeting End','Standard Meeting Pattern','Last Name','College')] for a in x]
    json.dump(r,open(OUT+n+'.json','w'),ensure_ascii=False,separators=(',',':'));print(n,len(r),os.path.getsize(OUT+n+'.json')/1e6,collections.Counter(a[8] for a in r).most_common(24))
