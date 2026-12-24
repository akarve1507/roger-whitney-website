import json,re,subprocess,pickle,collections
D,C=json.loads(subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("/tmp/bk11/data.raw.js","utf8"));console.log(JSON.stringify([window.DOCS,window.COURSES]))']))
T={d['rel']:d['text'] for d in pickle.load(open('/tmp/dataeng/docs.pkl','rb'))}
def sh(t):
    w=re.findall(r'[a-z0-9]+',re.sub(r'copyright.{0,260}?document','',t.lower(),flags=re.S));return {hash(tuple(w[i:i+4])) for i in range(len(w)-3)}
tm=lambda c:c[0]*2+(c[1]=='f')
L=sorted([(tm(C[d[2]]),i) for i,d in enumerate(D) if d[2]>=0 and d[3]==0 and len(T.get(d[0],''))>300])
idx=collections.defaultdict(set);S={};res=collections.defaultdict(lambda:[0,0,0]);cur=None;pend=[]
for t,i in L:
    if t!=cur:
        for k in pend:
            for h in S[k]: idx[h].add(k)
        pend=[];cur=t
    s=sh(T[D[i][0]]);S[i]=s;cnt=collections.Counter()
    for h in s:
        for k in idx.get(h,()): cnt[k]+=1
    b=max((v/len(s) for v in cnt.values()),default=0) if s else 0
    r=res[D[i][2]];r[0]+=1;r[1]+= b<.5;r[2]+= b>.97;pend.append(i)
a=sum(r[0] for r in res.values());print('lectures',a,'mostly new',sum(r[1] for r in res.values()),'same as before',sum(r[2] for r in res.values()))
for k in sorted(res,key=lambda k:-tm(C[k]))[:14]: print(C[k][:4],res[k])
