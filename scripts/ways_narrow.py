from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2100,1720))
    I="COURSES.findIndex(c=>c[0]==2019&&c[1]=='f'&&c[2]=='CS 635')"
    def pg(w,h,sky=0):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate(f"document.querySelectorAll('#skies button')[{sky}].click();World.paused=true;World.step(12,30)");g.wait_for_timeout(500);return g
    def sh(g,x,y,k): g.wait_for_timeout(3300);g.screenshot(path='q.png');im=Image.open('q.png').convert('RGB');S.paste(im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS),(x,y))
    g=pg(621,1021)
    for n,w in enumerate((1,3,4)): g.click(f'#ways button >> nth={w}');g.evaluate(f"__open({I})");sh(g,n*510,0,.8)
    g.click('#ways button >> nth=0');g.evaluate("files.scrollTop=60");g.wait_for_timeout(300);print('up',g.evaluate("dlg.className+' '+dlg.getBoundingClientRect().height"));sh(g,1530,0,.8)
    g.evaluate("files.scrollTop=0");g.wait_for_timeout(700);print('down',g.evaluate("dlg.getBoundingClientRect().height"));g.click('#also .next');print(g.inner_text('#cw'),g.evaluate("document.activeElement.className"));g.click('#also .dot >> nth=2');print(g.inner_text('#cw'),g.inner_text('#yt'));g.close()
    g=pg(1470,840);g.click('#ways button >> nth=0');sh(g,0,840,.68);g.evaluate(f"__open({I})");sh(g,1010,840,.68);g.close()
    g=pg(390,844,4);g.click('#ways button >> nth=0');sh(g,2100-0-0-2100+0,1420,.01);g.click('#cx');g.evaluate(f"__open({I})");sh(g,0,1420,.35);g.close()
    S.save('nr.jpg',quality=90)
