from playwright.sync_api import sync_playwright as P
import json
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.set_default_timeout(9000);a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(3500)
    f=next(x for x in a.frames if 'home.html' in x.url);J=lambda k:json.loads(a.evaluate("k=>(__db()['site/'+k]||{}).json||'null'",k))
    a.click('#links >> text="Look and feel"');a.wait_for_timeout(500);a.screenshot(path='xa0.png')
    a.click('#s-light summary');a.wait_for_timeout(300);ok('11 lights',a.locator('#flash button').count()==11);a.locator('#flash button >> nth=9').evaluate('e=>e.click()');a.wait_for_timeout(500);ok('preview light',f.evaluate("document.querySelector('#lights [aria-pressed=true]').textContent")=='10 Lanterns')
    a.click('#sp-light >> text=Faster');a.wait_for_timeout(200);a.click('#sp-light >> text=Faster');a.wait_for_timeout(1000);ok('fastest',a.inner_text('#sp-light .spd > b')=='Very fast');ok('--lp',f.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--lp')")[:4]=='0.43',f.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--lp')"));a.screenshot(path='xa1.png')
    a.locator('#flash button >> nth=0').evaluate('e=>e.click()');a.wait_for_timeout(300);ok('Flash keeps its own speed',a.inner_text('#sp-light .spd > b')=='Normal')
    a.click('#back');a.click('#s-film summary');a.locator('#film button >> nth=3').evaluate('e=>e.click()');a.click('#sp-film >> text=Slower');a.wait_for_timeout(900);d=J('draft');ok('saved',d['pace']['film']=={'3':1} and d['pace']['light']=={'9':4},d.get('pace'))
    a.click('#back');a.click('#s-way summary');a.locator('#way button >> nth=2').evaluate('e=>e.click()');a.wait_for_timeout(900);ok('way shows a course',f.evaluate("dlg.open&&dlg.dataset.way")=='3',f.evaluate("[dlg.open,dlg.dataset.way]"));a.screenshot(path='xa2.png')
    a.click('#back');a.click('#s-nav summary');a.locator('#nav button >> nth=2').evaluate('e=>e.click()');a.wait_for_timeout(700);ok('nav',f.evaluate("document.body.dataset.nav")=='3');a.wait_for_timeout(5000);a.screenshot(path='xa3.png')
    a.click('#publish');a.wait_for_timeout(900);h=J('home');ok('live',h and h['nav']==2 and h['way']==2 and h['pace']['film']=={'3':1},h and [h.get('nav'),h.get('way'),h.get('pace')])
    a.click('#links >> text="History and undo"');a.wait_for_timeout(400);print(a.inner_text('.logs')[:600].replace('\n',' | '));a.reload();a.wait_for_timeout(3500);f=next(x for x in a.frames if 'home.html' in x.url);ok('kept after reload',f.evaluate("[document.body.dataset.nav,dlg.dataset.way].join()")=='3,3')
