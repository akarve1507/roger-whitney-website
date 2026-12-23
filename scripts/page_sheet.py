import json,re
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
R=json.load(open('/tmp/pages.json'));js=open('site-1-professor/one-to-one/data.js').read()
C=json.loads(js[js.index('window.COURSES=')+15:js.index(';\nwindow.DOCS')]);D=json.loads(js[js.index('window.DOCS=')+12:].strip().rstrip(';'))
K={}
for c in C:
    m=re.search(r'courses/([a-z]+\d\d/[a-z0-9_]+)',c[5] or '')
    if m: K[m.group(1)]=(c[2],c[3])
ST={'Yes':'Yes','Yes, in another format':'Yes, in another format','Replaced by our course box':'Replaced by the course box','No':'No'}
P={'Courses':'Course files','Reference pages by others':'Reference manuals by others','SDSU Java Library':'His Java Library','SDSU Smalltalk Library':'His Smalltalk Library','Main pages':'Main pages'}
out=[]
for r in R:
    if 'mailingList' in r[8]: continue
    part=P[r[0]];m=re.search(r'courses/([a-z]+\d\d/[a-z0-9_]+)',r[8]);code,ttl=K.get(m.group(1),(r[2],r[3])) if m else ('','')
    if '/courses/programming/' in r[8]: part='The Art of Programming'
    kind={'Lecture notes':'Lecture','Course page':'Course page'}.get(r[5],r[5])
    if part=='Main pages' and r[4]=='Home page': r[7]='Replaced by our course box'
    st='Replaced by the new home page' if r[4] in ('Home page','Information about my courses') and part=='Main pages' else ST[r[7]]
    name=r[4]
    if part=='The Art of Programming': name={'tabsSpaces.html':'Tabs and Spaces','School verses Work':'School Versus Work'}.get(name,name)
    out.append([part,name,kind,r[1],code,ttl,r[6],st,r[8]])
o=['Main pages','The Art of Programming','His Java Library','His Smalltalk Library','Course files','Reference manuals by others']
tk=lambda t:(int(t.split()[1])+(.5 if t.startswith('Fall') else 0)) if t else 0
out.sort(key=lambda r:(o.index(r[0]),-tk(r[3]),r[4],r[2],r[1].lower()))
w=Workbook();s=w.active;s.title='Summary';p=w.create_sheet('All pages')
H=PatternFill('solid',fgColor='0E2027');hf=Font(name='Arial',bold=True,color='FFFFFF');f=Font(name='Arial')
def head(ws,row,v):
    for i,x in enumerate(v,1):
        c=ws.cell(row,i,x);c.fill=H;c.font=hf;c.alignment=Alignment(vertical='center',wrap_text=True)
head(p,1,['Part','Name','Kind','Semester','Course','Course title','Format','On the new website','Link'])
for r in out: p.append(r)
n=len(out)+1
for row in p.iter_rows(min_row=2,max_row=n):
    for c in row: c.font=f
    c=row[8];c.hyperlink=c.value;c.font=Font(name='Arial',color='0B5C7A',underline='single')
for k,wd in zip('ABCDEFGHI',(26,44,14,14,10,40,12,26,70)): p.column_dimensions[k].width=wd
p.freeze_panes='C2';p.auto_filter.ref=f'A1:I{n}'
s['A1']='Pages on the original website, eli.sdsu.edu';s['A1'].font=Font(name='Arial',bold=True,size=14)
head(s,3,['Part','What it is','Pages','Shown on the new website','Not shown yet','Suggestion','Decision'])
T=[('Main pages','His front page, the course list and a Covid dashboard','Leave the Covid dashboard out'),
('The Art of Programming','Pages for his short videos on writing good code','Bring over: these are his own videos'),
('His Java Library','The SDSU Java Library: code by him and others, and its manual','One page about it, with the downloads'),
('His Smalltalk Library','The SDSU Smalltalk Library: code by him and others, and a tutorial','One page about it, with the downloads'),
('Course files','Syllabi, lectures, assignments and reading for his courses','Already done; the rest are mainly code and data files'),
('Reference manuals by others','Manuals written by other companies that he kept for students','Leave out: not his work')]
for i,(a,b,g) in enumerate(T,4):
    s.append([a,b,f"=COUNTIF('All pages'!$A$2:$A${n},A{i})",f"=C{i}-E{i}",f"=COUNTIFS('All pages'!$A$2:$A${n},A{i},'All pages'!$H$2:$H${n},\"No\")",g,None])
s.append(['Total',None,'=SUM(C4:C9)','=SUM(D4:D9)','=SUM(E4:E9)'])
for row in s.iter_rows(min_row=4,max_row=10):
    for c in row: c.font=Font(name='Arial',bold=row[0].value=='Total');c.alignment=Alignment(wrap_text=True,vertical='top');
    for c in row[2:5]: c.number_format='#,##0'
dv=DataValidation(type='list',formula1='"Bring over,Leave out,Ask him"',allow_blank=True);s.add_data_validation(dv);dv.add('G4:G9')
for k,wd in zip('ABCDEFG',(27,40,9,14,12,36,14)): s.column_dimensions[k].width=wd
w.save('/tmp/pages.xlsx');print(n-1)
