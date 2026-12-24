from playwright.sync_api import sync_playwright as P
from PIL import Image
S=Image.new('RGB',(2640,1900))
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for r,(w,h) in enumerate(((1470,840),(1280,640),(1024,600),(390,844),(844,390))):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' else 0);g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1800);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(500)
        for n in range(8):
            g.evaluate(f"document.querySelectorAll('.r2[data-g=\"3\"] button')[{n}].click()");g.wait_for_timeout(450)
            q=g.evaluate("""(()=>{const c=[...document.querySelectorAll('#home .con li')].map(l=>{const q=document.createRange();q.selectNodeContents(l);return q.getBoundingClientRect()});const w=ways.getBoundingClientRect(),f=World.frame();return [...document.querySelectorAll('#pages button')].map(e=>{const r=e.getBoundingClientRect(),o=(a)=>a.left<r.right-1&&r.left<a.right-1&&a.top<r.bottom-1&&r.top<a.bottom-1;return [c.some(o)?'CONTACT':'',o(w)?'BAR':'',r.bottom>innerHeight||r.right>innerWidth?'OFF':'',innerWidth>innerHeight&&r.right>f.left?'PHOTO':'',e.scrollWidth>e.clientWidth+1?'CLIP':'',Math.round(r.height)].filter(Boolean).join(' ')})})()""")
            print(w,h,n+1,q)
            g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB')
            B={0:(330,500,700,680),1:(330,390,600,530),2:(200,370,520,515),3:(0,750,390,844),4:(80,325,420,390)}[r];c=im.crop(B);H=int(320*c.height/c.width);S.paste(c.resize((320,H)),(n*328,{0:0,1:330,2:500,3:650,4:735}[r]))
            if r in(0,3):
                q=g.locator('#pages button').nth(n%3).bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+q['height']/2);g.wait_for_timeout(900);g.screenshot(path='q.png');c=Image.open('q.png').convert('RGB').crop(B);S.paste(c.resize((320,H)),(n*328,165 if r==0 else 805));g.mouse.move(3,300)
        g.close()
S.crop((0,0,2640,890)).save('nv.png')
