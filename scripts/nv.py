from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840},reduced_motion='reduce');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(4000)
    for i in range(8):
        g.evaluate(f"document.querySelectorAll('.r2[data-g=\"3\"] button')[{i}].click()");g.wait_for_timeout(500);g.hover('[data-page=library]');g.wait_for_timeout(900);q=g.evaluate("(()=>{const r=document.querySelector('#home .box').getBoundingClientRect();return {x:r.left-10,y:r.top-10,width:Math.min(700,innerWidth-r.left),height:r.height+60}})()");g.screenshot(path=f'nv{i}.png',clip=q)
    g.goto('http://localhost:8311/index.html#library');g.reload();g.wait_for_timeout(2500);print('direct link',g.inner_text('#ask h2'))
