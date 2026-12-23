from playwright.sync_api import sync_playwright as P
from PIL import Image
import sys,io
kinds=[int(x) for x in sys.argv[1].split(',')];T=[.5,1.2,2,2.9,3.8,4.8,5.9,7.5]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':760,'height':450});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;window.__ev=[]")
    S=Image.new('RGB',(4*480,284*2*len(kinds)))
    for r,k in enumerate(kinds):
        g.evaluate(f"World.film({k})");last=0
        for n,t in enumerate(T):
            g.evaluate(f"World.step({t-last},{max(3,int((t-last)*12))})");last=t;im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))).resize((480,284));S.paste(im,((n%4)*480,(r*2+n//4)*284))
        print(k,g.evaluate("document.querySelector('#home').className"))
    S.save('/tmp/strip.jpg',quality=85)
