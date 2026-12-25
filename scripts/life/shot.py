from playwright.sync_api import sync_playwright as P
import sys
with P() as p:
    b=p.chromium.launch();S={'l':(1470,790),'p':(390,780)}
    for k in sys.argv[1:] or 'lp':
        W,H=S[k];c=b.new_context(viewport={'width':W,'height':H},has_touch=k=='p',is_mobile=k=='p');a=c.new_page();a.on('pageerror',lambda e:print('ERR',e));a.on('console',lambda m:m.type=='error' and print(m.text))
        G=lambda n:a.screenshot(path=f'/tmp/lf_{k}_{n}.png')
        u='http://localhost:8320/';a.goto(u+'window.html');a.wait_for_timeout(1800);a.evaluate("light(false)");a.wait_for_timeout(1400);G(0);a.evaluate("light(true)");a.wait_for_timeout(1400);G(1)
        for i,q in enumerate(['win','jars','stones','pile']): a.click('#'+q);a.wait_for_timeout(2600);G(2+i);a.click('#back');a.wait_for_timeout(1700)
        a.goto(u+'today.html');a.wait_for_timeout(1500);G(6);a.click('nav >> text=Table');a.wait_for_timeout(1300);G(7)
        a.goto(u+'year.html');a.wait_for_timeout(6500);G(8);a.mouse.move(W*.42,H*.75);a.wait_for_timeout(1500);G(9);a.mouse.click(W*.42,H*.75);a.wait_for_timeout(1200);G(10);a.click('#x');a.wait_for_timeout(700);a.click('nav >> text=Walks');a.mouse.move(5,5);a.wait_for_timeout(1500);G(11);c.close()
