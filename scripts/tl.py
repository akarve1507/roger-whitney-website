from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h,pts in((1470,840,[(900,150),(1050,330),(1240,610)]),(390,844,[(120,120),(200,250)])):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.on('popup',lambda q:print('NEW TAB',q.url));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(1200)
        for n,(x,y) in enumerate(pts):
            g.mouse.click(x,y);g.wait_for_timeout(500);print(w,g.evaluate("[dlg.open,cw.textContent,ct.textContent,document.querySelectorAll('#files a').length]"))
            if g.evaluate("dlg.open"):
                for i in range(5): g.click(f'#ways button:not(#tofiles) >> nth={i}')
                g.click('#ways button:not(#tofiles) >> nth=0');g.click('#cx');g.wait_for_timeout(300)
