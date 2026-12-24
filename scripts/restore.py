import json,re,pickle,os,sys
D=pickle.load(open('/tmp/dataeng/docs.pkl','rb'));R,core=pickle.load(open('/tmp/dataeng/priv.pkl','rb'));T={d['rel']:d for d in D}
L=[p for p in json.load(open('/tmp/left.json')) if 'cs683/j2me' not in p]
hold={}
COM=R['assignment/exam "comments" (may quote student work)']
for p in L:
    q=p.replace('courses/','')
    if p not in T: hold[p]='not read';continue
    if p in R['mailing-list pages'] and 'email/email.pdf' not in p: hold[p]='mailing list'
    elif p in R['files named grade*'] or re.search(r'/gs\d',p): hold[p]='grading sheet'
    elif p in COM and not re.search(r'End Comments|fall95/cs596_1/notes/comments/Comments',p): hold[p]='comments on student work'
    elif re.search(r'fall21/cs635/notes/D(06|15)Assignment|fall22/cs635/notes/D18Assignment2',p): hold[p]='comments on student work'
    elif re.search(r'_fn\.html$|frame\.htm$|notes/nothing|cs596_3/projects\.html',p): hold[p]='empty page'
    elif re.search(r'bulletin|/papers/|salary-survey|Cheat Sheet',p): hold[p]='written by others'
    elif 'D11 Assignment 2.pdf' in p: hold[p]='secret key'
    elif 'spring15/cs635/Syllabus' in p: hold[p]='private family note'
    elif 'spring03/cs683/assignments/ass3' in p: hold[p]='colleagues contact list'
back=[p for p in L if p not in hold];S=set(back)
back=[p for p in back if not(p.endswith(('.html','.htm')) and re.sub(r'\.html?$','.pdf',p) in S)]
json.dump(back,open('/tmp/back.json','w'))
from collections import Counter
print(len(back),Counter(hold.values()))
O='/home/claude/roger-whitney-website/data/original-site/'
print('MB',sum(os.path.getsize(O+p) for p in back)/1e6);print([p.replace('courses/','') for p in back])
for p in ['courses/spring25/cs696/notes/D26 End Comments.pdf','courses/spring26/cs668/notes/D25 End Comments.pdf']: print('\n##',re.sub(r'\s+',' ',T[p]['text'])[800:6500])
