# every bug the checker found, replayed
from playwright.sync_api import sync_playwright as P
import json
STUB="<!doctype html><body><script>onmessage=(e)=>{(window.__m=window.__m||{});for(const k in e.data)window.__m[k]=e.data[k]};parent.postMessage({home:'ready'},'*')</script>"
def new(b,extra=''):
    c=b.new_context(viewport={'width':1300,'height':840});c.add_init_script(path='/tmp/mockdb.js')
    if extra: c.add_init_script(extra)
    g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:print('   ERR',e));g.route('**/home.html',lambda r:r.fulfill(body=STUB,content_type='text/html'));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://localhost:8310/index.html');g.wait_for_timeout(700);return g
J=lambda g,k:json.loads((g.evaluate("k=>(__db()['site/'+k]||{}).json||'null'",k)))
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
def undo(g): g.click('#toast button');g.wait_for_timeout(300)
def sure(g,t): g.click(f'text="{t}"');g.click(f'text="Press again to {t.lower()}"');g.wait_for_timeout(300)
with P() as p:
    b=p.chromium.launch()
    g=new(b);g.click('#links .new');g.keyboard.type('Secret');g.wait_for_timeout(900);sure(g,'Delete this page');undo(g);g.wait_for_timeout(600);ok('1 delete+undo stays private',J(g,'home') is None or not J(g,'home')['pages'],J(g,'home'));ok('1 page is back',len(J(g,'draft')['pages'])==1)
    g=new(b);g.click('#links >> text="Home page"');(g.click('#links >> text="Look and feel"'),g.click('#s-sky summary'));g.click('#sky button >> nth=4');g.wait_for_timeout(900);g.click('#links >> text="History and undo"');print('   ',g.inner_text('.logs')[:140].replace('\n',' | '));g.click('.log >> nth=0 >> text=Undo this');g.wait_for_timeout(500);h=J(g,'home');ok('1 sky undo not live',h is None or h['sky']==0);ok('1 undone',J(g,'draft')['sky']==0);g.click('text=Put it back');g.wait_for_timeout(500);ok('1 says something to publish','to publish' in g.inner_text('#state'),g.inner_text('#state'));g.click('#publish');g.wait_for_timeout(400);ok('publish works',J(g,'home')['sky']==4)
    # 2 slow storage
    g=new(b,"(()=>{if(window.top!==window)return;const c=window.claude;sessionStorage.setItem('mockdb',sessionStorage.getItem('mockdb')||JSON.stringify({'site/home':{json:JSON.stringify({sky:3,words:{name:'Stored Name'}}),by:'x',at:1},'site/draft':{json:JSON.stringify({sky:3,words:{name:'Stored Name'}}),by:'x',at:1}}));window.claude={use:(n)=>new Promise(r=>setTimeout(()=>r(c.use(n)),13500))}})()")
    g.wait_for_timeout(11800);g.click('#links .new');g.keyboard.type('X');sure(g,'Delete this page');undo(g);g.wait_for_timeout(3500);ok('2 slow storage keeps the site',J(g,'home')['words']['name']=='Stored Name' and J(g,'home')['sky']==3);ok('2 draft merged',J(g,'draft')['words']['name']=='Stored Name' and len(J(g,'draft')['pages'])==1,J(g,'draft')['pages']);ok('2 settled',g.inner_text('#saved')=='Saved',g.inner_text('#saved'))
    # 3 publish part
    g=new(b);g.click('#links .new');g.keyboard.type('Pub');g.wait_for_timeout(800);g.click('#publish');g.wait_for_timeout(300);g.click('#pages .kinds button >> nth=0');g.wait_for_timeout(200);g.keyboard.type('Hello');g.wait_for_timeout(900);g.click('#links >> text="History and undo"');g.click('.log >> nth=0 >> text=Publish this');g.wait_for_timeout(400);h=J(g,'home');bl=[x for q in h['pages'].values() for x in q['blocks'].values()];ok('3a whole block goes live',bl and bl[0].get('type')=='text' and bl[0]['heading']=='Hello',bl)
    g.click('#links >> text="Course files"');g.click('text="Add a link instead"');g.keyboard.type('Paper');g.fill('.rows input >> nth=1','https://arxiv.org');g.wait_for_timeout(900);g.click('#links >> text="History and undo"');g.click('.log >> nth=0 >> text=Publish this');g.wait_for_timeout(400);f=list(J(g,'home')['files'].values());ok('3c link goes live whole',f and f[0].get('cls') and f[0]['url']=='https://arxiv.org',f)
    g.click('#links >> text="All pages"');g.click('.rh');g.click('.rh >> nth=0');sure(g,'Delete this page');g.click('#links >> text="History and undo"');n=g.locator('.log').count();g.locator('.log',has_text='Page').nth(1).get_by_text('Undo this').click();g.wait_for_timeout(300);print('   ',g.inner_text('#toast')[:120]);ok('3b no ghost page',not J(g,'draft')['pages'],J(g,'draft')['pages'])
    # 4 older entries
    g=new(b);g.click('#links .new');g.keyboard.type('Trip');g.wait_for_timeout(800);g.click('#pages .kinds button >> nth=3');g.wait_for_timeout(200)
    for t in('One','Two','Three'): g.click('.add');g.keyboard.type(t);g.wait_for_timeout(850)
    g.reload();g.wait_for_timeout(800);g.click('#links >> text="History and undo"');g.locator('.log').last.get_by_text('Undo this').click();g.wait_for_timeout(300);d=J(g,'draft');its=[i['title'] for q in d['pages'].values() for x in q['blocks'].values() for i in x['items']];ok('4 newer work safe',its==['One','Two','Three'],its);print('   ',g.inner_text('#toast')[:120])
    for i in range(4): g.click('#undo');g.wait_for_timeout(200)
    for i in range(1): print('   after 4 undos',g.inner_text('.logs').count('Taken back'))
    # 5 notice undo
    g=new(b);g.click('#links .new');g.keyboard.type('Mv');g.wait_for_timeout(800);g.click('#pages .kinds button >> nth=0');g.keyboard.type('A');g.click('text="Add a block"');g.click('#pages .kinds button >> nth=0');g.keyboard.type('B');g.wait_for_timeout(800);g.click('text="Move up"');g.wait_for_timeout(200);g.locator('.rows input >> nth=0').fill('B typed');undo(g);d=list(J(g,'draft')['pages'].values())[0];ok('5 move undone, typing kept',[d['blocks'][k]['heading'] for k in d['order']]==['A','B typed'],[d['blocks'][k]['heading'] for k in d['order']])
    # 6 back to live then typing
    g=new(b);g.click('.quick >> text=Office hours');g.keyboard.type('!');g.wait_for_timeout(800);g.click('#links >> text="History and undo"');sure(g,'Go back to what is live');g.click('#links >> text="Home page"');g.click('#s-con summary');g.fill('#phone','111');g.wait_for_timeout(200);ok('6 notice gone after typing',g.locator('#toast').is_hidden())
    # 7 two windows
    g.wait_for_timeout(800);d=J(g,'home') or {};d['words']={'name':'Other Window'};g.evaluate("j=>__other('site/home',{json:j,by:'other',at:Date.now()})",json.dumps(d));g.wait_for_timeout(400);g.click('#links >> text="History and undo"');g.click('.log >> nth=0 >> text=Publish this');g.wait_for_timeout(400);ok('7 other publish kept',J(g,'home')['words']['name']=='Other Window' and J(g,'home')['words']['phone']=='111',J(g,'home')['words'])
    d=J(g,'draft');d['words']['office']='New office';g.click('#links >> text="Home page"');g.click('#s-name summary') ;g.fill('#name','Typing here');g.evaluate("j=>__other('site/draft',{json:j,by:'other',at:Date.now()})",json.dumps(d));g.wait_for_timeout(1500);w=J(g,'draft')['words'];ok('7 both edits kept',w['office']=='New office' and w['name']=='Typing here',w)
    # 8 live preview
    g.click('#mode >> text="Live now"');g.wait_for_timeout(200);g.fill('#name','Not yet');g.wait_for_timeout(200);fr=[x for x in g.frames if 'home' in x.url][0];ok('8 live shows live',fr.evaluate("__m.words.name")=='Other Window',fr.evaluate("__m.words.name"))
    # 10 class change
    g=new(b);g.click('#links >> text="Course files"');g.click('#links >> text="Home page"');g.click('#s-now summary');g.fill('#c-term','Fall 2027');g.click('#links >> text="Course files"');ok('10 class follows',g.eval_on_selector('#files select','e=>e.value').startswith('Fall 2027'))
    # 11 one entry per run, retry
    g=new(b);g.click('#links .new');g.keyboard.type('Bo');g.wait_for_timeout(900);g.keyboard.type('oks');g.wait_for_timeout(900);g.evaluate("__fail=2");g.keyboard.type('!');g.wait_for_timeout(8000);g.click('#links >> text="History and undo"');ok('11 one entry',g.locator('.log').count()==2,g.locator('.log').count());ok('retry saved',list(J(g,'draft')['pages'].values())[0]['title']=='Books!')
