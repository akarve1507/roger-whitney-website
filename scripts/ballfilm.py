from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':700,'height':420});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8310/home.html');g.wait_for_timeout(2000);g.evaluate("World.paused=true")
    for m in ("World.step4(1,0)","World.step4(-1,0)","World.find()","World.park(2)","World.hold(1,0);World.release()"):
        g.evaluate("World.replay();World.step(3,6)");g.evaluate(m);g.evaluate("World.step(12,6)");print(m,g.evaluate("[World.parked,World.info().locked,document.querySelector('#say').textContent.slice(0,30)]"))
