"""Brings the remaining files of the original website into ours: words and pictures only, so our own design shows them."""
import json,os,re,shutil,collections,sys
from urllib.parse import unquote,urljoin,urldefrag
from bs4 import BeautifulSoup as B,Comment
from openpyxl import load_workbook
SRC='data/original-site/';OUT='/home/claude/one/files/';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
N=[list(r) for r in load_workbook('/tmp/pages.xlsx')['All pages'].iter_rows(min_row=2,values_only=True) if r[7]=='No']
def rel(u):
    q=unquote(urldefrag(u)[0].split('eli.sdsu.edu/')[-1]) if 'eli.sdsu.edu' in u else ''
    if q.endswith('/'):q+='index.html'
    return q+'/index.html' if os.path.isdir(SRC+q) and q else q
for f,t in(('Comments','Comments'),('duhComments','Duh Comments')):
    for x in os.listdir(SRC+'courses/programming/basic'):
        if x.lower()==f.lower()+'.html': N.append(['The Art of Programming',t,'Page','','','','Web page','No','https://eli.sdsu.edu/courses/programming/basic/'+x])
KEEP=set('h1 h2 h3 h4 h5 h6 p pre code ul ol li dl dt dd table tr td th tbody thead a b i em strong br hr blockquote sub sup tt img caption'.split())
HOLD=[];part={'The Art of Programming':'art','His Java Library':'java','His Smalltalk Library':'smalltalk','Course files':'course','Reference manuals by others':'manuals','Main pages':'main'}
items=[];pack=collections.defaultdict(dict);folded=[];pics=set();cnt=collections.Counter()
def read(p):
    b=open(p,'rb').read()
    if b[:2] in(b'\xff\xfe',b'\xfe\xff'):return b.decode('utf-16')
    try:return b.decode('utf-8')
    except UnicodeDecodeError:return b.decode('cp1252','replace')
mine={rel(r[8]) for r in N}
def clean(q,t):
    t=re.sub(r'(?is)<!-- =+ (START OF|)\s*(TOP |BOTTOM )?NAVBAR =+ -->.*?<!-- =+ END OF (TOP |BOTTOM )?NAVBAR =+ -->','',t)
    s=B(t,'lxml');b=s.body or s
    for x in b.find_all(['script','style','noscript','link','meta','form','applet','object','iframe','title','map']):x.decompose()
    for c in b.find_all(string=lambda x:isinstance(x,Comment)):c.extract()
    for x in b.find_all('a'):
        if re.match(r"\s*(to )?(roger whitney's (home|web) page|sdsu|dcs|san diego state university|previous|next|art of programming home)\s*$",x.get_text(' ',strip=True),re.I):x.decompose()
    for x in b.find_all(string=re.compile(r'San Diego State University|last updated',re.I)):
        if len(x)<120:
            p=x.parent if getattr(x,"parent",None) else None
            if p is None:continue
            if p.name not in('body','html') and len(p.get_text())<170:p.decompose()
            else:x.extract()
    for x in list(b.find_all(True)):
        if x.attrs is None or x.decomposed or x.name is None or x.parent is None and x is not b:continue
        if x is b:continue
        if x.name not in KEEP:x.unwrap();continue
        a=dict(x.attrs);x.attrs={}
        if x.name=='a':
            h=(a.get('href') or '').strip()
            if a.get('name'):x['id']='n-'+re.sub(r'\W','_',a['name'])
            if h.startswith('#'):x['href']='#n-'+re.sub(r'\W','_',h[1:])
            elif h and not h.lower().startswith(('javascript','mailto')):
                u=urljoin('https://eli.sdsu.edu/'+q,h.replace('http://www.eli.sdsu.edu','https://eli.sdsu.edu'));k=rel(u)
                x['href']=u;
                if k in mine:x['data-k']=k
        if x.name=='img':
            h=a.get('src','')
            if h.startswith('data:image/'):x['src']=h;x['alt']=a.get('alt','')
            else:
                k=rel(urljoin('https://eli.sdsu.edu/'+q,h.replace('http://www.eli','https://eli')))
                if k and os.path.isfile(SRC+k) and os.path.getsize(SRC+k)>200:import base64;pics.add(k);x['src']='data:image/'+os.path.splitext(k)[1][1:].lower().replace('jpg','jpeg')+';base64,'+base64.b64encode(open(SRC+k,'rb').read()).decode();x['alt']=a.get('alt','')
                else:x.decompose()
        if x.name in('td','th'):
            for z in('colspan','rowspan'):
                if a.get(z):x[z]=a[z]
    for x in list(b.find_all(['p','b','i','a','li','td','h1','h2','h3','ul'])):
        if x.attrs is None or x.decomposed:continue
        if not x.get_text(strip=True) and not x.find('img') and not x.get('id'):
            if x.name in('td',):continue
            x.decompose()
    o=''.join(str(c) for c in b.contents);o=re.sub(r'(<hr/?>\s*)+','<hr>',o);o=re.sub(r'(<br/?>\s*){3,}','<br><br>',o);o=re.sub(r'<a[^>]*>¶</a>','',o);return re.sub(r'^(\s|<br/?>|<hr>)+','',o).strip()
