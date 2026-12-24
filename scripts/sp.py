from playwright.sync_api import sync_playwright as P
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x)
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in((390,844),):
        g=b.new_page(viewport={'width':w,'height':h});g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(1500);g.evaluate("World.paused=true;World.step(12,30)")
        if w<1000: ok('bar starts small',g.evaluate("ways.classList.contains('min')"));g.click('#wo')
        dur=lambda:g.evaluate("(()=>{let n=0;while(!World.info().locked&&n<60){World.step(.4,20);n+=.4}return +n.toFixed(1)})()")
        print("x");0
        for tab,name in(('Opening film','film'),):
            g.click('#wg >> text=Opening film')
            for i in(1,) if w<1000 else (0,3):
                g.locator('.r2[data-g="1"] button').nth(i).click();R=[dur()]
                for q in('Slower','Slower','Faster','Faster','Faster','Faster'):
                    g.click(f'#wp button >> nth={int(q=="Faster")}');R.append(dur())
                ok(f'film {i+1} normal/slow/slowest/../fast/fastest',R[2]>R[1]>R[0]>R[5]>R[6],R)
        g.screenshot(path=f'sp{w}.png')
        g.click('#wg >> text="The light"');ok('11 lights',g.locator('.r2[data-g="2"] button').count()==11);g.evaluate("document.querySelectorAll('.r2[data-g=\"2\"] button')[6].click()");g.evaluate("World.step(1.9,20);document.getAnimations().forEach(a=>{a.pause();a.currentTime=1900})");g.wait_for_timeout(100);g.screenshot(path=f'rb{w}.png')
        g.click('#wg >> text="When a tile is clicked"');g.evaluate("document.querySelectorAll('.r2[data-g=\"0\"] button')[2].click()");g.wait_for_timeout(200)
        r=lambda:g.evaluate("Math.max(...dlg.getAnimations({subtree:true}).map(a=>a.playbackRate),0)")
        g.click('#wp button >> nth=1');g.wait_for_timeout(250);ok('tile fast',abs(r()-1.5)<.01,r());ok('course open',g.evaluate('dlg.open'));g.screenshot(path=f'tl{w}.png');g.wait_for_timeout(1500);ok('tiles land',g.evaluate("!dlg.classList.contains('flying')&&[...document.querySelectorAll('#files .lec:not([hidden]) a')].every(a=>a.style.visibility!='hidden')"))
        g.keyboard.press('Escape');g.reload();g.wait_for_timeout(1500);ok('remembered',g.evaluate("dlg.dataset.way")=='3' and g.inner_text('#wp b')=='Fast')
        g.close()
