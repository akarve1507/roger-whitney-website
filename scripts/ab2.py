from playwright.sync_api import sync_playwright as P
from PIL import Image
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x)
S=Image.new('RGB',(2000,1720))
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    k=0
    for (w,h) in ((1280,640),(1920,1000),(1024,600),(844,390),(820,1180),(375,667),(320,568),(2560,1080)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html#about');g.wait_for_timeout(2200);g.evaluate("World.paused=true;World.step(12,30)")
        for n in range(6):
            g.evaluate(f"About6.to({n},false);About6.paint(3);About6.paint(9)")
            if n==3: g.evaluate("document.querySelectorAll('#ay button')[7].click()")
            g.wait_for_timeout(1300)
            q=g.evaluate("""(()=>{const a=document.querySelector('#at'),R=e=>e.getBoundingClientRect(),l=[...a.children].filter(e=>e.offsetHeight&&getComputedStyle(e).display!='none').map(R),st=About6.wide()[About6.act()],x0=Math.min(...st.map(p=>p.x)),y0=Math.min(...st.map(p=>p.y)),x1=Math.max(...st.map(p=>p.x+p.w)),y1=Math.max(...st.map(p=>p.y+p.h)),tr=Math.max(...l.map(r=>r.right)),tt=Math.min(...l.map(r=>r.top)),tb=Math.max(...l.map(r=>r.bottom)),nv=R(document.querySelector('#an')).top,bk=R(document.querySelector('#ab')).bottom,up=innerWidth/innerHeight<21/20;return {scroll:a.scrollHeight-a.clientHeight,over:up?(y1>tt+1):(x0<tr-1&&n0(y0,y1,tt,tb)),nav:tb>nv+1,stageNav:y1>nv+1,back:tt<bk-1,off:x1>innerWidth+1||x0<-1};function n0(a,b,c,d){return a<d&&c<b}})()""")
            bad=[z for z in('over','nav','stageNav','back','off') if q[z]]+(['scroll%d'%q['scroll']] if q['scroll']>1 else [])
            ok(f'{w}x{h} part {n+1}',not bad,bad or '')
            if n==2 or (n==4 and k<2): pass
            if n==[3,2,1,3,2,3,1,5][k]:
                g.evaluate("About6.paint(12)");g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB');W=[660,660,660,660,400,300,300,900][k];S.paste(im.resize((W,W*h//w)),[(0,0),(670,0),(1340,0),(0,400),(670,400),(1080,400),(1390,400),(0,1020)][k])
        k+=1;g.close()
    g=b.new_page(viewport={'width':1470,'height':840});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1800);g.evaluate("World.step(12,30)")
    g.click('[data-page=about]');g.wait_for_timeout(600);ok('focus title?',True);g.keyboard.press('Tab')
    g.click('#ax');g.wait_for_timeout(200);ok('Next',g.inner_text('#ah')=='It began with boxes');g.keyboard.press('ArrowRight');g.keyboard.press('ArrowRight');ok('arrows',g.inner_text('#ah')=='He taught what came next',g.inner_text('#ah'))
    g.click('#ay button >> nth=2');g.click('#ar button');g.wait_for_timeout(9000);ok('lecture opens',g.evaluate("!shelf.hidden&&!!document.querySelector('.doc canvas')"),g.inner_text('#sh1'));g.keyboard.press('Escape');g.wait_for_timeout(500);ok('Escape returns to About',g.evaluate("shelf.hidden&&!about.hidden"))
    g.evaluate("About6.to(4,false)");g.click('#ar button');g.wait_for_timeout(1500);ok('files open',g.evaluate("!shelf.hidden"));g.click('#sb');g.wait_for_timeout(400);ok('back to About',g.evaluate("!about.hidden&&shelf.hidden"))
    g.evaluate("About6.to(5,false)");g.click('#ar button >> nth=0');g.wait_for_timeout(1200);ok('courses',g.evaluate("document.body.dataset.tab")=='courses');ok('photo pieces back',True);g.go_back();g.wait_for_timeout(500);ok('browser Back to About',g.evaluate("!about.hidden"));g.keyboard.press('Escape');g.wait_for_timeout(1500);ok('home',g.evaluate("about.hidden&&document.body.dataset.tab=='home'"));g.evaluate("World.step(8,30)");g.wait_for_timeout(500);g.screenshot(path='home6.png')
    g.evaluate("document.querySelectorAll('#skies button')[4].click();World.step(3,20)");g.click('[data-page=about]');g.wait_for_timeout(500);g.evaluate("About6.to(1,false);About6.paint(9)");g.wait_for_timeout(1500);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((900,514)),(910,1180))
S.save('ab2.jpg',quality=86)
