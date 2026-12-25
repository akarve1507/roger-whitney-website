from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch(args=['--disable-gpu','--disable-webgl','--disable-3d-apis'])
    for w,h in((1470,840),(1200,610)):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script("localStorage.setItem('whitney-live',%s)"%json.dumps(open('/tmp/ki_live.json').read()));g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://localhost:8311/index.html');g.wait_for_timeout(5000);g.screenshot(path=f'/tmp/no{w}.png')
        for t in('courses','library','schedule'):
            try: g.click(f'[data-page={t}]',timeout=3000);g.wait_for_timeout(900);print(w,t,g.inner_text('#ask h2') if t!='schedule' else g.evaluate("document.body.dataset.tab"));g.go_back();g.wait_for_timeout(600)
            except Exception as e: print(w,t,'NO',str(e)[:80])
        try: g.click('#now',timeout=3000);g.wait_for_timeout(1200);print('course opens',g.evaluate("document.querySelector('dialog').open"));g.screenshot(path=f'/tmp/no{w}c.png')
        except Exception as e: print('now NO',str(e)[:80])
