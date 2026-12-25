from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.on('pageerror',lambda e:print('ERR',str(e)[:300]));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000)
    a.evaluate("addEventListener('message',e=>{if(e.data&&e.data.arranged)console.log('A',JSON.stringify(e.data))},true)");a.on('console',lambda m:m.text.startswith('A ') and print(m.text))
    a.evaluate("[...document.querySelectorAll('#links button')].find(b=>b.textContent=='Home page').click()");a.wait_for_timeout(5000)
    a.evaluate("document.querySelector('#add').click();document.querySelector('.gi[data-k=box] .gc').click()");a.wait_for_timeout(2500);print(a.evaluate("JSON.stringify(Object.values(JSON.parse(__db()['site/draft'].json).boxes))"));print(a.evaluate("document.querySelector('#home').contentDocument.querySelector('#mine .it').getBoundingClientRect().toJSON()"))
