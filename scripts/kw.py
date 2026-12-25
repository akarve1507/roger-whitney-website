from playwright.sync_api import sync_playwright as P
import json
live=json.load(open('/tmp/ki_live.json'));pid=live['pageOrder'][0]
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '',flush=True)
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for (w,h),how in (((1470,840),2),((390,844),2),((1024,700),1),((390,844),0),((1470,840),0)):
        for q in live['pages'].values(): q['how']=how
        for x in live['boxes'].values(): x['at'].setdefault('tall',{'x':.06,'y':.8})
        c=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce');c.add_init_script("localStorage.setItem('whitney-live',%s)"%json.dumps(json.dumps(live)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://localhost:8311/index.html');g.wait_for_timeout(4500);g.screenshot(path=f'kw_{w}_{how}h.png')
        n=g.evaluate("document.querySelectorAll('#mine .it:not([hidden]) .kb').length");ok(f'{w} home shows what has words',n==2,n);ok('no editing marks',g.locator('.ghost').count()==0)
        g.click('[data-page=library]');g.wait_for_timeout(900);g.evaluate("[...document.querySelectorAll('.v9 button')].find(b=>b.textContent.includes('Books')).click()");g.wait_for_timeout(1500);f=next(f for f in g.frames if 'page.html' in f.url);r=f.evaluate("[document.body.dataset.how,document.querySelectorAll('.cell').length,document.querySelector('#pane').scrollWidth-document.querySelector('#pane').clientWidth]");ok(f'{w} page {how}',r[1]==(3 if how else 1) and r[2]<=1,r);g.screenshot(path=f'kw_{w}_{how}p.png');c.close()
