import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840},device_scale_factor=2,reduced_motion='reduce');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(9000);f=g.evaluate("World.frame()");g.screenshot(path=sys.argv[1],clip={'x':f['left'],'y':f['bottom']-14*f['unit'],'width':f['width'],'height':14*f['unit']})
