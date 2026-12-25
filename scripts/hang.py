import time
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in((390,844),(844,390),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h});m=c.new_page();m.on('pageerror',lambda e:print('ERR',str(e)[:200]));m.on('dialog',lambda d:(print('DIALOG',d.type),d.accept()))
        def go(u,wait='load'):
            t=time.time()
            try: m.goto(u,wait_until=wait,timeout=45000);print(w,u[-12:],round(time.time()-t,1))
            except Exception as e: print(w,u[-12:],'STALL',str(e)[:60])
        go('http://localhost:8311/index.html');m.wait_for_timeout(9000);m.screenshot(path=f'cn_h{w}.png')
        go('http://localhost:8311/index.html#admin');m.wait_for_timeout(3000)
        try: print('admin' , any(f.url.endswith('admin.html') for f in m.frames));m.screenshot(path=f'cn_a{w}.png')
        except Exception as e: print('shot',str(e)[:50])
        go('http://localhost:8311/index.html');m.wait_for_timeout(1500);print('site',m.locator('#home h1').count());c.close()
