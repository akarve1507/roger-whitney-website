from playwright.sync_api import sync_playwright as P
from PIL import Image
import sys
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for r,(w,h) in enumerate(((1470,840),(390,844))):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' else 0);g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1800);g.evaluate("World.paused=true;World.step(12,30)");g.click('[data-page=about]');g.wait_for_timeout(300);g.evaluate("World.step(.2,5)");ims=[]
        for n in range(6):
            g.evaluate(f"About6.to({n},false)")
            if n in(1,5): g.evaluate("About6.paint(1.0)");g.wait_for_timeout(1100);g.screenshot(path='q.png');ims.append(Image.open('q.png').convert('RGB'))
            g.evaluate("About6.paint(3)");
            if n==2: g.evaluate("About6.paint(9)");
            g.evaluate("About6.paint(12)");g.wait_for_timeout(1000)
            if n==3: g.evaluate("document.querySelectorAll('#ay button')[2].click();About6.paint(12)")
            if n==1: g.mouse.move(*( (1000,300) if r==0 else (120,150)));g.evaluate("About6.paint(12)")
            g.wait_for_timeout(200);g.screenshot(path='q.png');ims.append(Image.open('q.png').convert('RGB'))
        W=980 if r==0 else 480;H=W*h//w;S=Image.new('RGB',(W*(2 if r==0 else 4)+10,(H+6)*(4 if r==0 else 2)))
        c=2 if r==0 else 4
        for k,i in enumerate(ims): S.paste(i.resize((W,H)),(k%c*(W+3),k//c*(H+6)))
        S.save(f'ab{r}.jpg',quality=88);g.close()
