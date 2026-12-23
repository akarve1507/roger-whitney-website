from playwright.sync_api import sync_playwright as P
import sys
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '1470x840').split('x'));tag=sys.argv[2] if len(sys.argv)>2 else 'k'
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(path='/tmp/mockdb.js');g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print('CON',m.text[:200]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    f=lambda:next(x for x in g.frames if 'home.html' in x.url or 'page.html' in x.url);ov=lambda:g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('#nav').scrollWidth-document.querySelector('#nav').clientWidth]")
    g.goto('http://localhost:8310/index.html');g.wait_for_timeout(5000);f().evaluate("World.paused=true;World.step(18,3)");g.screenshot(path=f'/tmp/{tag}1.png');print(ov())
    g.click('.site >> nth=0');g.wait_for_timeout(700);f().evaluate("World.paused=true;World.step(6,3)");g.wait_for_timeout(900);g.screenshot(path=f'/tmp/{tag}2.png');print(ov())
    g.click('#site');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/{tag}3.png');g.click('#menu button >> nth=1');g.wait_for_timeout(500);g.click('#pages .big');g.keyboard.type('Mountains');g.click('#pages .kinds button >> nth=0');g.keyboard.type('Sierra Nevada');g.wait_for_timeout(1500);g.screenshot(path=f'/tmp/{tag}4.png');print(ov())
    g.click('#site');g.click('#menu button >> nth=0');g.click('#nav >> text="Course files"');g.wait_for_timeout(1500);g.screenshot(path=f'/tmp/{tag}5.png')
    g.click('#nav >> text="Home"');g.click('#s-sky summary');g.click('#sky button >> nth=4');g.wait_for_timeout(300);f().evaluate("World.step(6,3)");g.wait_for_timeout(900);g.screenshot(path=f'/tmp/{tag}6.png')
    g.click('#me');g.wait_for_timeout(300);g.click('#menu >> text="Log out"');g.wait_for_timeout(2800);g.screenshot(path=f'/tmp/{tag}7.png');g.click('#login');g.wait_for_timeout(1200);g.screenshot(path=f'/tmp/{tag}8.png')
