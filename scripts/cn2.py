from playwright.sync_api import sync_playwright as P
import json,re
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
# one saved place shared by the website and the admin, as on the real address; ?who=guest has no right to change
mock=open('/tmp/mockdb.js').read().replace('sessionStorage','localStorage').replace("if (window.top !== window) return;","if (window.top !== window) return; const G=localStorage.getItem('guest');").replace("n==='assets'?assets:null","n==='assets'?(G?null:assets):null")
mock+="\naddEventListener('storage',e=>{});"
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(mock)
    def new(h=''):
        g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('requestfailed',lambda r:None);g.on('response',lambda r:r.status>=400 and print('404',r.url));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://localhost:8311/index.html'+h);return g
    g=new('#admin');g.evaluate("localStorage.setItem('guest','1')");g.close();z=new('#admin');z.wait_for_timeout(4000);Z=next(x for x in z.frames if x.url.endswith('admin.html'));ok('visitor is turned away',Z.locator('#door').inner_text().startswith('This page is for Roger Whitney'),Z.locator('#door').inner_text());z.screenshot(path='cn_guest.png')
    z.click if 0 else None;Z.evaluate("document.querySelector('#door button').click()");z.wait_for_timeout(4000);ok('guest reaches the website',z.locator('#home h1').count()==1);z.close()
    for w,h in((390,844),(844,390)):
        m=b.new_context(viewport={'width':w,'height':h}).new_page();m.goto('http://localhost:8311/index.html#admin');m.wait_for_timeout(4500);m.screenshot(path=f'cn_a{w}.png');m.goto('http://localhost:8311/index.html');m.reload();m.wait_for_timeout(9000);m.screenshot(path=f'cn_h{w}.png');m.close()
