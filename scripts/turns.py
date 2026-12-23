from playwright.sync_api import sync_playwright as P
from PIL import Image
import io
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':760,'height':450});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,40)")
    S=Image.new('RGB',(5*384,228*6))
    for k in range(6):
        g.evaluate(f"World.turn({k});World.park({-1 if k%2==0 else 1})")
        for n in range(5):
            g.evaluate(f"World.step({[.3,.18,.18,.3,3][n]},8)");im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))).resize((384,228));S.paste(im,(n*384,k*228))
        print(k,g.evaluate("World.parked"),g.inner_text('#say'));g.evaluate("World.park(0);World.step(5,20)")
    S.save('/tmp/turns.jpg',quality=85)
