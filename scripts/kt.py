from playwright.sync_api import sync_playwright as P
import json
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
mock=open('/tmp/mockdb.js').read().replace('sessionStorage','localStorage')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(mock)
    a=c.new_page();a.set_default_timeout(12000);a.on('pageerror',lambda e:print('ERR',str(e)[:300]));a.on('console',lambda m:m.type in('error','warning') and 'ERR_FAILED' not in m.text and 'GPU' not in m.text and 'GL' not in m.text and print('LOG',m.text[:200]));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000)
    F=lambda:next(f for f in a.frames if f!=a.main_frame);J=lambda s:a.evaluate(s)
    jc=lambda q,t:a.evaluate("([q,t])=>[...document.querySelectorAll(q)].find(b=>b.textContent.trim().startsWith(t)).click()",[q,t])
    jc('#links button','Add a page');a.wait_for_timeout(1500);a.fill('[data-k="p-title"]','Everything')
    a.click('#add');a.wait_for_timeout(1200);a.screenshot(path='kt_gal.png');n=a.locator('.gi').count();ok('gallery has 40',n==40,n)
    a.fill('#gal input','map');ok('search',a.locator('.gi:visible').count()>=1 and 'Place' in a.locator('.gi:visible').first.inner_text());a.keyboard.press('Escape');a.wait_for_timeout(300)
    if a.locator('#gal').count(): a.keyboard.press('Escape')
    kinds=J("Kit.GROUPS.flatMap(g=>g[1])")
    for k in kinds:
        J("()=>document.querySelector('#add').click()");J(f"()=>document.querySelector('.gi[data-k={k}] .gc').click()")
    a.wait_for_timeout(1500);r=F().evaluate("[...document.querySelectorAll('.grid .cell')].map(c=>[c.dataset.says,c.offsetHeight,c.scrollWidth>c.clientWidth+2])");ok('all on the page',len(r)==40,len(r));ok('none broken',all(x[1]>8 and not x[2] for x in r),[x for x in r if x[1]<=8 or x[2]])
    for i in range(0,6): F().evaluate(f"document.querySelector('#pane').scrollTop={i}*document.querySelector('#pane').clientHeight*.95");a.wait_for_timeout(150);a.locator('#shell').screenshot(path=f'kt_p{i}.png')
    # forms of every kind open without an error
    bad=J("""async()=>{const o=[];for(const h of document.querySelectorAll('.rows .rh')){const li=h.closest('li');if(!li.classList.contains('open'))h.click();await new Promise(r=>setTimeout(r,20));const n=li.querySelectorAll('.in input,.in textarea,.in button').length;if(n<4)o.push(li.innerText.slice(0,30));h.click();}return o}""");ok('every form opens',not bad,bad)
    b2=c.new_page();b2.close()
    a.screenshot(path='kt_adm.png')
