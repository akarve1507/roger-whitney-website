"""Every file a visitor can open: is it there?"""
import json,os,re,subprocess
O='/home/claude/one/'
js="const fs=require('fs'),vm=require('vm');const w={};w.window=w;vm.createContext(w);vm.runInContext(fs.readFileSync('"+O+"data.js','utf8'),w);console.log(JSON.stringify(Object.fromEntries(Object.keys(w).filter(k=>k!=='window').map(k=>[k,w[k]]))))"
d=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout);print({k:len(v) if hasattr(v,'__len__') else v for k,v in d.items()})
docs=d.get('DOCS') or d.get('docs');M=json.load(open(O+'files/c/map.json'));bad=[];n=0;packs={}
where=json.load(open(O+'files/c/where.json')) if os.path.exists(O+'files/c/where.json') else {}
pc={}
from pypdf import PdfReader
for x in docs:
    if x[2]<0 or x[3]==4: continue
    n+=1
    if x[4]=='p':
        m=M.get(x[0])
        if not m: bad.append(('no map',x[0]));continue
        k=f"{x[2]}-{m[0]}";f=O+f'files/c/{k}.pdf'
        if not os.path.exists(f) : 
            if k not in where: bad.append(('no pdf',x[0]))
            continue
        if f not in pc: pc[f]=len(PdfReader(f).pages)
        if m[1]+m[2]>pc[f]: bad.append(('pages',x[0],m,pc[f]))
    else:
        q=x[2]>>3
        if q not in packs: packs[q]=json.load(open(O+f'files/c/h{q}.json'))
        t=packs[q].get(x[0])
        if t is None or len(re.sub('<[^>]+>','',t).strip())<3 and '<img' not in t: bad.append(('html',x[0],t and t[:60]))
print('course files',n,'bad',len(bad),bad[:20])
L=json.load(open(O+'files/list.json'));b2=[];ps={}
for i in L:
    if i[4] in('zip','pdf'):
        if not os.path.exists(O+i[5]): b2.append(i)
        elif i[4]=='zip' and i[5].endswith('.zip'):
            import zipfile
            if not zipfile.is_zipfile(O+i[5]): b2.append(('not a zip',i[5],i[3]))
    else:
        if i[1] not in ps: ps[i[1]]=json.load(open(O+f'files/{i[1]}.json'))
        if not ps[i[1]].get(i[0]): b2.append(i)
print('library',len(L),'bad',b2)
