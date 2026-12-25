from playwright.sync_api import sync_playwright as P
import json,re
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
# one saved place shared by the website and the admin, as on the real address; ?who=guest has no right to change
mock=open('/tmp/mockdb.js').read().replace('sessionStorage','localStorage').replace("if (window.top !== window) return;","if (window.top !== window) return; const G=localStorage.getItem('guest');").replace("n==='assets'?assets:null","n==='assets'?(G?null:assets):null")
mock+="\naddEventListener('storage',e=>{});"
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(mock)
    def new(h=''):
        g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('requestfailed',lambda r:None);g.on('response',lambda r:r.status>=400 and print('404',r.url));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://localhost:8311/index.html'+h);return g
    g=new();g.wait_for_timeout(5000);ok('no bar',g.locator('#ways').is_hidden());ok('first look',g.evaluate("[document.body.dataset.nav,document.body.dataset.icons,document.body.classList.contains('lft'),document.documentElement.className,World.paused,document.querySelector('#films [aria-pressed=true]').textContent,document.querySelector('#lights [aria-pressed=true]').textContent].join()")=='1,1,true,,false,1 Walk,3 Sweep',g.evaluate("[document.body.dataset.nav,document.body.dataset.icons,document.body.classList.contains('lft'),document.documentElement.className,World.paused,document.querySelector('#films [aria-pressed=true]').textContent,document.querySelector('#lights [aria-pressed=true]').textContent].join()"));g.wait_for_timeout(5000);g.screenshot(path='cn_home.png');g.close()
    a=new('#admin');a.wait_for_timeout(6000);A=next(x for x in a.frames if x.url.endswith('admin.html'));ok('admin opens',A.locator('#state').inner_text()=='Everything is live',A.locator('#state').inner_text());ok('door shut',A.locator('#door').is_hidden());a.screenshot(path='cn_admin.png')
    A.evaluate("document.querySelector('#links').querySelectorAll('button').forEach(b=>0)")
    A.click('#links >> text="Home page"');a.wait_for_timeout(500)
    A.click('#s-con summary');A.fill('#office','Office GMCS 999');A.evaluate("document.querySelector('#hours').value='Monday, 1 to 2 pm';document.querySelector('#hours').oninput()")
    A.click('#back');A.click('#s-now summary');A.fill('#c-where','P 200');A.click('#back')
    A.click('#s-notice summary');A.check('#n-on');A.fill('#n-text','No class today. See you on Thursday.');a.wait_for_timeout(1200);A.click('#back')
    A.evaluate("document.querySelectorAll('#nav button')[2].click()");a.wait_for_timeout(300);A.evaluate("document.querySelectorAll('#sky button')[1].click()");a.wait_for_timeout(1200)
    v=new();v.wait_for_timeout(4000);ok('draft stays private',v.inner_text('#home .con').find('999')<0 and v.locator('#bell').is_hidden())
    A.click('#publish');a.wait_for_timeout(1500);print(A.locator('#toast').inner_text().replace('\n',' | '))
    v.reload();v.wait_for_timeout(5000);q=v.inner_text('#home .box');ok('website shows it','GMCS 999' in q and 'Monday, 1 to 2 pm' in q and 'P 200' in q,q);ok('announcement',v.inner_text('#bell')=='No class today. See you on Thursday.');ok('buttons and sky',v.evaluate("[document.body.dataset.nav,document.querySelector('#skies [aria-pressed=true]').textContent].join()").startswith('3,') and 'Mist' in v.evaluate("document.querySelector('#skies [aria-pressed=true]').textContent"));v.wait_for_timeout(6000);v.screenshot(path='cn_pub.png')
    # own page
    A.evaluate("(()=>{})()");A.click('#links >> text="Add a page"');a.wait_for_timeout(600);A.fill('[data-k="p-title"]','Advice for students');a.wait_for_timeout(900);a.screenshot(path='cn_page0.png')
    A.evaluate("[...document.querySelectorAll('button')].find(b=>/^Text/.test(b.textContent)&&b.offsetWidth).click()");a.wait_for_timeout(700);A.fill('[data-k="heading"]','Start early');A.fill('[data-k="text"]','Read the assignment on the first day.');a.wait_for_timeout(1200);A.click('#publish');a.wait_for_timeout(1500)
    v.reload();v.wait_for_timeout(4000);v.click('[data-page=library]');v.wait_for_timeout(900);ok('page in Library','Advice for students' in v.inner_text('.v9'),v.inner_text('.v9')[:200]);v.screenshot(path='cn_lib.png')
    if 'Advice for students' in v.inner_text('.v9'):
        v.click('text=Advice for students');v.wait_for_timeout(1500);F=next(x for x in v.frames if 'page.html' in x.url);ok('page opens','Read the assignment' in F.inner_text('#pane'));v.screenshot(path='cn_page.png');F.click('#back');v.wait_for_timeout(400);ok('back to Library',v.locator('#pg9').count()==0 and 'Advice' in v.evaluate("document.activeElement.textContent"))
    # course rename and hide, schedule first
    A.click('#links >> text="Courses page"');a.wait_for_timeout(800);a.screenshot(path='cn_c.png')
    # undo of a published change takes it off the website
    A.click('#links >> text="History and undo"');a.wait_for_timeout(700);print(A.locator('.logs').inner_text()[:260].replace('\n',' | '))
    # live, with the page open
    v.goto('http://localhost:8311/index.html');v.wait_for_timeout(2500);s=json.loads(v.evaluate("__db()['site/home'].json"));s['words']['office']='Office GMCS 1';v.evaluate("j=>__other('site/home',{json:j,by:'x',at:1})",json.dumps(s));v.wait_for_timeout(400);ok('changes while open','GMCS 1' in v.inner_text('#home .con') and '999' not in v.inner_text('#home .con'))
    a.bring_to_front();A.click('#tosite');a.wait_for_timeout(5000);ok('open the website',a.locator('#home h1').count()==1 and a.locator('#pg9').count()==0,a.url)
    a.evaluate("localStorage.setItem('guest','1')");z=new('#admin');z.wait_for_timeout(4000);Z=next(x for x in z.frames if x.url.endswith('admin.html'));ok('visitor is turned away',Z.locator('#door').inner_text().startswith('This page is for Roger Whitney'),Z.locator('#door').inner_text());z.screenshot(path='cn_guest.png')
    for w,h in((390,844),(844,390)):
        m=b.new_context(viewport={'width':w,'height':h}).new_page();m.goto('http://localhost:8311/index.html#admin');m.wait_for_timeout(4500);m.screenshot(path=f'cn_a{w}.png');m.goto('http://localhost:8311/index.html');m.reload();m.wait_for_timeout(9000);m.screenshot(path=f'cn_h{w}.png')
