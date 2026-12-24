import json,re,pymupdf as fitz,os,subprocess
D,C=json.loads(subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("/home/claude/one/data.js","utf8"));console.log(JSON.stringify([window.DOCS,window.COURSES]))']))
F='/home/claude/one/files/c/';m=json.load(open(F+'map.json'));w=json.load(open(F+'where.json'));I={d[0]:d[2] for d in D}
out=[]
for p,mode in(('courses/spring22/cs649/notes/D01Introduction.pdf','z'),('courses/fall22/cs420/notes/D01Introduction.pdf','z'),('courses/spring15/cs635/notes/D01Introduction.pdf','page')):
    n,s,c=m[p];k=f'{I[p]}-{n}';b=fitz.open(F+k+'.pdf');T='/tmp/wh/txt/'+p+'.txt'
    if mode=='z':
        for i in range(s,s+c):
            pg=b[i];r=[]
            for x in pg.get_text('dict')['blocks']:
                for l in x.get('lines',[]):
                    if re.search(r'914|zoom',''.join(q['text'] for q in l['spans']),re.I): r.append(fitz.Rect(l['bbox']))
            for q in r: pg.add_redact_annot(q)
            for a in pg.get_links():
                if 'zoom' in (a.get('uri') or ''): pg.delete_link(a)
            if r: pg.apply_redactions();print(p,i-s+1,len(r),repr(pg.get_text()[:200]))
        assert not any('914 283' in b[i].get_text() for i in range(b.page_count))
        open(T,'w').write('\f'.join(b[i].get_text() for i in range(s,s+c))+'\f')
    else:
        g=[i for i in range(s,s+c) if re.search(r'\bmy dad\b',b[i].get_text(),re.I)];print('slides',[i-s+1 for i in g],[b[i].get_text()[:120] for i in g]);assert len(g)==1
        P=open(T,errors='ignore').read().split('\f');assert 'My Dad' in P[g[0]-s];del P[g[0]-s];open(T,'w').write('\f'.join(P))
        b.delete_page(g[0])
        for q,v in m.items():
            if I.get(q)==I[p] and v[0]==n and v[1]>s: v[1]-=1
        m[p][2]-=1
    b.save('/tmp/'+k+'.pdf',garbage=4,deflate=True,use_objstms=1);b.close();os.replace('/tmp/'+k+'.pdf',F+k+'.pdf');out.append((k,k in w,os.path.getsize(F+k+'.pdf')))
json.dump(m,open(F+'map.json','w'));print(out,{k:w.get(k) for k,_,_ in out})
# every page number still fits
for q,v in m.items():
    pass
import collections
for k,_,_ in out:
    ci,n=k.split('-');N=fitz.open(F+k+'.pdf').page_count;e=max(v[1]+v[2] for q,v in m.items() if I.get(q)==int(ci) and v[0]==int(n));print(k,N,e)
