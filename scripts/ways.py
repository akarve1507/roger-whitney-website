from playwright.sync_api import sync_playwright as P
from PIL import Image
import sys
sky=int(sys.argv[1]) if len(sys.argv)>1 else 0
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(1960,1690))
    g=b.new_page(viewport={'width':1470,'height':840});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate(f"document.querySelectorAll('#skies button')[{sky}].click();World.paused=true;World.step(12,30)");g.wait_for_timeout(1500);g.click('#now')
    for i in range(5):
        g.click(f'#ways button >> nth={i}');g.wait_for_timeout(1000);g.mouse.move(5,5);g.screenshot(path=f'w{i}.png');S.paste(Image.open(f'w{i}.png').convert('RGB').resize((980,560)),((i%2)*980,(i//2)*563))
        print(i+1,g.evaluate("[...document.querySelectorAll('#files a')].filter(a=>{const r=a.getBoundingClientRect(),f=files.getBoundingClientRect();return r.bottom<=f.bottom+2}).length"),g.evaluate("(()=>{const c=document.querySelector('#cd'),w=ways.getBoundingClientRect(),f=files.getBoundingClientRect();return [c.scrollWidth<=c.clientWidth+1,c.scrollHeight<=c.clientHeight+1,f.bottom<w.top||f.right<w.left||f.left>w.right]})()"))
    g.click('#cx');g.wait_for_timeout(600);print('back',g.evaluate("[dlg.open,getComputedStyle(document.querySelector('#home .box')).visibility]"))
    S.save('ways.jpg',quality=88)
