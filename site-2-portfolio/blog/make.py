"""Turns posts.json into the blog: one real page for each post, the list, and all that a search engine reads.
   python3 make.py OUT [--address https://his-address.com]"""
import json,sys,os,html,datetime
from PIL import Image
from email.utils import format_datetime
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+'/posts.json'));S=D['site'];out=sys.argv[1];A=(sys.argv[sys.argv.index('--address')+1] if '--address' in sys.argv else S['address']).rstrip('/')
os.makedirs(out,exist_ok=True);e=lambda t:html.escape(t,quote=True);P=sorted(D['posts'],key=lambda p:p['date'],reverse=True)
if '--final' in sys.argv: S['sample']=False
hide=S.get('sample') or not A
nice=lambda d:datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
words=lambda p:sum(len(t.split()) for _,t in p['body']);mins=lambda p:max(1,round(words(p)/200))
size=lambda n:Image.open(f'{H}/../site/img/{n}.jpg').size
def head(title,about,path,pic=None,alt='',kind='website',extra='',ld=None):
    url=A+'/'+path;t=[f'<title>{e(title)}</title>',f'<meta name="description" content="{e(about)}">',f'<meta name="author" content="{e(S["name"])}">']
    t.append('<meta name="robots" content="noindex">' if hide else '<meta name="robots" content="index,follow,max-image-preview:large">')
    if A: t+=[f'<link rel="canonical" href="{e(url)}">',f'<meta property="og:url" content="{e(url)}">',f'<link rel="alternate" type="application/rss+xml" title="{e(S["name"])}" href="{A}/blog/feed.xml">']
    t+=[f'<meta property="og:type" content="{kind}">',f'<meta property="og:site_name" content="{e(S["name"])}">',f'<meta property="og:title" content="{e(title)}">',f'<meta property="og:description" content="{e(about)}">','<meta name="twitter:card" content="summary_large_image">']
    if pic and A: w,h=size(pic);t+=[f'<meta property="og:image" content="{A}/img/{pic}.jpg">',f'<meta property="og:image:width" content="{w}">',f'<meta property="og:image:height" content="{h}">',f'<meta property="og:image:alt" content="{e(alt)}">']
    if ld: t.append('<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('<','\\u003c')+'</script>')
    return '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'+'\n'.join(t)+'\n'+extra+'<link rel="stylesheet" href="../core.css"><link rel="stylesheet" href="blog.css"></head>'
TOP='<header class="top"><a class="me" href="../window.html" data-home><img src="../img/roger.jpg" width="114" height="142" alt="Photo of Roger Whitney">Roger Whitney</a><nav aria-label="Main"><a href="../window.html" data-home>Home</a><a href="index.html"%s>Blog</a></nav></header>'
END='<footer><p>Written by Roger Whitney, who taught computer science at San Diego State University.</p></footer><script>try{const h=sessionStorage.getItem("life-home");if(h)document.querySelectorAll("[data-home]").forEach(a=>{a.href="../"+h})}catch(e){}</script></body></html>'
who={'@type':'Person','name':S['name'],'jobTitle':'Associate Professor of Computer Science','affiliation':{'@type':'CollegeOrUniversity','name':'San Diego State University'},**({'url':A+'/'} if A else {})}
mark='<p class="smp">Sample post</p>' if S.get('sample') else ''
def img(p,big):
    w,h=size(p['picture']);return f'<img src="../img/{p["picture"]}.jpg" width="{w}" height="{h}" alt="{e(p["alt"])}" style="object-position:{p.get("x",50)}% 60%"'+(' fetchpriority="high">' if big else ' loading="lazy">')
for i,p in enumerate(P):
    f=p['slug']+'.html';path='blog/'+f;ld={'@context':'https://schema.org','@graph':[{'@type':'BlogPosting','headline':p['title'],'description':p['about'],'datePublished':p['date'],'dateModified':p['updated'],'author':who,'articleSection':p['topic'],'wordCount':words(p),'inLanguage':'en',**({'image':f'{A}/img/{p["picture"]}.jpg','mainEntityOfPage':f'{A}/{path}'} if A else {})}]}
    if A: ld['@graph'].append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':A+'/'},{'@type':'ListItem','position':2,'name':'Blog','item':A+'/blog/'},{'@type':'ListItem','position':3,'name':p['title']}]})
    ex=f'<meta property="article:published_time" content="{p["date"]}"><meta property="article:modified_time" content="{p["updated"]}">\n'
    b=''.join(f'<h2>{e(t)}</h2>' if k=='h' else f'<p>{e(t)}</p>' for k,t in p['body']);o=[q for q in P if q is not p][:2]
    keep='<p class="kp"><a href="https://claude.ai/artifact/4iYtmcLpNZvDDPqvE7bNNe#courses" target="_blank" rel="noopener">See his courses and lectures</a></p>' if p['topic']=='Teaching' else ''
    open(f'{out}/{f}','w').write(head(p['title']+' | '+S['name'] if len(p['title'])<45 else p['title'],p['about'],path,p['picture'],p['alt'],'article',ex,ld)+'<body>'+TOP%''+f'<main><article><div class="hd">{mark}<h1>{e(p["title"])}</h1><p class="ab">{e(p["about"])}</p><p class="mt"><time datetime="{p["date"]}">{nice(p["date"])}</time>, {p["topic"]}, {mins(p)} minute read</p></div><figure>{img(p,1)}</figure><div class="tx">{b}{keep}<p class="by"><img src="../img/roger.jpg" width="114" height="142" alt="Roger Whitney"><span><b>Roger Whitney</b><br>Taught computer science at San Diego State University for 42 years.</span></p></div></article><aside aria-label="More to read"><h2>More to read</h2>'+''.join(f'<a href="{q["slug"]}.html"><b>{e(q["title"])}</b><span>{q["topic"]}</span></a>' for q in o)+'</aside></main>'+END)
f=P[0];T=list(dict.fromkeys(p['topic'] for p in P))
ld={'@context':'https://schema.org','@type':'Blog','name':S['name']+', blog','description':S['about'],'author':who,'blogPost':[{'@type':'BlogPosting','headline':p['title'],'datePublished':p['date'],**({'url':f'{A}/blog/{p["slug"]}.html'} if A else {})} for p in P]}
open(out+'/index.html','w').write(head('Blog | '+S['name'],S['about'],'blog/',f['picture'],f['alt'],'website','',ld)+'<body>'+TOP%' aria-current="page"'+f'<main><div class="first"><a href="{f["slug"]}.html">{img(f,1)}<div><h1 class="h">Blog</h1><h2>{e(f["title"])}</h2><p>{e(f["about"])}</p><p class="mt"><time datetime="{f["date"]}">{nice(f["date"])}</time>, {f["topic"]}</p>{mark}</div></a></div><div class="pick" role="group" aria-label="Topic"><button aria-pressed="true">Everything</button>'+''.join(f'<button aria-pressed="false">{t}</button>' for t in T)+'</div><ul class="ls">'+''.join(f'<li data-t="{p["topic"]}"><a href="{p["slug"]}.html"><time datetime="{p["date"]}">{nice(p["date"])}</time><div><h3>{e(p["title"])}</h3><p>{e(p["about"])}</p></div></a></li>' for p in P)+'</ul></main>'+'<script>document.querySelectorAll(".pick button").forEach((b,i,l)=>{b.onclick=()=>{l.forEach(x=>x.setAttribute("aria-pressed",x===b));document.querySelectorAll(".ls li").forEach(q=>{q.hidden=i>0&&q.dataset.t!==b.textContent})}})</script>'+END)
if A:
    rows=[('/',P[0]['updated']),('/blog/',P[0]['updated'])]+[(f'/blog/{p["slug"]}.html',p['updated']) for p in P]
    open(out+'/../sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{e(A+u)}</loc><lastmod>{d}</lastmod></url>\n' for u,d in rows)+'</urlset>\n')
    open(out+'/../robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {A}/sitemap.xml\n')
    r=lambda d:format_datetime(datetime.datetime.fromisoformat(d+'T16:00:00+00:00'))
    open(out+'/feed.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{e(S["name"])}</title><link>{A}/blog/</link><description>{e(S["about"])}</description><language>en</language><atom:link href="{A}/blog/feed.xml" rel="self" type="application/rss+xml"/>\n'+''.join(f'<item><title>{e(p["title"])}</title><link>{A}/blog/{p["slug"]}.html</link><guid>{A}/blog/{p["slug"]}.html</guid><pubDate>{r(p["date"])}</pubDate><description>{e(p["about"])}</description></item>\n' for p in P)+'</channel></rss>\n')
