from playwright.sync_api import sync_playwright as P
from PIL import Image
S=Image.new('RGB',(2000,1900));bad=0
def ck(n,v,x=''):
    global bad
    if not v: bad+=1
    print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,(w,h) in enumerate(((1470,840),(1280,640),(1920,1000),(1024,600),(390,844),(375,667),(844,390),(820,1180),(1100,1000))):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1800);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(500)
        r=g.evaluate("""(()=>{const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom].map(Math.round)},f=World.frame();const N=R(document.querySelector('#pages'));const hit=[...document.querySelectorAll('#pages button')].map(e=>{const r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))&&e.scrollWidth<=e.clientWidth});return {N,con:(()=>{const a=[...document.querySelectorAll('#home .con li')].map(l=>{const q=document.createRange();q.selectNodeContents(l);return R(q)});return [0,1,2,3].map(i=>Math[i<2?'min':'max'](...a.map(v=>v[i])))})(),h1:R(document.querySelector('h1')),ways:R(document.querySelector('#ways')),hit,ph:[f.left,f.left+f.width,f.bottom].map(Math.round)}})()""")
        N,wy=r['N'],r['ways'];ov=not(N[2]<=wy[0] or wy[2]<=N[0] or N[3]<=wy[1] or wy[3]<=N[1])
        ck(f'{w}x{h} buttons on screen, not covered',all(r['hit']) and N[0]>=0 and N[1]>=0 and N[2]<=w and N[3]<=h and not ov and not(N[0]<r['con'][2] and r['con'][0]<N[2] and N[1]<r['con'][3] and r['con'][1]<N[3]),r)
        g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB')
        x,y,W=[(0,0,660),(670,0,660),(1340,0,660),(0,390,560),(570,390,330),(910,390,330),(1250,390,740),(0,1130,330),(340,1130,560)][n];S.paste(im.resize((W,W*h//w)),(x,y));g.close()
    X=[]
    for w,h in((1470,840),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1500);g.evaluate("World.step(12,30)")
        st=lambda:g.evaluate("[document.body.dataset.tab,!about.hidden,!plan.hidden,location.hash]")
        for nm,want in(('courses',['courses',False,False]),('about',['home',True,False]),('schedule',['home',False,True])):
            g.click(f'[data-page={nm}]');g.wait_for_timeout(1500);ck(nm+' opens',st()[:3]==want and st()[3]=='#'+nm,st());g.screenshot(path=f'pg_{nm}_{w}.png')
            g.click({'courses':'.homeward','about':'#ab','schedule':'#pb'}[nm]);g.wait_for_timeout(400);ck(' Back',st()==['home',False,False,''],st());ck(' focus',g.evaluate("document.activeElement.dataset.page")==nm)
            g.click(f'[data-page={nm}]');g.wait_for_timeout(300);g.keyboard.press('Escape');g.wait_for_timeout(300);ck(' Escape',st()==['home',False,False,''],st())
            g.click(f'[data-page={nm}]');g.wait_for_timeout(300);g.go_back();g.wait_for_timeout(500);ck(' browser Back',st()==['home',False,False,''],st());g.go_forward();g.wait_for_timeout(500);ck(' browser Forward',st()[:3]==want,st());g.go_back();g.wait_for_timeout(500)
        g.close()
        for nm in('courses','about','schedule'):
            g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html#'+nm);g.wait_for_timeout(1800);ck('direct link '+nm,g.evaluate("document.body.dataset.tab=='courses'||!about.hidden||!plan.hidden"));g.close()
S.save('pg.jpg',quality=88);print('bad',bad)
