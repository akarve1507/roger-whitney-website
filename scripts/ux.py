from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(path='/tmp/mockdb.js');g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.route('**/_blob/*',lambda r:r.fulfill(path='/tmp/place.jpg'))
    f=lambda:next(x for x in g.frames if 'home.html' in x.url or 'page.html' in x.url)
    A=lambda:g.evaluate("(document.activeElement.tagName+' '+(document.activeElement.textContent||document.activeElement.value||'').trim().slice(0,30))")
    g.goto('http://localhost:8310/index.html');g.wait_for_timeout(5000);f().evaluate("World.paused=true;World.step(18,3)");g.screenshot(path='/tmp/u1.png')
    # typing in course files is kept
    g.click('#links >> text="Course files"');g.wait_for_timeout(900);g.click('text="Add a link instead"');g.keyboard.type('Week one, introduction to models',delay=25);g.wait_for_timeout(1000);print('title:',g.input_value('.rows input >> nth=0'),'|',A());g.screenshot(path='/tmp/u2.png')
    g.select_option('#files select','+');g.wait_for_timeout(300);g.keyboard.type('Fall 2026, CS 696',delay=20);g.keyboard.press('Enter');g.wait_for_timeout(300);print('class:',g.eval_on_selector('#files select','e=>e.value'));g.select_option('#files select',index=0)
    # pictures
    g.click('#links >> text="Home page"');g.click('#s-photo summary');g.click('#slot button >> nth=3');g.wait_for_timeout(300);f().evaluate("World.step(7,4)");g.wait_for_timeout(900);g.screenshot(path='/tmp/u3.png');print('up',f().evaluate("World.parked"));g.click('#back');g.wait_for_timeout(300);print('closed',f().evaluate("World.parked"))
    # focus
    g.click('#links .new');g.keyboard.type('Trips');g.click('#pages .kinds button >> nth=1');g.keyboard.press('Tab');print('in block',A());g.click('text="Hide it"');print('hide',A());g.click('text="Delete this block"');g.click('text="Press again to delete this block"');print('deleted',A());g.click('#toast button');print('undo',A());g.click('#publish');print('published',A())
    # real photo in a block
    g.locator('.rows input[type=file]').first.set_input_files('/tmp/place.jpg');g.wait_for_selector('.focus',timeout=20000);g.wait_for_timeout(900);g.screenshot(path='/tmp/u4.png');print(g.inner_text('.rows .rs'))
    g.click('text="Choose a photo"') if g.is_visible('text="Choose a photo"') else None
    g.set_viewport_size({'width':390,'height':844});g.wait_for_timeout(500);(g.click('#menub'),g.click('#links >> text="Start"'));g.wait_for_timeout(1500);g.screenshot(path='/tmp/u5.png');g.set_viewport_size({'width':735,'height':420});g.wait_for_timeout(500);g.screenshot(path='/tmp/u6.png');print('sideways',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
