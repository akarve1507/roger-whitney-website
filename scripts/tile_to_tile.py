from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2100,1500))
    for n,(w,h) in enumerate([(1470,840),(621,1021),(390,844)]):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(1200)
        F=lambda:g.evaluate("(()=>{const f=World.frame();return [f.left,f.bottom-14*f.unit,f.width,14*f.unit]})()")
        l,t,pw,ph=F();g.mouse.click(l+pw*.5,t+ph*.3);g.evaluate("World.step(2,12)");g.wait_for_timeout(1800);seen=[]
        for way in (1,3,4,2,0):
            g.click(f'#ways button >> nth={way}');g.evaluate("World.step(1,6)")
            for a,c in((.2,.1),(.8,.53),(.5,.89)):
                l,t,pw,ph=F();x,y=l+pw*a,t+ph*c;g.mouse.move(x,y);g.evaluate("World.step(.2,2)");hov=g.inner_text('#say b') if g.locator('#say b').count() else '';g.mouse.click(x,y);g.evaluate("World.step(.3,2)");g.wait_for_timeout(120);T=g.inner_text('#ct');seen.append(T==hov and g.evaluate("dlg.open"))
        g.mouse.move(3,h/2);g.evaluate("World.step(1,5)");g.wait_for_timeout(1700);r=g.evaluate("(()=>{const d=dlg.getBoundingClientRect(),s=say.getBoundingClientRect();return [d.left,d.top,s.bottom,say.textContent]})()") if False else g.evaluate("(()=>{const d=dlg.getBoundingClientRect(),s=document.querySelector('#say').getBoundingClientRect();return [d.left|0,d.top|0,s.top|0,s.bottom|0,document.querySelector('#say').textContent]})()")
        print(seen);print(w,h,sum(seen),len(seen),[int(v) for v in F()],r);g.screenshot(path=f'sw{n}.png');k=.68 if n==0 else .8;im=Image.open(f'sw{n}.png').convert('RGB');S.paste(im.resize((int(w*k),int(h*k)),Image.LANCZOS),[(0,0),(1010,0),(1520,0)][n])
        if n==0:
            g.click('#ways button >> nth=2');g.wait_for_timeout(2800);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((999,571)),(0,580))
        if n==1: g.click('#ways button >> nth=3');g.wait_for_timeout(2500);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((434,714)),(1010,830))
        g.keyboard.press('Escape');g.evaluate("World.step(2,10)");g.wait_for_timeout(600);print('  closed',not g.evaluate("dlg.open"),[int(v) for v in F()],g.evaluate("getComputedStyle(document.querySelector('#home .box')).visibility"));g.close()
    S.crop((0,0,2100,1550)).save('sw.jpg',quality=88)
