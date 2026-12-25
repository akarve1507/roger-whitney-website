from playwright.sync_api import sync_playwright as P
import sys
with P() as p:
    b=p.chromium.launch()
    for W,H in [tuple(map(int,x.split('x'))) for x in (sys.argv[1:] or ['1470x790','390x720'])]:
        a=b.new_page(viewport={'width':W,'height':H});a.on('pageerror',lambda e:print('ERR',W,e));G=lambda n:a.screenshot(path=f'/tmp/n{W}_{n}.png');u='http://localhost:8320/'
        a.goto(u+'notebook.html');a.wait_for_timeout(1200);G(0);a.click('#b');a.wait_for_timeout(450);G(1);a.wait_for_timeout(900);a.click('#tabs >> text=Table');a.wait_for_timeout(1300);G(2);a.click('#tabs >> text=Teaching');a.wait_for_timeout(1300);a.click('#b');a.wait_for_timeout(1300);G(3)
        a.goto(u+'trail.html');a.wait_for_timeout(1500);G(4)
        for i in range(1,6): a.click(f'nav button >> nth={i}');a.wait_for_timeout(3600);G(4+i)
        a.goto(u+'then.html');a.wait_for_timeout(2600);G(10);a.click('#e >> text=Then');a.wait_for_timeout(1000);G(11);a.click('#e >> text=Now');a.wait_for_timeout(1000);G(12)
        a.goto(u+'window.html');a.wait_for_timeout(1500);a.evaluate('light(false)');a.wait_for_timeout(1300);G(13);a.click('#cap');a.wait_for_timeout(900);G(14);a.close()
