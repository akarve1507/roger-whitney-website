from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':900,'height':520});g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1500)
    S="k=>[...document.querySelectorAll('#'+k+' button')].find(b=>b.getAttribute('aria-pressed')=='true').textContent"
    print(g.evaluate(S,'films'),'|',g.evaluate(S,'lights'));g.evaluate("document.querySelectorAll('#wg button')[1].click()");print('film speed',g.evaluate("document.querySelector('#wp b').textContent"));g.evaluate("document.querySelectorAll('#wg button')[2].click()");print('light speed',g.evaluate("document.querySelector('#wp b').textContent"),'pressed',g.evaluate("document.querySelector('.r2[data-g=\"2\"] [aria-pressed=true]').textContent"))
    for i in range(80):
        g.wait_for_timeout(1000)
        if g.evaluate("document.querySelector('#home').classList.contains('born')"): break
    print('photo complete at',i,'s (slow test machine)');
    for k in range(3): g.screenshot(path=f'sw{k}.png');g.wait_for_timeout(700)
    c=b.new_context(viewport={'width':1470,'height':840},reduced_motion='reduce');c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.on('pageerror',lambda e:print('ERR',str(e)[:300]));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000);a.click('#links >> text="Look and feel"');a.wait_for_timeout(800);print(a.inner_text('#s-light summary') if a.locator('#s-light').count() else a.evaluate("[...document.querySelectorAll('details.l summary')].map(x=>x.textContent).join(' | ')"))
