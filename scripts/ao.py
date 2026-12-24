from playwright.sync_api import sync_playwright as P
from PIL import Image
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x)
S=Image.new('RGB',(2000,2330));k=0
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for (w,h) in ((1470,840),(1280,640),(1920,1000),(1024,600),(2560,1080),(390,844),(375,667),(820,1180),(844,390),(320,568)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html#about');g.wait_for_timeout(2200);g.evaluate("World.paused=true;World.step(12,30)")
        for n in range(6):
            g.evaluate(f"About6.to({n});About6.paint(3);About6.paint(9)")
            if n==3: g.evaluate("document.querySelectorAll('#ay button')[2].click()")
            g.wait_for_timeout(150)
            q=g.evaluate("""(()=>{const R=e=>e.getBoundingClientRect(),a=document.querySelector('#at'),L=[...a.children].filter(e=>e.offsetHeight).map(R),c=R(document.querySelector('#ac2')),st=About6.wide()[About6.act()],s={left:Math.min(...st.map(p=>p.x)),top:Math.min(...st.map(p=>p.y)),right:Math.max(...st.map(p=>p.x+p.w)),bottom:Math.max(...st.map(p=>p.y+p.h))},bk=R(document.querySelector('#ab')),hit=(m,n)=>m.left<n.right-1&&n.left<m.right-1&&m.top<n.bottom-1&&n.top<m.bottom-1;const o=[];if(a.scrollHeight>a.clientHeight+1)o.push('scroll'+(a.scrollHeight-a.clientHeight));if(L.some(l=>hit(l,s)))o.push('text on pieces');if(L.some(l=>hit(l,c)))o.push('caption on text');if(hit(c,s))o.push('caption on pieces');if(L.some(l=>hit(l,bk))||(innerWidth>innerHeight&&hit(s,bk)))o.push('back');if(c.bottom>innerHeight||Math.max(...L.map(l=>l.bottom))>innerHeight||c.right>innerWidth+1)o.push('off');return o})()""")
            if q or n==5: ok(f'{w}x{h} line {n}',not q,q)
            if k==0 or (n==[0,2,3,1,5,3,4,2,3,1][k]):
                g.wait_for_timeout(500);g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB')
                if k==0: S.paste(im.resize((990,566)),(n%2*1000,n//2*572))
                else:
                    W,xy=[0,(490,(0,1720)),(490,(500,1720)),(490,(1000,1720)),(490,(1500,1720)),(160,(0,2010)),(160,(170,2010)),(210,(340,2010)),(490,(560,2010)),(160,(1060,2010))][k];S.paste(im.resize((W,W*h//w)),xy)
                    if w<450: im.save(f'aph{w}.png')
        k+=1;g.close()
    g=b.new_page(viewport={'width':1470,'height':840});g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1800);g.evaluate("World.step(12,30)");g.click('[data-page=about]');g.wait_for_timeout(500)
    g.click('#al button >> nth=2');g.wait_for_timeout(3000);g.click('#ay button >> nth=2');ok('year',g.inner_text('#ahint').startswith('November 13'));g.click('#ago');g.wait_for_timeout(9000);ok('lecture opens',g.evaluate("!shelf.hidden&&!!document.querySelector('.doc canvas')"));g.keyboard.press('Escape');g.wait_for_timeout(400);ok('Escape to About',g.evaluate("shelf.hidden&&!about.hidden"))
    g.click('#al button >> nth=2');g.wait_for_timeout(300);ok('press again: his face',g.evaluate("About6.act()")==0);g.click('#al button >> nth=3');g.click('#ago');g.wait_for_timeout(1500);ok('files',g.evaluate("!shelf.hidden"));g.click('#sb');g.wait_for_timeout(300);g.click('#ax');g.wait_for_timeout(1000);ok('courses',g.evaluate("document.body.dataset.tab")=='courses');g.go_back();g.wait_for_timeout(600);ok('browser Back',g.evaluate("!about.hidden"));g.keyboard.press('Escape');g.wait_for_timeout(900);ok('home',g.evaluate("about.hidden"))
S.save('ao.jpg',quality=88)
