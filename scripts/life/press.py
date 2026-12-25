from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch()
    for W,H in((1470,840),(390,844),(844,390),(1024,768),(2560,1300)):
        a=b.new_page(viewport={'width':W,'height':H});er=[];a.on('pageerror',lambda e:er.append(str(e)));a.on('response',lambda r:r.status>=400 and 'favicon' not in r.url and er.append(r.url));a.goto('http://localhost:8320/index.html');a.wait_for_timeout(1500);n=0
        for d in('The window','Today','The year'):
            a.click(f'#bar >> text="{d}"');a.wait_for_timeout(1600);f=a.frames[-1]
            if d=='The window':
                for q in('win','jars','stones','pile'):
                    f.click('#'+q);a.wait_for_timeout(1900)
                    if q=='win':
                        t=f.inner_text('#day h2');f.locator('#day button').nth(0).click();a.wait_for_timeout(300);assert t!=f.inner_text('#day h2')
                    else:
                        for i in range(3): f.locator('#text li button').nth(i).click();n+=1
                        r=f.evaluate("(()=>{const r=document.querySelector('#text').getBoundingClientRect(),b=document.querySelector('#back').getBoundingClientRect();return [r.top>=(r.left<b.right?b.bottom:0),r.bottom<=innerHeight]})()")
                        if r!=[True,True]: print('text does not fit',W,H,q,r)
                    a.screenshot(path=f'/tmp/pr_{W}_{q}.png')
                    a.keyboard.press('Escape') if q!='pile' else f.click('#back');a.wait_for_timeout(1600);assert f.evaluate("document.querySelector('#back').hidden&&!document.body.className.match(/photo|close/)"),q
                for t in('Evening','Morning'): f.click(f'text="{t}"')
                a.wait_for_timeout(700)
            elif d=='Today':
                for k in('Photos','Walks','Table','Books'):
                    f.click(f'nav >> text="{k}"');a.wait_for_timeout(200);x=f.inner_text('#d')
                    a.evaluate("0");f.locator('#t').focus();a.keyboard.press('ArrowLeft');a.wait_for_timeout(150);assert x!=f.inner_text('#d'),k
                bb=f.locator('#t').bounding_box();a.mouse.move(bb['x']+bb['width']*.3,bb['y']+20);a.mouse.down();a.mouse.move(bb['x']+bb['width']*.5,bb['y']+20,steps=5);a.mouse.up();a.wait_for_timeout(300)
            else:
                a.wait_for_timeout(2500)
                for k in('Photos','Walks','Table','Books'):
                    f.click(f'nav >> text="{k}"');a.wait_for_timeout(500);f.locator('#c').click(position={'x':W*.5,'y':H*.8-60});a.wait_for_timeout(700);assert f.is_visible('#big'),k;t=f.inner_text('#big h2');f.click('#a');a.wait_for_timeout(700);assert t!=f.inner_text('#big h2');f.click('#x');a.wait_for_timeout(700);assert not f.is_visible('#big')
            a.screenshot(path=f'/tmp/pr_{W}_{d[-4:].strip()}.png');n+=10
        print(W,H,'ok',er[:3]);a.close()
