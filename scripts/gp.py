from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000);S=Image.new('RGB',(2000,1740));k=0
    def sh():
        global k
        a.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((990,566)),((k%2)*1000,(k//2)*580));k+=1
    def menu(t): a.evaluate("t=>{document.querySelectorAll('#links .fold[aria-expanded=false]').forEach(e=>e.click());[...document.querySelectorAll('#links button')].filter(e=>!e.matches('.fold')).find(e=>e.textContent.trim()==t).click()}",t);a.wait_for_timeout(700)
    for t in('Home page','Help'):
        menu(t);sh();v=[x for x in a.locator('.glide .gd').all() if x.is_visible()];print(t,'arrows',len(v));v[0].click();a.wait_for_timeout(700);print('  moved',a.evaluate("[...document.querySelectorAll('.gl')].map(e=>Math.round(e.scrollTop))"))
    print(a.evaluate("[...document.querySelectorAll('.pmw')].length"),a.evaluate("getComputedStyle(document.querySelector('#steps')).display"))
    S.save('gp.jpg',quality=88);menu('Home page');a.evaluate("document.querySelector('#all').scrollTop=0");a.wait_for_timeout(300);a.mouse.click(590,586);a.wait_for_timeout(500);a.locator('input[type=file]').first.set_input_files('/home/claude/one/portrait.jpg');a.wait_for_timeout(6000);a.wait_for_timeout(900);sh();a.wait_for_timeout(1500);print('zoom seen',a.locator('#zoom').is_visible());a.evaluate("document.querySelector('#zoom').closest('label').scrollIntoView()");a.wait_for_timeout(300);sh();z=a.evaluate('zoom.value') if False else a.evaluate("document.querySelector('#zoom').value");a.locator('.pm').nth(1).click();print('slider',z,a.evaluate("document.querySelector('#zoom').value"));a.locator('#steps button').first.click();btn=a.evaluate("[...document.querySelectorAll('#all button')].filter(e=>e.offsetHeight).map(e=>e.textContent.trim().slice(0,30)).slice(0,30)");print(btn)
    sh()
    S.save('gp.jpg',quality=88)
