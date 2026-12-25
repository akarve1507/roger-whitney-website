from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});m=c.new_page()
    m.add_init_script("""(()=>{window.__n=0;const g=WebGL2RenderingContext.prototype;for(const k of['drawArrays','drawElements','drawElementsInstanced','drawArraysInstanced']){const o=g[k];g[k]=function(...a){window.__n++;return o.apply(this,a)}}})()""")
    m.goto('http://localhost:8311/admin.html')
    for i in range(10):
        m.wait_for_timeout(1500);print(i,m.evaluate("(()=>{const f=document.querySelector('#home'),w=f.contentWindow;return [w.__n,w.World&&w.World.paused,w.World&&w.World.resting,w.location.href.slice(-9),getComputedStyle(f).visibility]})()"),flush=True)
