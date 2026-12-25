from playwright.sync_api import sync_playwright as P
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in((1470,840),(1280,640),(1920,1000),(1024,600),(2560,1080),(390,844),(820,1180),(844,390),(320,568)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.set_default_timeout(9000);g.goto('http://localhost:8311/index.html#courses');g.wait_for_timeout(2500);g.evaluate('World.paused=true');bad=[]
        for i,n in enumerate(('subject','year','library')):
            g.locator('#cvn button').nth(i).click();g.wait_for_timeout(700);g.screenshot(path=f'lb_{w}_{i}.png')
            r=g.evaluate("(()=>{const n=document.querySelector('#cvn').getBoundingClientRect(),v=document.querySelector('#cv').getBoundingClientRect(),a=document.querySelector('#ask').getBoundingClientRect();return [n.bottom<=v.top+1,a.bottom<=n.top+12,[...document.querySelectorAll('#cv *,#cvn *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>innerWidth+1||r.left<-1)}).length,document.querySelector('#cvn').scrollWidth<=document.querySelector('#cvn').clientWidth+1]})()")
            if r!=[True,True,0,True]: bad.append((n,r))
        ok(f'{w}x{h}',not bad,bad)
        if w in(1470,390):
            for i in range(6):
                q=g.locator('.v9 button.cl').nth(i);t=q.locator('b').inner_text().split('\n')[0];q.click();g.wait_for_timeout(2500);r=g.evaluate("[document.querySelector('#shelf').hidden,document.querySelector('#sh1').textContent,document.querySelector('#sl').textContent.length]");ok(f'{w} opens {t}',not r[0] and r[1]==t and r[2]>80,r)
                if i==0: g.screenshot(path=f'lb_{w}_s.png')
                g.click('#sb');g.wait_for_timeout(300);ok('  back to Library',g.evaluate("document.querySelector('#shelf').hidden&&document.activeElement.className=='cl'&&!!document.querySelector('.v9')"))
        if w==1470:
            g.click('#cvn >> text=By year');g.locator('.v7 .cl').nth(3).click();g.wait_for_timeout(900);ok('open course hides the row',g.evaluate("getComputedStyle(document.querySelector('#cvn')).visibility")=='hidden');g.keyboard.press('Escape');g.wait_for_timeout(600);ok('back by year',g.locator('.v7').count()==1);g.fill('#q','kafka');g.wait_for_timeout(1500);ok('results hide the row',g.evaluate("getComputedStyle(document.querySelector('#cvn')).visibility")=='hidden');g.screenshot(path='lb_q.png')
        g.close()
