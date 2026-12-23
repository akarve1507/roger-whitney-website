from playwright.sync_api import sync_playwright as P
from PIL import Image
I="COURSES.findIndex(c=>c[0]==2019&&c[1]=='f'&&c[2]=='CS 635')"
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2000,1760))
    for n,(w,h) in enumerate([(1470,840),(621,1021)]):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(1500)
        for i in(0,1):
            g.click(f'#ways button:not(#tofiles) >> nth={i}');g.evaluate(f"__open({I});World.step(1.5,9)");g.wait_for_timeout(1300)
            if i==0: g.hover('#also .dot >> nth=8');g.wait_for_timeout(30)
            g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB');S.paste(im.resize((990,566) if n==0 else (440,723)),(i*1000,0) if n==0 else (i*450,1160))
            g.click('.drop >> nth=1');g.wait_for_timeout(300);print(w,i,'assignments',g.evaluate("[...document.querySelectorAll('.lec')].map(e=>e.hidden)"));
            if n==0: g.mouse.move(5,5);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((990,566)),(i*1000,580))
            g.click('.drop >> nth=1');print('  closed',g.evaluate("[...document.querySelectorAll('.lec')].map(e=>e.hidden)"));g.click('.drop >> nth=0')
            print('  fits',g.evaluate("(()=>{const c=document.querySelector('#cd');return [c.scrollWidth<=c.clientWidth+1,c.scrollHeight<=c.clientHeight+1,files.clientHeight,files.scrollWidth<=files.clientWidth+1]})()"))
            if i==1: g.click('#s2');print('  later',g.inner_text('#cw'));g.click('#s1');g.click('#s1');print('  earlier',g.inner_text('#cw'))
            g.click('#cp' if n==0 and i==1 else '#cx');g.wait_for_timeout(200);print('  back',not g.evaluate("dlg.open"))
        g.close()
    S.save('ways.jpg',quality=88)
