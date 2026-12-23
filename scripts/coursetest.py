from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1470,'height':840});g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.goto('http://localhost:8310/index.html');g.wait_for_timeout(6000);f=g.frames[1];f.evaluate("World.paused=true;World.step(24,3)")
    g.locator('#h-course').scroll_into_view_if_needed();g.fill('#c-where','P 200');g.fill('#hours','Office hours Monday 2 to 4 pm');g.wait_for_timeout(300);g.screenshot(path='/tmp/c1.png')
    print(f.evaluate("[document.querySelector('#nt').textContent,document.querySelector('#home .con').textContent]"))
    g.uncheck('#c-on');g.wait_for_timeout(200);print('off',f.evaluate("document.querySelector('#now').hidden"));g.check('#c-on');g.wait_for_timeout(200)
    f.evaluate("document.querySelector('#now').click()");g.wait_for_timeout(900);g.screenshot(path='/tmp/c2.png');print(f.evaluate("document.querySelector('#cd').innerText.slice(0,420)"))
    f.evaluate("document.querySelector('#cx').click();__open(10)");g.wait_for_timeout(300);print('other course',f.evaluate("[document.querySelector('#cf').hidden,document.querySelector('#cw').textContent]"))
