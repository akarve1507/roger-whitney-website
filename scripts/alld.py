import json,fitz,os,random
from urllib.parse import unquote
js=open('/home/claude/one/data.js').read();D=json.loads(js[js.index('window.DOCS=')+12:].strip().rstrip(';'));B='/home/claude/one/files/c/';M=json.load(open(B+'map.json'));S='/home/claude/roger-whitney-website/data/original-site/'
bad=[];J={};F={};n=[0,0];fitz.TOOLS.mupdf_display_errors(False);random.seed(1)
for d in D:
    if d[2]<0 or d[3]==4:continue
    if d[4]=='h':
        J.setdefault(d[2],None) or J.__setitem__(d[2],json.load(open(f'{B}{d[2]}.json')));n[0]+=1
        if len(J[d[2]].get(d[0],''))<20:bad.append(d[0])
    else:
        n[1]+=1;a,s,c=M[d[0]];k=f'{B}{d[2]}-{a}.pdf';F[k]=F.get(k) or fitz.open(k);o=S+d[0];o=o if os.path.exists(o) else S+unquote(d[0]);x=fitz.open(o)
        if x.page_count!=c or s+c>F[k].page_count:bad.append((d[0],'pages'))
        q=random.randrange(c)
        if x[q].get_text().split()[:12]!=F[k][s+q].get_text().split()[:12]:bad.append((d[0],'text',q))
print(n,len(bad),bad[:6])
fs=sorted(((os.path.getsize(B+f),f) for f in os.listdir(B)),reverse=True);bt=[]
for z,f in fs:
    for b in bt:
        if b[0]+z<58e6: b[0]+=z;b[1].append(f);break
    else:bt.append([z,[f]])
for b in bt:print(round(b[0]/1e6),len(b[1]),' '.join(sorted(b[1])))
