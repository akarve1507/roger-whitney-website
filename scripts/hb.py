from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(1960,1130))
    g=b.new_page(viewport={'width':1470,'height':840});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(2500);g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((980,560)),(0,0))
    for i in range(5): g.click(f'#ways button:not(#tofiles) >> nth={i}');g.wait_for_timeout(300);print(i+1,g.evaluate("[dlg.open,dlg.dataset.way]"));g.click('#cx');g.wait_for_timeout(200);print(g.evaluate("[dlg.open,ways.parentNode.id]"))
    g.mouse.click(900,150);g.wait_for_timeout(400);print('tile',g.evaluate("[dlg.open,dlg.dataset.way,ways.parentNode.id,ct.textContent]"))
    m=b.new_page(viewport={'width':390,'height':844});m.goto('http://localhost:8311/index.html');m.wait_for_timeout(2500);m.evaluate("World.paused=true;World.step(12,30)");m.wait_for_timeout(2000);m.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((250,541)),(1000,580));m.close()
    c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000);a.click('.site >> nth=0');a.wait_for_timeout(3000);f=next(x for x in a.frames if 'home.html' in x.url);f.evaluate("World.paused=true;World.step(12,20)");a.wait_for_timeout(1500);a.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((980,560)),(980,0))
    f.click('#ways button:not(#tofiles) >> nth=1');a.wait_for_timeout(900);print('admin',f.evaluate("[dlg.open,dlg.dataset.way]"));a.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((980,560)),(0,570));f.click('#cx');a.wait_for_timeout(300);print('admin back',f.evaluate("dlg.open"))
    S.save('hb.jpg',quality=88)
