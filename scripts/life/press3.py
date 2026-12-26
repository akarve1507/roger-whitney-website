from playwright.sync_api import sync_playwright as P
exec(open('/home/claude/life/press2.py').read().split('with P()')[0])
with P() as p:
    b=p.chromium.launch()
    for W,H in((1470,790),(390,720),(844,390),(1024,768),(2560,1300),(820,1100),(360,620),(1920,1080)):
        a=b.new_page(viewport={'width':W,'height':H},reduced_motion='reduce');er=[];a.on('pageerror',lambda e:er.append(str(e)));a.on('response',lambda r:r.status>=400 and 'favicon' not in r.url and er.append(r.url))
        a.goto('http://localhost:8320/index.html');a.wait_for_timeout(900);f=a.frames[-1];assert 'postcard' in f.url;T=lambda:f.inner_text('#front b');v=lambda x:f.evaluate("getComputedStyle(document.querySelector('%s')).display"%x)
        def stamp(on):
            q=f.evaluate("()=>{const a=document.querySelector('#st').getBoundingClientRect(),h=document.querySelector('#slot').getBoundingClientRect(),c=document.querySelector('#pile').getBoundingClientRect();return [Math.abs(a.left-h.left)<2&&Math.abs(a.top-h.top)<2,a.left>c.left&&a.right<=c.right&&a.top>=c.top&&a.bottom<c.bottom]}");assert q[1 if on else 0],(W,on,q)
            hit=f.evaluate("()=>{const a=document.querySelector('#st').getBoundingClientRect();return [...document.querySelectorAll('h1,#who>p,nav button,#ctl button,#back:not([inert]) #msg *,#back:not([inert]) #to li,#mark')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.left<a.right-1&&r.right>a.left+1&&r.top<a.bottom-1&&r.bottom>a.top+1}).map(e=>(e.id||e.textContent).slice(0,20))}")
            if hit: print('  stamp touches',W,H,hit)
        def chk(w):
            r=[x for x in (f.evaluate(OUT) or [])]
            if r: print('  outside',W,H,w,r)
        t0=T();assert f.locator('#n').is_disabled();stamp(0);chk('front');f.click('#p');assert T()!=t0;f.click('#n');assert T()==t0
        f.click('#front');a.wait_for_timeout(300);stamp(1);assert "Roger" in f.inner_text('#msg');f.click('#turn');a.wait_for_timeout(100);stamp(0)
        a.keyboard.press('ArrowLeft');assert T()!=t0
        for q,n in(('Walks',3),('Table',3),('Books',3)):
            f.click(f'nav >> text="{q}"');a.wait_for_timeout(100);s=set()
            for i in range(n):
                f.click('#turn');a.wait_for_timeout(60);stamp(1);chk(q+str(i));s.add(T())
                if f.evaluate("M.scrollHeight>M.clientHeight+3"): print('  scrolls',W,H,q,i)
                f.click('#turn')
                if i<n-1: f.click('#n')
            assert len(s)==n
        f.click('nav >> text="Teaching"');a.wait_for_timeout(150);assert f.locator('#msg .subj li').count()==6;f.locator('#msg .subj button').nth(2).click();assert 'Serverless' in f.inner_text('#msg');assert f.locator('#msg .keep a').count()==2;stamp(1)
        f.click('nav >> text="Blog"');a.wait_for_timeout(150);a.screenshot(path=f'/tmp/dx/q_{W}.png');f.click('#msg .keep a');a.wait_for_timeout(500);f=a.frames[-1];assert 'blog/index' in f.url;f.locator('.ls a').first.click();a.wait_for_timeout(400);f=a.frames[-1];assert f.locator('.by img').is_visible();assert f.evaluate('document.documentElement.scrollWidth-innerWidth')<=0
        if W in(1470,390): f.locator('.by').scroll_into_view_if_needed();a.screenshot(path=f'/tmp/dx/by_{W}.png')
        f.click('.me');a.wait_for_timeout(500);assert 'postcard' in a.frames[-1].url
        for d,o in(('Today','nav >> text="Teaching"'),):
            a.click(f'#bar >> text="{d}"');a.wait_for_timeout(700);f=a.frames[-1];f.click(o);a.wait_for_timeout(200);a.screenshot(path=f'/tmp/dx/t_{W}.png')
        print(W,H,'ok',er[:3]);a.close()
