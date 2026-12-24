from playwright.sync_api import sync_playwright as P
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
G="""()=>{const f=World.frame(),q=document.querySelector('#home .box').getBoundingClientRect(),p=document.querySelector('#pages').getBoundingClientRect(),s=document.querySelector('#say').getBoundingClientRect();return {pl:f.left,pr:f.left+f.width,l:q.left,r:q.right,t:q.top,b:q.bottom,pgr:p.right,W:innerWidth,H:innerHeight,sl:s.left}}"""
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':1470,'height':840},reduced_motion='reduce');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(5000);g.screenshot(path='lt_0.png');print(g.evaluate(G))
    n=g.locator('#skies button').count()
    for i in range(n): g.evaluate(f"document.querySelectorAll('#skies button')[{i}].click()");g.wait_for_timeout(1800);g.screenshot(path=f'lt_s{i}.png')
    g.evaluate("document.querySelectorAll('#skies button')[0].click()");g.wait_for_timeout(1200)
    for w in range(5):
        g.evaluate(f"document.querySelectorAll('.r2[data-g=\"0\"] button')[{w}].click()");g.wait_for_timeout(300)
        if not g.evaluate("dlg.open"): g.evaluate("window.__open(COURSES.findIndex(c=>c[2]=='CS 635'))")
        g.wait_for_timeout(1500);d=g.evaluate("(()=>{const r=dlg.getBoundingClientRect(),f=World.frame();return [r.left,r.right,f.left,f.left+f.width]})()");ok(f'way {w+1}',(w==1) or (d[0]>=d[3]-2 and d[1]<=1471),d);g.screenshot(path=f'lt_w{w}.png');g.evaluate("dlg.close()");g.wait_for_timeout(500)
    g.evaluate("document.querySelectorAll('.r2[data-g=\"0\"] button')[0].click()");g.evaluate("dlg.open&&dlg.close()")
    g.evaluate("document.querySelectorAll('.r2[data-g=\"6\"] button')[1].click()");g.wait_for_timeout(1500);r=g.evaluate(G);ok('right again',r['pl']>r['r'],r);g.reload();g.wait_for_timeout(3000);r=g.evaluate(G);ok('kept right',r['pl']>r['r']);g.evaluate("document.querySelectorAll('.r2[data-g=\"6\"] button')[0].click()");c.close()
    for w,h in((1280,640),(1920,1000),(1024,600),(2560,1080),(3440,1440),(844,390),(1180,820),(390,844),(820,1180),(320,568)):
        c=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(3000);r=g.evaluate(G);good=(r['pr']<r['l'] and r['r']<=w and max(r['pgr'],r['r'])<=w and r['pl']>=0) if w/h>1.05 else r['l']>=0 and r['r']<=w;ok(f'{w}x{h}',good and r['b']<=h+1,{k:round(v) for k,v in r.items()});g.screenshot(path=f'lt_{w}.png');c.close()
