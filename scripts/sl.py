from playwright.sync_api import sync_playwright as P
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1470,'height':840});g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.set_default_timeout(12000);g.goto('http://localhost:8311/index.html#schedule');g.wait_for_timeout(2500);g.evaluate('World.paused=true');H=lambda:g.inner_text('#s-head h3');R=lambda:g.locator('#s-list tbody tr')
    g.click('#s-mode >> text=All classes');g.wait_for_timeout(700);print('sciences:',H());g.screenshot(path='sl_0.png')
    g.click('.s-many >> text="CS"');g.wait_for_timeout(400);ok('CS only',H()=='62 classes',H());g.click('.s-many >> text="PHYS"');g.wait_for_timeout(300);print('CS+PHYS',H());g.click('.s-many >> text="PHYS"')
    g.click('[data-h=seat]');g.click('[data-h=seat]');g.wait_for_timeout(300);print('most seats:',R().first.inner_text().replace('\t',' | '));g.click('[data-h=a]');g.wait_for_timeout(200);print('earliest:',R().first.inner_text().replace('\t',' | '))
    g.click('[data-h=num]');R().nth(3).locator('.s-b').click();g.wait_for_timeout(300);ok('added',g.locator('#s-list tr.on').count()>=1 and '1 in my week' in g.inner_text('#s-head'));g.click('#s-head >> text=Both');g.wait_for_timeout(700);g.screenshot(path='sl_1.png');n=g.locator('.bk9').count();ok('both',n>60,n)
    g.click('#s-head >> text=Calendar');g.wait_for_timeout(500);g.screenshot(path='sl_2.png');g.locator('.bk9.his').first.click();g.wait_for_timeout(300);ok('press adds','2 in my week' in g.inner_text('#s-head'),g.inner_text('#s-head'));g.click('#s-do >> text=Undo');g.wait_for_timeout(200);ok('undo','1 in my week' in g.inner_text('#s-head'));g.click('#s-do >> text=Redo');g.wait_for_timeout(200);ok('redo','2 in my week' in g.inner_text('#s-head'));g.keyboard.press('Control+z');g.wait_for_timeout(200);ok('undo key','1 in my week' in g.inner_text('#s-head'))
    g.fill('.s-q','CS 210, CS 370, PHYS 196');g.wait_for_timeout(500);s=g.evaluate("[...new Set([...document.querySelectorAll('.bk9 b')].map(x=>x.textContent))].sort().join()");print('commas:',H(),s);g.click('#s-head >> text=List');g.wait_for_timeout(300);g.screenshot(path='sl_3.png')
    g.click('.s-many >> text="All"');g.wait_for_timeout(300);print('commas, all subjects',H());g.click('[data-h=add]');g.wait_for_timeout(300);ok('add all',g.inner_text('[data-h=add]')=='Remove all',g.inner_text('#s-say'));print(g.inner_text('#s-say'));g.click('#s-do >> text=Undo')
    g.fill('.s-q','');g.wait_for_timeout(300);g.click('#s-pane >> text=Only the classes I added');g.wait_for_timeout(300);ok('only mine',H()=='1 class',H());g.click('#s-pane >> text=Only the classes I added');
    for x in('Arts and Letters','Education','Engineering','Fowler Business','Health and Human','Professional Studies','Other'): g.click(f'#s-pane >> text={x}')
    g.wait_for_timeout(700);ok('every class',H().startswith('5,9'),H());print(H());t=g.evaluate("(()=>{const t=performance.now();document.querySelector('[data-h=title]').click();return performance.now()-t})()");print('sort ms',round(t))
    g.reload();g.wait_for_timeout(2500);ok('opens where he left',g.locator('#s-mode [data-m=all]').get_attribute('aria-pressed')=='true')
    for w,h in((1280,640),(1024,600),(2560,1080),(390,844),(820,1180),(844,390),(320,568)):
        g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(700)
        for v in('List','Both'):
            g.click(f'#s-head >> text="{v}"');g.wait_for_timeout(400);bad=g.evaluate("[...document.querySelectorAll('#plan *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&!e.closest('#s-list')&&!e.closest('#s-mode')&&(r.right>innerWidth+1||r.left<-1)}).length");g.screenshot(path=f'sl_{w}_{v}.png');ok(f'{w} {v}',not bad and g.evaluate("document.querySelector('#s-list').clientHeight")>=140,(bad,g.evaluate("document.querySelector('#s-list').clientHeight")))
    for w,h in((1470,840),(1280,720),(1920,1000)):
        g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(500);g.fill('.s-q','');g.click('#s-head >> text="List"');g.wait_for_timeout(500);print(w,'table',g.evaluate("[document.querySelector('#s-list').scrollWidth,document.querySelector('#s-list').clientWidth]"))
        if w==1470:
            g.screenshot(path='sl_0.png')
