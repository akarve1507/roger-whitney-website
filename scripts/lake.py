from playwright.sync_api import sync_playwright as P
from PIL import Image
import io
N=['dawn','mist','sunset','mountains','night','day']
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1760,'height':1000});g.set_default_timeout(120000);g.goto('http://localhost:8310/home.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(16,3)")
    g.screenshot(path='/tmp/home-full.png')
    g.add_style_tag(content='main,header,.pick,#veil,.mark{display:none!important}')
    g.evaluate("World.bare(true)")
    for i,n in enumerate(N):
        g.evaluate("n=>{document.querySelectorAll('#skies button')[n].click();if(n===5)World.date=new Date('2026-12-23T10:30:00-08:00').getTime()}",i);g.evaluate("World.step(9,3)");im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');im.save(f'/home/claude/admin/sky/{n}-big.jpg',quality=80,progressive=True);print(n,im.size)
    Image.open('/tmp/home-full.png').convert('RGB').resize((1056,600),Image.LANCZOS).save('/home/claude/admin/sky/site-prof.jpg',quality=84)
s=Image.new('RGB',(1320,500))
for i,n in enumerate(N): s.paste(Image.open(f'/home/claude/admin/sky/{n}-big.jpg').resize((440,250)),((i%3)*440,(i//3)*250))
s.save('/tmp/lakes.jpg')
