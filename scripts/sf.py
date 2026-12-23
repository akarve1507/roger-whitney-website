from playwright.sync_api import sync_playwright as P
from PIL import Image
import sys
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2000,1760));k=0
    for w,h in((1470,840),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(500)
        def sh():
            global k
            g.screenshot(path='/tmp/q.png');im=Image.open('/tmp/q.png').convert('RGB')
            if w>1000: S.paste(im.resize((660,377)),((k%3)*670,(k//3)*387))
            else: S.paste(im.resize((280,606)),((k-9)*290,1165))
            k+=1
        g.click('#tofiles');g.wait_for_timeout(900);sh()
        def go(t): g.click(f'#sp >> text="{t}"');g.wait_for_timeout(900)
        go('Java Library');sh();g.fill('#sf','DatabaseTable');g.wait_for_timeout(300);g.click('#sl .g button >> nth=0');g.wait_for_timeout(1000);print(g.inner_text('#sh1'),'|',g.inner_text('#sb'));sh()
        g.click('.doc a[data-k] >> nth=2');g.wait_for_timeout(500);print(' link inside →',g.inner_text('#sh1'));g.click('#sb');g.wait_for_timeout(400);print(' back →',g.inner_text('#sh1'));g.click('#sb');g.wait_for_timeout(400);print(' back →',g.inner_text('#sh1'),g.input_value('#sf'))
        if w>1000:
            go('Code and data');sh();go('Reference manuals');sh();go('Covid Dashboard');g.wait_for_timeout(500);sh()
            go('Smalltalk Library');g.click('#sl >> text="SUnit"');g.wait_for_timeout(600);sh();g.click('#sb');g.wait_for_timeout(300);
            g.click('#sb');g.wait_for_timeout(400);print('closed',g.evaluate("shelf.hidden"));i=g.evaluate("COURSES.findIndex(c=>c[0]==1999&&c[1]=='s'&&c[2]=='CS 696')");g.evaluate(f"__open({i})");g.wait_for_timeout(700);print([x for x in g.locator('.drop').all_inner_texts()]);g.click('.drop:has-text("Files")');g.wait_for_timeout(600);sh();g.click('.lec:not([hidden]) a >> nth=0');g.wait_for_timeout(700);print(g.inner_text('#sh1'),g.inner_text('#sb'));sh();g.click('#sb');g.wait_for_timeout(300);g.click('#cx');g.click('#tofiles');go('Smalltalk Library');g.click('#sl >> text="Glorp Tutorial"');g.wait_for_timeout(4000);print('pdf pages',g.evaluate("document.querySelectorAll('.doc canvas').length"));g.screenshot(path='/tmp/pdf.png');g.click('#sb');g.click('#sb');print('home',g.evaluate('shelf.hidden'));print('course still open',g.evaluate("dlg.open"))
        else: go('Smalltalk Library');sh()
        print('wide?',g.evaluate("document.documentElement.scrollWidth>innerWidth"));g.close()
    S.save('/tmp/sf.jpg',quality=88)
