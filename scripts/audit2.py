import json,re,subprocess,os,html,collections,hashlib,urllib.parse
D,C=json.loads(subprocess.check_output(['node','-e','global.window={};require("/home/claude/one/data.js");console.log(JSON.stringify([window.DOCS,window.COURSES]))']))
B='/home/claude/roger-whitney-website/data/original-site/'
for q in('fall09/cs490','fall11/cs646','fall13/cs646','spring12/cs646'):
    for r,_,fs in os.walk(B+'courses/'+q):
        for f in fs: print('##',q,f,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>',' ',open(r+'/'+f,errors='ignore').read(),flags=re.S))))[:500])
have={d[0] for d in D}
# files on disk in each used course folder, not in our list
by=collections.defaultdict(list);tot=0
used={'/'.join(d[0].split('/')[1:3]) for d in D if d[2]>=0}
for u in sorted(used):
    for r,_,fs in os.walk(B+'courses/'+u):
        for f in fs:
            p=os.path.relpath(r+'/'+f,B)
            if p not in have and re.search(r'\.(pdf|html?|ppt|pptx|docx?|ipynb|key)$',f,re.I): by[u].append(p);tot+=1
print('on disk, not listed',tot);W=collections.Counter()
for u,l in by.items():
    for p in l: W[os.path.basename(p).lower()]+=1
print(W.most_common(25))
twin=0;left=[]
for u,l in by.items():
    for p in l:
        b=os.path.splitext(p)[0]
        if any(b+e in have for e in('.pdf','.html','.htm')) : twin+=1;continue
        if re.search(r'index\.html?$|grade|exam|solution|midterm|final|roster|score|student',p,re.I): continue
        left.append(p)
print('same lecture in the other format',twin,'to look at',len(left));g=collections.Counter('/'.join(p.split('/')[1:3]) for p in left);print(g.most_common(60))
json.dump(left,open('/tmp/left.json','w'));print(left[:60])
# links in the course's own lecture index that never got saved
