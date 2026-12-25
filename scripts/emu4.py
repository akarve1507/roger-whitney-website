import json,subprocess,sys,time
from playwright.sync_api import sync_playwright
e=json.load(open('/tmp/emu.json'))
s=subprocess.Popen([e['command'],'serve',e['workDir']+'/site2','--shell-dir',e['shellDir'],'--runtime-dir',e['runtimeDir'],*sys.argv[1:]],stdout=subprocess.PIPE,text=True)
try:
    r=json.loads(s.stdout.readline());print({k:v for k,v in r.items() if k in('confinement','caps','db')})
    with sync_playwright() as p:
        b=p.chromium.connect_over_cdp(r['cdp']);g=b.contexts[0].new_page();g.on('console',lambda m:m.type in('error','warning') and print('LOG',m.text[:220]));g.on('pageerror',lambda x:print('ERR',str(x)[:200]))
        g.goto(r['shellUrl']);g.wait_for_timeout(12000)
        top=lambda:next(f for f in g.frames if f.url.startswith(r['contentOrigin']+'/_f/') and f.parent_frame and f.parent_frame==g.main_frame) if any(f.parent_frame==g.main_frame for f in g.frames) else None
        F=top() or next(f for f in g.frames if f.url.startswith(r['contentOrigin']));print([f.url[:90] for f in g.frames])
        print('claude.use',F.evaluate("(async()=>{const o={};for(const n of['db','assets'])o[n]=await Promise.race([claude.use(n).then(x=>!!x),new Promise(r=>setTimeout(()=>r('slow'),8000))]);return JSON.stringify(o)})()"))
        g.screenshot(path='/tmp/emu_home.png')
        F.evaluate("location.hash='#admin'");g.wait_for_timeout(9000);A=next((f for f in g.frames if 'admin.html' in f.url),None)
        for i in range(12):
            print(i,A.locator('#state').inner_text(),A.evaluate("[typeof window.claude,typeof parent.claude,typeof (parent.claude||{}).use].join()"));g.wait_for_timeout(1500)
            if A.locator('#state').inner_text()!='Opening your saved work': break
        print([f.url.split('?')[0][-40:] for f in g.frames])
        A=next((f for f in g.frames if 'admin.html' in f.url),None);print('state',A and A.locator('#state').inner_text(),'| door hidden',A and A.locator('#door').is_hidden());g.screenshot(path='/tmp/emu_admin.png')
        if A and A.locator('#state').inner_text()=='Everything is live':
            E=A.evaluate;print('tour',E("!!document.querySelector('#tour')"));g.screenshot(path='/tmp/emu_t.png')
            for _ in range(4): E("document.querySelector('#tour-n')&&document.querySelector('#tour-n').click()");g.wait_for_timeout(300)
            M=lambda t:(E("t=>[...document.querySelectorAll('#links button')].find(b=>b.textContent==t).click()",t),g.wait_for_timeout(2500))
            M('Course files');A.set_input_files('#files input[type=file] >> nth=0',{'name':'Week 1.txt','mimeType':'text/plain','buffer':b'First lecture'});g.wait_for_timeout(4000);print('file',E("document.querySelector('#files .rows').innerText"))
            M('Courses page');E("[...document.querySelectorAll('#cpage button')].find(b=>b.textContent=='Start a new semester').click()");g.wait_for_timeout(600);E("(()=>{const x=document.querySelector('#x-name');x.value='CS 635 Advanced Object-Oriented Design';x.oninput();[...document.querySelectorAll('#sem button')].find(b=>b.textContent=='Start the new semester').click()})()");g.wait_for_timeout(3000);print(A.locator('#state').inner_text(),'|',A.locator('#saved').inner_text())
            M('History and undo');A.locator('#copy9').click();g.wait_for_timeout(2500);g.screenshot(path='/tmp/emu_copy.png');print('copy says:',A.locator('#copysay').inner_text())
            print('dialog:',g.locator('[role=dialog]').all_inner_texts()[:3])
            for f in g.frames:
                for t in('Download','Save','Allow'):
                    try:
                        q=f.get_by_role('button',name=t,exact=True)
                        if q.count(): print('confirm',t);q.first.click();break
                    except Exception as x: pass
            g.wait_for_timeout(2500);print('copy says:',A.locator('#copysay').inner_text())
            E("document.querySelector('#publish').click()");g.wait_for_timeout(3000);print(A.locator('#state').inner_text());E("document.querySelector('#tosite').click()");g.wait_for_timeout(12000)
            F=next(f for f in g.frames if f.url.startswith(r['contentOrigin']) and f.parent_frame==g.main_frame);print('home class:',F.evaluate("document.querySelector('#now').innerText"));F.evaluate("location.hash='courses'");g.wait_for_timeout(2500);F.evaluate("[...document.querySelectorAll('.v button')].find(x=>/^Applied Large/.test(x.textContent)).click()");g.wait_for_timeout(2500);print(F.evaluate("document.querySelector('#files').innerText.slice(0,120)"));F.evaluate("[...document.querySelectorAll('#files a')].find(x=>/Week 1/.test(x.textContent)).click()");g.wait_for_timeout(9000);print('blob',F.evaluate("(async()=>{const u=[...document.querySelectorAll('#files a')].find(x=>/Week 1/.test(x.textContent)).getAttribute('href');const r=await Promise.race([fetch(u).then(r=>r.status+' '+r.headers.get('content-type')).catch(e=>'E '+e),new Promise(r=>setTimeout(()=>r('slow'),5000))]);return u+' '+r})()"));print('reads:',F.evaluate("document.querySelector('#sl').innerText"));g.screenshot(path='/tmp/emu_after.png')
finally: s.terminate()
