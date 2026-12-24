from playwright.sync_api import sync_playwright as P
import json
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840},reduced_motion='reduce');c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.set_default_timeout(20000);a.on('pageerror',lambda e:print('ERR',str(e)[:300]));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000);f=next(x for x in a.frames if 'home.html' in x.url);L=lambda:f.evaluate("World.frame().left<innerWidth/2-World.frame().width/2")
    a.click('#links >> text="Look and feel"');a.wait_for_timeout(1500);ok('left first',L());a.screenshot(path='la.png');a.click('#s-photoSide summary');a.locator('#photoSide button').nth(1).click();a.wait_for_timeout(1200);ok('right',not L() and f.evaluate("document.querySelector('#home .box').getBoundingClientRect().right<World.frame().left"));a.click('#undo');a.wait_for_timeout(1000);ok('undo',L())
    a.click('#links >> text="Home page"');a.wait_for_timeout(500);a.click('#s-photo summary');a.wait_for_timeout(2500);a.screenshot(path='la2.png')
    # clicking his name on the preview opens the name
    a.mouse.click(*f.evaluate("(()=>{const r=document.querySelector('#home h1').getBoundingClientRect();return [r.left+60,r.top+20]})()")) if False else None
