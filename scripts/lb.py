from playwright.sync_api import sync_playwright as P
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in((1470,840),(1280,640),(1920,1000),(1024,600),(2560,1080),(390,844),(820,1180),(844,390),(320,568)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.set_default_timeout(9000);g.goto('http://localhost:8311/index.html#courses');g.wait_for_timeout(2500);g.evaluate('World.paused=true');bad=[]
        for i,n in enumerate(('subject','year')):
            g.locator('#cvn button').nth(i).click();g.wait_for_timeout(700);g.screenshot(path=f'lb_{w}_{i}.png')
            r=g.evaluate("(()=>{const n=document.querySelector('#cvn').getBoundingClientRect(),v=document.querySelector('#cv').getBoundingClientRect(),a=document.querySelector('#ask').getBoundingClientRect();return [n.bottom<=v.top+1,a.bottom<=n.top+12,[...document.querySelectorAll('#cv *,#cvn *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>innerWidth+1||r.left<-1)}).length,document.querySelector('#cvn').scrollWidth<=document.querySelector('#cvn').clientWidth+1]})()")
            if r!=[True,True,0,True]: bad.append((n,r))
        ok(f'{w}x{h}',not bad,bad)
        g.click('.homeward');g.wait_for_timeout(900);r=g.evaluate("(()=>{const b=[...document.querySelectorAll('#pages button')].map(e=>e.getBoundingClientRect()),f=World.frame(),q=document.querySelector('#home .con').getBoundingClientRect();return [b.length==3,b.every(x=>x.right<=innerWidth+1&&x.left>=0&&x.bottom<=innerHeight+1&&x.height>=34),b.every((x,i)=>b.every((y,j)=>i==j||x.right<=y.left+1||y.right<=x.left+1||x.bottom<=y.top+1||y.bottom<=x.top+1)),[...document.querySelectorAll('#home .con a,#home .con li')].every(a=>{const t=a.getBoundingClientRect();return b.every(x=>!t.width||t.right<=x.left+1||x.right<=t.left+1||t.bottom<=x.top+1||x.bottom<=t.top+1)})]})()");ok(f'{w}x{h} three buttons',all(r),r);g.screenshot(path=f'lb_{w}_h.png')
        g.click('[data-page=library]');g.wait_for_timeout(900);r=g.evaluate("[document.querySelector('#ask h2').innerText,!!document.querySelector('.v9'),getComputedStyle(document.querySelector('#cvn')).display,location.hash]");ok(f'{w} library page',r==['Library',True,'none','#library'],r);g.screenshot(path=f'lb_{w}_2.png')
        if w in(1470,390):
            for i in range(6):
                q=g.locator('.v9 button.cl').nth(i);t=q.locator('b').inner_text().split('\n')[0];q.click();g.wait_for_timeout(2500);r=g.evaluate("[document.querySelector('#shelf').hidden,document.querySelector('#sh1').textContent,document.querySelector('#sl').textContent.length]");ok(f'{w} opens {t}',not r[0] and r[1]==t and r[2]>80,r)
                if i==0: g.screenshot(path=f'lb_{w}_s.png')
                g.click('#sb');g.wait_for_timeout(300);ok('  back to Library',g.evaluate("document.querySelector('#shelf').hidden&&document.activeElement.className=='cl'&&!!document.querySelector('.v9')"))
        if w==1470:
            g.go_back();g.wait_for_timeout(700);g.click('[data-page=courses]');g.wait_for_timeout(700);ok('courses is courses',g.inner_text('#ask h2')=='Courses' and g.locator('.v7').count()==1);g.go_back();g.wait_for_timeout(500);ok('back home',g.evaluate("document.body.dataset.tab")=='home');g.go_forward();g.wait_for_timeout(700);ok('forward',g.inner_text('#ask h2')=='Courses')
            g.click('#cvn >> text=By year');g.locator('.v7 .cl').nth(3).click();g.wait_for_timeout(900);ok('open course hides the row',g.evaluate("getComputedStyle(document.querySelector('#cvn')).visibility")=='hidden');g.keyboard.press('Escape');g.wait_for_timeout(600);ok('back by year',g.locator('.v7').count()==1);g.fill('#q','kafka');g.wait_for_timeout(1500);ok('results hide the row',g.evaluate("getComputedStyle(document.querySelector('#cvn')).visibility")=='hidden');g.screenshot(path='lb_q.png')
        g.close()
