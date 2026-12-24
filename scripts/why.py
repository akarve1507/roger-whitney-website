import pickle,json,re,collections
D=pickle.load(open('/tmp/dataeng/docs.pkl','rb'));R,core=pickle.load(open('/tmp/dataeng/priv.pkl','rb'))
T={d['rel']:d for d in D};print({k:len(v) for k,v in R.items()},'core',len(core))
L=[p for p in json.load(open('/tmp/left.json')) if 'cs683/j2me' not in p]
g=collections.defaultdict(list)
for p in L:
    w=[k for k,v in R.items() if p in v]
    if p not in T: w.append('NOT READ')
    else:
        t=T[p]['text']
        if re.search(r'zoom\.us|meeting id',t,re.I): w.append('zoom')
        if len(re.sub(r'\s','',t))<200: w.append('almost no text')
    g[' + '.join(w) or '?'].append(p.replace('courses/',''))
for k,v in g.items(): print('\n##',k,len(v),v)
