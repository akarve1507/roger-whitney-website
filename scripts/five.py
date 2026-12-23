from playwright.sync_api import sync_playwright as P
from PIL import Image
I="COURSES.findIndex(c=>c[0]==2019&&c[1]=='f'&&c[2]=='CS 635')"
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2000,1790))
    for n,(w,h) in enumerate([(1470,840),(621,1021)]):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(800)
        for k,i in enumerate((2,3,4)):
            g.click(f'#ways button:not(#tofiles) >> nth={i}');g.evaluate(f"__open({I});World.step(1.5,9)");g.wait_for_timeout(3200);g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB')
            S.paste(im.resize((990,566)) if n==0 else im.resize((325,534)),((k%2)*1000,(k//2)*580) if n==0 else (1000+k*333,580))
            g.click('.drop >> nth=1');g.wait_for_timeout(300);a=g.evaluate("[...document.querySelectorAll('.lec')].map(e=>getComputedStyle(e).display!='none')")
            if n==0 and i<4: g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((990,566)),((i-2)*1000,1200))
            g.click('.drop >> nth=1');g.wait_for_timeout(200);c=g.evaluate("[...document.querySelectorAll('.lec')].map(e=>getComputedStyle(e).display!='none')");g.click('.drop >> nth=0')
            print(w,i+1,a,c,g.evaluate("(()=>{const c=document.querySelector('#cd');return [c.scrollWidth<=c.clientWidth+1,c.scrollHeight<=c.clientHeight+1,files.clientHeight,getComputedStyle(cp).display]})()"),g.evaluate("dlg.open"))
            g.mouse.click(w-15 if n==0 else 5,300 if n==0 else 150);g.wait_for_timeout(300);print('  empty click closes',not g.evaluate("dlg.open"))
        g.close()
    S.save('five.jpg',quality=88)
