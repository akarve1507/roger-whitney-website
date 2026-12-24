import json,re,fitz,os,subprocess
D,C=json.loads(subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("/home/claude/one/data.js","utf8"));console.log(JSON.stringify([window.DOCS,window.COURSES]))']))
F='/home/claude/one/files/c/';m=json.load(open(F+'map.json'));w=json.load(open(F+'where.json'))
R=re.compile(r'zoom\.us|zoom[^a-z]{0,20}\d{3}[ -]?\d{3,4}|meeting id|passcode|914 ?283 ?418|834 ?6805 ?0874|\bzoom\b',re.I)
hit=[]
for d in D:
    if d[4]!='p' or d[2]<0: continue
    p='/tmp/wh/txt/'+d[0]+'.txt';t=open(p,errors='ignore').read()
    x=[re.sub(r'\s+',' ',t[max(0,q.start()-60):q.end()+60]) for q in R.finditer(t)]
    if x: hit.append(d);k=f'{d[2]}-{m[d[0]][0]}';print(d[0],m[d[0]],'in store' if k in w else 'in version',x[:4])
json.dump(hit,open('/tmp/zhit.json','w'))
t=open('/tmp/wh/txt/'+[d for d in D if d[1].startswith('CRC')][0][0]+'.txt',errors='ignore').read()
for d in D:
    if d[4]=='p' and d[2]>=0:
        t=re.sub(r'\s+',' ',open('/tmp/wh/txt/'+d[0]+'.txt',errors='ignore').read())
        for q in re.finditer(r'father was|my (dad|father|mother|wife|son|daughter)\b|diagnosed',t,re.I): print('PERSONAL?',d[0],t[max(0,q.start()-60):q.end()+60])