MIN={'schoolWork':6,'formatting':9,'ioHarmful':7,'names':10,'comments':10,'staticAbuse':6,'ifClauses':2,'tabsSpaces':2,'gratuitousAssigns':2,'duhComments':2}
MIN={k.lower():v for k,v in MIN.items()}
for r in N:
    q=rel(r[8]);p=part[r[0]];ext=os.path.splitext(q)[1].lower();nm=os.path.basename(q);f=SRC+q
    why='others' if '/papers/' in q or 'Cheat Sheet' in q else 'zoom' if 'D01 Introduction' in q else 'grading' if re.search(r'/gs\d\.html',q) else ''
    if why:HOLD.append((why,q));continue
    if re.search(r'(-frame|allclasses[^/]*|/frame)\.html?$',q):folded.append(q);continue
    group='';title=r[1] or '';k='html'
    if ext in('.zip','.jar','.gz','.doc'):k='zip'
    elif ext=='.pdf':k='pdf'
    elif ext in('.html','.htm'):
        t=read(f)
        if re.search('<frameset',t,re.I):folded.append(q);continue
        h=clean(q,t)
        if p=='art':
            s=B(t,'lxml');o=s.find('object');v=o.get('data') if o else ''
            if nm=='index.html':folded.append(q);continue
            tx=re.sub(r'\s+',' ',(s.body or s).get_text(' ')).strip();ps=[re.sub(r'\s+',' ',x.get_text(' ')).strip() for x in s.body.find_all(['p','div'])]
            ps=[x for x in ps if len(x)>45 and 'San Diego' not in x and 'last updated' not in x];ps=[x for i,x in enumerate(ps) if not any(x in y and x!=y for y in ps)]
            h=''.join('<p>'+x.replace('&','&amp;').replace('<','&lt;')+'</p>' for x in dict.fromkeys(ps)).replace('it s ',"it's ").replace('contants','constants').replace('Lets take',"Let's take").replace('They end of making','They end up making').replace('we look as some','we look at some');m=MIN[nm[:-5].lower()];pack[p][q]={'h':h,'v':v,'m':m};items.append([q,p,'Video',{'Standard IO considered harmful':'Standard IO Considered Harmful'}.get(title,title),'video',m]);continue
        if len(re.sub('<[^>]+>|\s','',h))<60:folded.append(q);continue
        pack[p][q]=h
    else:
        k='text';pack[p][q]=read(f)
    if p in('java','manuals') and k=='html':
        t=re.sub(r'\s+',' ',re.sub(r'^.*?(?=(Class|Interface|Package|Uses of|Hierarchy|Exception)\b)','',title)).strip() or title
        m=re.search(r'/docs/(?:api/(\w+)/)?(.*)/[^/]+$',q);group={'midp':'Mobile phone manual (MIDP)','mmapi':'Media manual (MMAPI)','wma':'Messages manual (WMA)'}.get(m.group(1) if m else '',('JUnit' if 'junit' in q else 'Manual' if m else 'About'))
        if m and p=='java':group='gnu.regexp' if '/gnu' in q else 'Manual'
        title=t
        if 'class-use' in q and 'Uses' not in title:title='Uses of '+title
        if nm=='package-summary.html' and not title.startswith('Package'):title='Package '+title
        if nm=='package-tree.html':title='Hierarchy for '+re.sub('/','.',(m.group(2) if m else ''))
        title={'overview-summary.html':'Overview','overview-tree.html':'Full hierarchy','help-doc.html':'How the manual is organized','index-all.html':'Index, A to Z','deprecated-list.html':'Deprecated list','serialized-form.html':'Serialized form','constant-values.html':'Constant values','cookbook.htm':'JUnit Cookbook','cookstour.htm':"JUnit: A Cook's Tour",'testing.htm':'Test Infected','faq.htm':'JUnit FAQ','license.htm':'JUnit License','releaseNotes.html':'Release Notes'}.get(nm,title)
        if q=='java-SDSU/index.html':title='SDSU Java Library';group='About'
    if k in('zip','pdf','text') or title in(nm,nm.rsplit('.',1)[0]):
        if k=='zip' or p!='course':title=title if k=='pdf' and title and ' ' in title else nm
    if nm=='package-summary.html' and m:title='Package '+(m.group(2) or '').replace('/','.')
    title=re.sub(r'\.html?$','',title);title=re.sub(r' - Java. 2 Platform.*$','',title)
    if k=='zip':group='To download'
    if p=='course':group=(r[4]+' '+r[5]+', '+r[3]).strip()
    if p=='smalltalk' and k!='zip':group='About'
    title=re.sub(r'^D\d+\s*','',title) if p=='course' else title
    if p=='course':
        title=re.sub(r'\.(ipynb|csv|tsv|txt|xls|tar|zip|gz)+$','',re.sub(r'\.(zip|gz)$','',title));title=re.sub(r'\.(ipynb|csv|tsv|txt|xls|tar)$','',title).replace('_fn','').replace('_',' ')
        if not re.search(r'\.(st|java|jar)$',nm):title=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',title)
        title=title.strip() or nm.rsplit('.',1)[0].title();title=title[0].upper()+title[1:]
        title={'Csfallschedule':'CS Fall Schedule','Dwelldata':'Dwell Data','Sampledata':'Sample Data','Gpa-gre':'GPA and GRE','Trump-tweets':'Tweets','All-london-2012-athletes':'London 2012 Athletes','Itcont 2016 20161204 92060702':'Election Contributions 2016','12tax Data':'2012 Tax Data','Assignment 6Tests':'Assignment 6 Tests','Assignment 5Tests.st':'Assignment5Tests.st','Cs580Video':'CS 580 Videos','Cs646Video':'CS 646 Videos','SDChat Word.doc':'SDChat, Word','SDChat Text':'SDChat, Text','CS535Html':'CS 535 Notes','XMLConfig':'XML Config','Heuristics2':'Heuristics, Part 2','Inherit':'Inheritance','Prog1a':'Program 1a','A,b Trees':'(a, b)-Trees','Client Server Programming: Lecture notes':'Lecture Notes','Index':'Assignments','Questions Answers':'Questions and Answers','Panda Data Structures':'Pandas Data Structures','Eelction Data':'Election Data','Assignment2ulrs':'Assignment 2 URLs','Panda Data Structures':'Pandas Data Structures','Power Point Presentation':'Ruby Slides','OOdef':'OO Definitions','OOLife Cycle':'OO Life Cycle','OOProblems':'OO Problems','OOLifeCycle':'OO Life Cycle'}.get(title,title);title=re.sub(r'(?i)^assignment(\d)',r'Assignment \1',title);title=re.sub(r'(?<=\d)[dD]ata$',' Data',title)
    if k in('zip','pdf'):
        cnt[k]+=1;d='files/'+('z/' if k=='zip' else 'p/')+str(cnt[k])+ext;os.makedirs(os.path.dirname('/home/claude/one/'+d),exist_ok=True);shutil.copy(f,'/home/claude/one/'+d);items.append([q,p,group,title,k,d,os.path.getsize(f),nm])
    else:items.append([q,p,group,title,k])
os.makedirs(OUT+'pdf-reader',exist_ok=True)
for a,b in(('build/pdf.min.mjs','pdf.js'),('build/pdf.worker.min.mjs','worker.js'),('LICENSE','LICENSE.txt')):shutil.copy('/tmp/pj/package/'+a,OUT+'pdf-reader/'+b)
for p,v in pack.items():json.dump(v,open(OUT+p+'.json','w'),ensure_ascii=False)
json.dump(items,open(OUT+'list.json','w'),ensure_ascii=False)
json.dump([[q,t,k] for q,p,g,t,k,*_ in items if p=='course'],open('/tmp/course_extra.json','w'))
print(len(N),'to bring;',len(items),'items;',len(folded),'folded;','held',HOLD);print(collections.Counter((i[1],i[4]) for i in items));print('pictures',len(pics))
for i in items:
    if i[1] in('art','course','smalltalk') or i[2] in('About','JUnit'):print(i[1],'|',i[2],'|',i[3],'|',i[4])
