"""The class list, packed: what his page shows, plus units, the kind of class, and which lab goes with which lecture."""
import json,re,os
K=('Class Nbr','Subject','Catalog Nbr','Title','Class Section','Facility ID','Meeting Start','Meeting End','Standard Meeting Pattern','Last Name','College','Component Units','Component','Associated Class')
os.makedirs('/home/claude/admin/files',exist_ok=True)
for k in('spring','fall'):
    out=[];seen=set()
    for x in json.load(open(f'/tmp/sch/schedule_{k}_.json')):
        r=[x[f] for f in K];r[11]=float(r[11] or 0);r[11]=int(r[11]) if r[11]==int(r[11]) else r[11]
        t=json.dumps(r)
        if t in seen: continue
        seen.add(t);out.append(r)
    s=json.dumps(out,separators=(',',':'))
    for d in('one','admin'): open(f'/home/claude/{d}/files/{k}.json','w').write(s)
    print(k,len(out),len(s))
# The newer Computer Science report: it replaces that subject only, and brings the seats
import csv
new=[{a:b.strip() for a,b in x.items()} for x in csv.DictReader(open('/home/claude/roger-whitney-website/data/class-schedule-cs-spring-2027.csv',encoding='utf-8-sig'))]
P='/home/claude/one/files/spring.json';old=json.load(open(P));subs={x['Subject'] for x in new}
rows=[];seen=set()
for x in new:
    r=[x[f] for f in K];r[11]=float(r[11] or 0);r[11]=int(r[11]) if r[11]==int(r[11]) else r[11];r+=[int(x['Enrollment Capacity'] or 0),int(x['Enrollment Total'] or 0)]
    if str(r) not in seen: seen.add(str(r));rows.append(r)
a={};b={}
for r in old:
    if r[1] in subs:a.setdefault(r[0],[]).append(r[:14])
for r in rows:b.setdefault(r[0],[]).append(r[:14])
print('subjects',subs,'rows',len(rows))
for i in b:
    if i not in a: print('NEW',b[i][0][:10])
    elif sorted(map(str,a[i]))!=sorted(map(str,b[i])): print('CHANGED',a[i],'->',b[i])
for i in a:
    if i not in b: print('GONE',a[i][0][:10])
s=json.dumps([r for r in old if r[1] not in subs]+rows,separators=(',',':'))
for d in('one','admin'): open(f'/home/claude/{d}/files/spring.json','w').write(s)
