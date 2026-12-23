from playwright.sync_api import sync_playwright as P
import sys
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '1470x840').split('x'));tag=sys.argv[2] if len(sys.argv)>2 else 'k';big='L' in sys.argv[3:]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(path='/tmp/mockdb.js')
    if big: c.add_init_script("localStorage.setItem('whitney-large','1')")
    g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print('CON',m.text[:200]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    f=lambda:next(x for x in g.frames if 'home.html' in x.url or 'page.html' in x.url)
    def ov(n):
        x=g.evaluate("""()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth)o.push('page');for(const e of document.querySelectorAll('#side,#links,#top,#all,.full,#start,#bar'))if(e.offsetParent!==null||getComputedStyle(e).position=='fixed')if(e.clientWidth&&e.scrollWidth>e.clientWidth+1)o.push(e.id+' '+e.scrollWidth+'>'+e.clientWidth);const t=document.querySelector('#top').getBoundingClientRect(),s=document.querySelector('#side').getBoundingClientRect();if(innerWidth>900&&t.left<s.right)o.push('top over side');return o}""");x and print(n,x)
    def shot(n): g.screenshot(path=f'/tmp/{tag}{n}.png');ov(n)
    def m(t):
        if w<=900 and not g.locator('#side').is_visible(): g.click('#menub')
        g.locator('#links button',has_text=t).first.click();g.wait_for_timeout(250)
    g.goto('http://localhost:8310/index.html');g.wait_for_timeout(5000);f().evaluate("World.paused=true;World.step(18,3)");shot(1)
    m('Professor');g.wait_for_timeout(700);f().evaluate("World.paused=true;World.step(6,3)");g.wait_for_timeout(900);shot(2)
    if w<=900 and not g.locator('#side').is_visible(): g.click('#menub')
    g.fill('#fq','no class Thursday');g.wait_for_timeout(300);shot(3);g.keyboard.press('Enter');g.wait_for_timeout(1200);f().evaluate("World.step(1,3)");g.wait_for_timeout(500);shot(4)
    m('Life');m('Add a page');g.wait_for_timeout(1200);shot(5)
    m('Checkup');shot(6);m('Help');shot(7);m('Photos');shot(8)
    m('Professor');m('Look and feel');g.wait_for_timeout(1500);shot(9)
