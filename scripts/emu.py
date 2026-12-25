import json,subprocess,sys,time
from playwright.sync_api import sync_playwright
e=json.load(open('/tmp/emu.json'))
s=subprocess.Popen([e['command'],'serve',e['workDir']+'/site','--shell-dir',e['shellDir'],'--runtime-dir',e['runtimeDir'],*sys.argv[1:]],stdout=subprocess.PIPE,text=True)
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
            A.evaluate("[...document.querySelectorAll('#links button')].find(b=>b.textContent=='Home page').click()");A.evaluate("document.querySelector('#office').value='Office GMCS 999';document.querySelector('#office').oninput()");g.wait_for_timeout(1500);A.evaluate("document.querySelector('#publish').click()");g.wait_for_timeout(2000);print('upload',A.evaluate("(async()=>{const c=document.createElement('canvas');c.width=c.height=20;const b=await new Promise(r=>c.toBlob(r));const a=await parent.claude.use('assets');try{await a.upload(b)}catch(e){var x=e.code}const r=await a.upload(new parent.Blob([b],{type:b.type}));return [x,!!r.id].join()})()"));print(A.locator('#state').inner_text(),A.locator('#saved').inner_text());A.evaluate("document.querySelector('#tosite').click()");g.wait_for_timeout(9000);print([f.url[-14:] for f in g.frames]);F=next(f for f in g.frames if f.url.startswith(r['contentOrigin']) and f.parent_frame==g.main_frame);print('website says',F.locator('#home .con').inner_text().replace('\n',' | '));g.screenshot(path='/tmp/emu_after.png')
finally: s.terminate()
