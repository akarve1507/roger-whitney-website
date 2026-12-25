"""Reads every page the way a search engine does and says what is missing"""
import sys,glob,json,re,os
from html.parser import HTMLParser
import xml.dom.minidom as X
root=sys.argv[1];live=len(sys.argv)>2;bad=[];titles={};n=0
class R(HTMLParser):
    def __init__(s): super().__init__();s.m={};s.h=[];s.img=[];s.a=[];s.t='';s.lk={};s.on=None;s.ld='';s.lang=''
    def handle_starttag(s,t,a):
        a=dict(a);s.on=t
        if t=='html': s.lang=a.get('lang','')
        if t=='meta' and (a.get('name') or a.get('property')): s.m[a.get('name') or a.get('property')]=a.get('content','')
        if t=='link': s.lk[a.get('rel')]=a.get('href')
        if t in('h1','h2','h3'): s.h.append(t)
        if t=='img': s.img.append(a)
        if t=='a': s.a.append(a.get('href',''))
        if t=='script': s.on='ld' if a.get('type')=='application/ld+json' else 'js'
    def handle_endtag(s,t): s.on=None
    def handle_data(s,d):
        if s.on=='title': s.t+=d
        if s.on=='ld': s.ld+=d
for f in sorted(glob.glob(root+'/blog/*.html')):
    r=R();r.feed(open(f).read());b=os.path.basename(f);n+=1;q=lambda ok,w:ok or bad.append((b,w))
    q(10<=len(r.t)<=62,'title length %d'%len(r.t));q(r.t not in titles,'same title');titles[r.t]=1;d=r.m.get('description','');q(60<=len(d)<=160,'description length %d'%len(d));q(r.h.count('h1')==1,'h1');q(r.lang=='en','lang')
    q(all(i.get('alt') and i.get('width') and i.get('height') for i in r.img),'picture words or size');q(os.path.getsize(f)<60000,'heavy')
    try: json.loads(r.ld)
    except Exception: bad.append((b,'structured data'))
    for h in r.a:
        if not h.startswith('http') and not os.path.exists(os.path.join(os.path.dirname(f),h)): bad.append((b,'link '+h))
    for i in r.img: q(os.path.exists(os.path.join(os.path.dirname(f),i['src'])),'picture '+i['src'])
    for k in('og:title','og:description','og:type','twitter:card'): q(k in r.m,k)
    if live: q('canonical' in r.lk,'canonical');q('og:image' in r.m,'share picture');q('noindex' not in r.m.get('robots',''),'hidden from search')
    else: q('noindex' in r.m.get('robots',''),'a sample must stay out of search')
if live:
    s=X.parse(root+'/sitemap.xml');q9=[u.firstChild.data for u in s.getElementsByTagName('loc')];X.parse(root+'/blog/feed.xml')
    if len(q9)!=n+1: bad.append(('sitemap',len(q9)))
print(n,'pages read,',len(bad),'problems');[print('  ',*b) for b in bad]
