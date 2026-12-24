from playwright.sync_api import sync_playwright as P
from PIL import Image
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x)
S=Image.new('RGB',(2000,2250));k=0
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for (w,h) in ((1470,840),(1280,640),(1920,1000),(1024,600),(2560,1080),(390,844),(375,667),(820,1180),(844,390),(320,568)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html#about');g.wait_for_timeout(1800);g.evaluate("World.paused=true;World.step(12,30)")
        if k==0: g.evaluate("About8.at(.52)");g.wait_for_timeout(150);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((990,566)),(0,0))
        g.evaluate("About8.done()");g.wait_for_timeout(3600)
        q=g.evaluate("""(()=>{const R=e=>e.getBoundingClientRect(),o=[],L=[...document.querySelectorAll('#at li')],hit=(m,n)=>m.left<n.right-1&&n.left<m.right-1&&m.top<n.bottom-1&&n.top<m.bottom-1;const T=L.map(l=>{const k=[...l.children].map(R);return {left:Math.min(...k.map(r=>r.left)),right:Math.max(...k.map(r=>r.right)),top:Math.min(...k.map(r=>r.top)),bottom:Math.max(...k.map(r=>r.bottom))}});T.forEach((t,i)=>{if(t.bottom>innerHeight-2||t.right>innerWidth)o.push('off'+i+':'+Math.round(t.bottom-innerHeight));T.forEach((u,j)=>{if(j>i&&hit(t,u))o.push('text'+i+j)})});const f=R(document.querySelector('#af')),h=R(document.querySelector('#ah')),b=R(document.querySelector('#ab')),G=[...document.querySelectorAll('#as .hot')].slice(0,4).map(R);T.forEach((t,i)=>{if(hit(t,f))o.push('face-text'+i);G.forEach((g,j)=>{if(hit(t,g))o.push('drawing'+j+'-text'+i)})});const r=document.createRange();r.selectNodeContents(document.querySelector('#ah'));const hh=r.getBoundingClientRect();if(G.some(g=>hit(g,hh)))o.push('title-drawing');if(hit(hh,f))o.push('title-face');if(hit(hh,b))o.push('title-back');if(hit(b,f))o.push('back-face');return o})()""")
        ok(f'{w}x{h}',not q,q);g.screenshot(path=f'li{w}.png');im=Image.open(f'li{w}.png').convert('RGB')
        if k==0:
            S.paste(im.resize((990,566)),(1000,0))
            for n,xy in((0,(0,572)),(2,(1000,572))): g.evaluate(f"About8.hold({n})");g.wait_for_timeout(3500);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((990,566)),xy)
        else:
            W,xy=[0,(660,(0,1150)),(660,(670,1150)),(660,(1340,1150)),(900,(0,1560)),(200,(910,1560)),(200,(1115,1560)),(230,(1320,1560)),(430,(1560,1560)),(170,(1560,1770))][k];S.paste(im.resize((W,W*h//w)),xy)
        k+=1;g.close()
    g=b.new_page(viewport={'width':1470,'height':840});g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1800);g.evaluate("World.step(12,30)");g.click('[data-page=about]');g.wait_for_timeout(7000)
    g.click('#at .ln >> nth=0');g.wait_for_timeout(4000);ok('lecture opens',g.evaluate("!shelf.hidden&&!!document.querySelector('.doc')"),g.inner_text('#sh1'));g.keyboard.press('Escape');g.wait_for_timeout(400);ok('Escape to About',g.evaluate("shelf.hidden&&!about.hidden"));g.click('#at .ln >> nth=1');g.wait_for_timeout(1500);ok('files',g.evaluate("!shelf.hidden"));g.click('#sb');g.wait_for_timeout(300);g.click('#ax');g.wait_for_timeout(1000);ok('courses',g.evaluate("document.body.dataset.tab")=='courses');g.go_back();g.wait_for_timeout(600);ok('browser Back',g.evaluate("!about.hidden"));g.keyboard.press('Escape');g.wait_for_timeout(900);ok('home',g.evaluate("about.hidden"))
S.save('li.jpg',quality=88)
