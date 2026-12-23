from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1470,'height':840});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)")
    for w in range(5):
        g.click(f'#ways button:not(#tofiles) >> nth={w}');g.wait_for_timeout(600);g.evaluate("__open(41)");g.wait_for_timeout(450);print(w+1,'seen after .45 s',g.evaluate("[...document.querySelectorAll('.lec:not([hidden]) a')].slice(0,6).map(a=>+getComputedStyle(a).opacity)"),g.evaluate("+getComputedStyle(kinds).opacity"))
