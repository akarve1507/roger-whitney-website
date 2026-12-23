from playwright.sync_api import sync_playwright as P
from PIL import Image
import sys
sky=int(sys.argv[1]) if len(sys.argv)>1 else 0;W,H=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '1470x840').split('x'));pt=(int(W*.7),int(H*.33))
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);w=980 if W>H else 390;h=int(H*w/W);n=2 if W>H else 5;S=Image.new('RGB',(n*w,(3 if W>H else 1)*h))
    g=b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate(f"document.querySelectorAll('#skies button')[{sky}].click();World.paused=true;World.step(12,30)");g.wait_for_timeout(1500)
    for i in range(5):
        g.click(f'#ways button >> nth={i}');g.click('#cx');g.wait_for_timeout(150);g.mouse.click(*pt);g.evaluate("World.step(1,3)");g.wait_for_timeout(3600);g.mouse.move(5,5);g.screenshot(path=f'w{i}.png');S.paste(Image.open(f'w{i}.png').convert('RGB').resize((w,h)),((i%n)*w,(i//n)*h))
        print(i+1,g.evaluate("ct.textContent"),g.evaluate("(()=>{const c=document.querySelector('#cd'),w=ways.getBoundingClientRect(),f=files.getBoundingClientRect();return [c.scrollWidth<=c.clientWidth+1,c.scrollHeight<=c.clientHeight+1,f.bottom<=w.top+1,f.height|0,files.scrollWidth<=files.clientWidth+1]})()"));g.click('#cx');g.wait_for_timeout(200)
    S.save('ways.jpg',quality=88)
