from playwright.sync_api import sync_playwright as P
import sys
from PIL import Image
S=eval(sys.argv[1]) if len(sys.argv)>1 else [(1470,840,0)]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h,sky in S:
        g=b.new_page(viewport={'width':w,'height':h});g.set_default_timeout(90000);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print('CON',m.text[:300]))
        g.goto('http://localhost:8310/home.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true")
        if sky: g.evaluate("n=>document.querySelectorAll('#skies button')[n].click()",sky)
        g.evaluate("World.step(18,4)");im=[]
        def shot(): g.wait_for_timeout(1300);g.screenshot(path='/tmp/x.png');im.append(Image.open('/tmp/x.png').convert('RGB'))
        g.evaluate("World.park(-1);World.step(.5,20)");shot();g.evaluate("World.step(5,20)");shot()
        for n in (1,2,-2): g.evaluate("n=>{World.park(n);World.step(7,20)}",n);shot();print(n,g.inner_text('#say'),g.evaluate("World.parked"))
        g.evaluate("World.park(0);World.step(6,20)");shot()
        k=980/w if w>h else 420/w;s=Image.new('RGB',(int(w*k)*(2 if w>h else 6),int(h*k)*(3 if w>h else 1)))
        for i,x in enumerate(im): s.paste(x.resize((int(w*k),int(h*k)),Image.LANCZOS),((i%2)*int(w*k),(i//2)*int(h*k)) if w>h else (i*int(w*k),0))
        s.save(f'/tmp/fv-{w}-{sky}.jpg');g.close()
