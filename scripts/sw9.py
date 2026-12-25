exec(open('/tmp/sm.py').read().split('with P() as p:')[0])
live=open('/tmp/sm_live.json').read()
with P() as p:
    b=p.chromium.launch(args=A)
    for W,H in((1470,840),(390,844)):
        c=b.new_context(viewport={'width':W,'height':H},has_touch=W<500,is_mobile=W<500);c.add_init_script(path='/tmp/mockdb.js');c.add_init_script("if(window.top===window)sessionStorage.setItem('mockdb',"+json.dumps(json.dumps({'site/home':{'json':live,'by':'x','at':1}}))+")")
        a=c.new_page();a.set_default_timeout(9000);a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.route('**/_blob/**',lambda r:r.fulfill(body='Hello from the lecture',content_type='text/plain'))
        a.goto('http://localhost:8311/index.html');a.wait_for_timeout(7000);T=lambda s:a.evaluate(s)
        ok('home class',T("document.querySelector('#now').textContent.includes('635')"))
        T("[...document.querySelectorAll('button,a')].find(x=>x.textContent.trim()=='Courses').click()");a.wait_for_timeout(1500);a.screenshot(path=f'sw_{W}_0.png')
        L="[...document.querySelectorAll('.v button')].map(x=>x.textContent).filter(x=>/Agents and|Applied Large|Advanced Object/.test(x))"
        print('subject',T(L))
        T("[...document.querySelectorAll('.v button')].find(x=>/^Serverless/.test(x.textContent)).click()");a.wait_for_timeout(1500);a.screenshot(path=f'sw_{W}_5.png');a.keyboard.press('Escape');a.wait_for_timeout(700)
        T("[...document.querySelectorAll('.v button')].find(x=>/Agents and/.test(x.textContent)).click()");a.wait_for_timeout(1500);ok('opens',T("dlg.open&&document.querySelector('#files').textContent.includes('Agents intro')"));a.screenshot(path=f'sw_{W}_1.png')
        T("[...document.querySelectorAll('#files a')].find(x=>/Agents intro/.test(x.textContent)).click()");a.wait_for_timeout(1200);ok('file opens here',T("!document.querySelector('#shelf').hidden&&document.querySelector('#sl').textContent.includes('Hello from')"));a.screenshot(path=f'sw_{W}_2.png');a.click('#sb');a.wait_for_timeout(400);ok('back to the course',T("dlg.open&&document.querySelector('#shelf').hidden"));a.keyboard.press('Escape');a.wait_for_timeout(900);print('after esc',T("[dlg.open,location.hash,document.body.className]"));
        T("[...document.querySelectorAll('button')].find(x=>x.textContent.trim()=='By year').click()");a.wait_for_timeout(500);print('year',T("[...document.querySelectorAll('.v section')].slice(0,3).map(x=>x.textContent)"));a.screenshot(path=f'sw_{W}_3.png')
        s=a.locator('input[type=search]:visible').first;s.fill('agents intro');a.wait_for_timeout(1500);print('search',T("[...document.querySelectorAll('li.say.hd')].map(x=>x.textContent)"));a.screenshot(path=f'sw_{W}_4.png');b9=a.locator('li.say.hd button').first;b9.click();a.wait_for_timeout(900);ok('hit opens',T("!document.querySelector('#shelf').hidden"),);a.click('#sb');a.wait_for_timeout(400);ok('back in results',a.locator('li.say.hd').count()>0)
        c.close()
