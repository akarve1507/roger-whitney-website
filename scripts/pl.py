from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2000,1760));k=0;ext=[]
    for w,h in((1470,840),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h});g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('request',lambda r:ext.append(r.url) if 'eli.sdsu' in r.url else 0);c.on('page',lambda x:print('NEW TAB',x.url));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(500)
        def sh():
            global k
            g.screenshot(path='/tmp/q.png');im=Image.open('/tmp/q.png').convert('RGB')
            if w>1000: S.paste(im.resize((660,377)),((k%3)*670,(k//3)*387))
            else: S.paste(im.resize((280,606)),((k-9)*290,1165))
            k+=1
        T=lambda q:g.inner_text(q)
        g.click('#toplan');g.wait_for_timeout(1500);sh();print('rows',g.locator('#po tbody tr').count(),T('#pn')[:60])
        g.fill('#pq','cs 635, cs 668, whitney');g.wait_for_timeout(500);print('found',g.locator('#po tbody tr').count(),[x[:90].replace('\n',' ').replace('\t',' | ') for x in g.locator('#po tbody tr').all_inner_texts()[:5]]);sh()
        g.fill('#pq','');g.wait_for_timeout(300);g.click('#ps button[data-s="CS"]');g.wait_for_timeout(200);n=g.locator('#po tbody tr').count()
        for i in(2,5,9):g.click(f'#po .ad >> nth={i}');g.wait_for_timeout(120)
        print('CS',n,'mine',T('#pk'));g.click('#pun');g.wait_for_timeout(100);print('undo',T('#pk'));g.click('#po .ad >> nth=9')
        g.click('#pl button >> nth=3');g.wait_for_timeout(200);g.click('#pv button >> nth=1');g.wait_for_timeout(400);sh();print('week blocks',g.locator('.week .c').count())
        g.click('#pv button >> nth=2');g.wait_for_timeout(400);sh();print('mine week',g.locator('.week .c').count(),'clash',g.locator('.hit').count());g.click('#pt button >> nth=1');g.wait_for_timeout(1200);print('fall mine',T('#pk'));g.click('#pt button >> nth=0');g.wait_for_timeout(500);print('spring mine',T('#pk'))
        g.click('#pcl');g.click('#pcl');g.wait_for_timeout(100);print('clear',T('#pk'));g.keyboard.press('Escape');g.wait_for_timeout(300);print('closed',g.evaluate('plan.hidden'))
        i=g.evaluate("COURSES.findIndex(c=>c[0]==2019&&c[1]=='f'&&c[2]=='CS 635')");g.evaluate(f"__open({i})");g.wait_for_timeout(900);g.click('#files .lec:not([hidden]) a >> nth=3');g.wait_for_timeout(3500);print(T('#sh1'),'|',T('#sn'),'| pages',g.locator('.doc canvas').count(),'painted',g.evaluate("[...document.querySelectorAll('.doc canvas')].filter(c=>c.dataset.done).length"),'|',T('#sb'));sh()
        g.click('#snx');g.wait_for_timeout(2500);print(' next',T('#sh1'));sh() if w>1000 else 0;g.click('#sb');g.wait_for_timeout(300);print(' back: course open',g.evaluate('dlg.open'))
        g.click('#kinds a >> nth=0');g.wait_for_timeout(1500);print(T('#sh1'));g.click('#sb')
        i=g.evaluate("COURSES.findIndex(c=>c[0]==1997&&c[2]=='CS 535')");g.evaluate(f"__open({i})");g.wait_for_timeout(600);g.click('#files .lec:not([hidden]) a >> nth=2');g.wait_for_timeout(1200);print(T('#sh1'),len(T('.doc')));sh();g.click('#sb');print('wide',g.evaluate("document.documentElement.scrollWidth>innerWidth"));c.close()
    print('old site requests',ext);S.save('/tmp/pl.jpg',quality=88)
