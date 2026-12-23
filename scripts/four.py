from playwright.sync_api import sync_playwright as P
import sys
from PIL import Image
w,h,sky=eval(sys.argv[1]) if len(sys.argv)>1 else (1470,840,0);L=eval(sys.argv[2]) if len(sys.argv)>2 else [1,2,3]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':w,'height':h});g.set_default_timeout(90000);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print('CON',m.text[:600]))
    g.goto('http://localhost:8310/home.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true")
    if sky: g.evaluate("n=>document.querySelectorAll('#skies button')[n].click()",sky)
    g.evaluate("World.step(18,4)");im=[]
    for n in L:
        g.evaluate("n=>World.look(n)",n)
        for q,s in ((-1,.45),(-1,5),(1,6)): 
            if q==-1 and s<1: g.evaluate("World.park(0);World.step(5,8)")
            g.evaluate("([q,s])=>{World.park(q);World.step(s,16)}",[q,s]);g.wait_for_timeout(1000);g.screenshot(path='/tmp/x.png');im.append(Image.open('/tmp/x.png').convert('RGB'))
    k=650/w;s=Image.new('RGB',(3*650,int(h*k)*len(L)))
    for i,x in enumerate(im): s.paste(x.resize((650,int(h*k)),Image.LANCZOS),((i%3)*650,(i//3)*int(h*k)))
    s.save('/tmp/four.jpg',quality=90)
