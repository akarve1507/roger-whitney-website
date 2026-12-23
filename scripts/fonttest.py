from playwright.sync_api import sync_playwright as P
import re,urllib.parse,os,glob
R='/tmp/ft/node_modules/'
MAP={'Playfair Display':'@fontsource/spectral/files/spectral-latin-400-normal.woff2'}
def css(route):
    q=urllib.parse.parse_qs(urllib.parse.urlparse(route.request.url).query);n=q['family'][0].split(':')[0];s=n.lower().replace(' ','-')
    f=glob.glob(R+f'@fontsource*/{s}/files/{s}-latin-*normal.woff2');f=[x for x in f if 'ext' not in x and ('400' in x or 'wght' in x or 'opsz' in x)]
    if not f: return route.abort()
    import base64;d=base64.b64encode(open(f[0],'rb').read()).decode()
    route.fulfill(status=200,content_type='text/css',body=f"@font-face{{font-family:'{n}';src:url(data:font/woff2;base64,{d});font-weight:100 900}}")
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});g=c.new_page();g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));c.route('**/fonts.googleapis.com/**',css)
    g.goto('http://localhost:8310/index.html');g.wait_for_timeout(6000);f=g.frames[1];f.evaluate("World.paused=true;World.step(24,3)")
    g.locator('#h-letters').scroll_into_view_if_needed();g.wait_for_timeout(300);g.screenshot(path='/tmp/a1.png')
    g.locator('#fonts button').first.click();g.wait_for_timeout(1500);g.screenshot(path='/tmp/a2.png')
    q=g.locator('#q')
    for t in ('garamond','Playfare','elegant','times','signature','lat','zzzzqq'):
        q.fill(t);g.wait_for_timeout(300);print(t,g.evaluate("[document.querySelector('#pl p')?.textContent,...[...document.querySelectorAll('#pl .f span')].slice(0,5).map(x=>x.textContent)]"))
    q.fill('josefin sans');g.wait_for_timeout(500);g.locator('#pl .f').first.click();g.wait_for_timeout(1200);print('whole',f.evaluate("[getComputedStyle(document.querySelector('#home h1')).fontFamily,getComputedStyle(document.querySelector('#home .who')).fontFamily,document.fonts.check('20px \"Josefin Sans\"'),World.frame().left,document.querySelector('#home .box').getBoundingClientRect().right]"))
    g.locator('#pb').click();g.locator('#fonts button').nth(2).click();g.locator('#q').fill('eb gar');g.wait_for_timeout(400);g.locator('#pl .f').first.click();g.wait_for_timeout(1200);print('name',f.evaluate("[getComputedStyle(document.querySelector('#home h1')).fontFamily,getComputedStyle(document.querySelector('#home .who')).fontFamily]"));f.evaluate("World.step(.5,4)");g.screenshot(path='/tmp/a3.png')
    g.keyboard.press('Escape');print(g.evaluate("[...document.querySelectorAll('#fonts button')].map(b=>b.textContent)"),g.evaluate("document.activeElement.textContent"))
    g.locator('#undo').click();g.wait_for_timeout(900);print('undo',f.evaluate("getComputedStyle(document.querySelector('#home h1')).fontFamily"),g.locator('#fonts button').first.text_content())
