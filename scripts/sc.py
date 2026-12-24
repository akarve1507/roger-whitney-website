from playwright.sync_api import sync_playwright as P
import re
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':1470,'height':840},accept_downloads=True,permissions=['clipboard-read','clipboard-write']);g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('console',lambda m:m.type=='error' and 'favicon' not in m.text and '404' not in m.text and print('CON',m.text[:300]));g.set_default_timeout(15000)
    g.goto('http://localhost:8311/index.html#schedule');g.wait_for_timeout(3000);g.evaluate('World.paused=true');g.screenshot(path='sc_0.png')
    say=lambda:g.inner_text('#s-out .s-say') if g.locator('#s-out .s-say').count() else ''
    def ask(q):
        g.fill('.s-q',q);g.wait_for_timeout(400);return say()
    for q in('cs 668','CS668','biology tuesday morning','math after 5 pm','online history','graduate computer science','whitney','data science mw','tuesday 2 pm','10256','reinforcement learning','machine lerning','comp sci before noon','art history','civil engineering friday','stat 250','gmcs 324','CS between 2 and 5','r a 101','philosophy evening 3 units','cs open','xyzzy','programming','spanish 101 mwf','m w biology','lh 343 tuesday','homayouni'):
        s=ask(q);n=g.locator('#s-out .s-l>li').count();first=g.locator('#s-out .s-l>li').first.inner_text().split('\n')[0] if n else '-';print(f'{q:28}| {s} | {first}',g.locator('#s-out > .s-b').first.inner_text() if g.locator('#s-out > .s-b').count() and not n else '')
    ask('cs 668');g.click('#s-out .s-b >> text=Add');g.wait_for_timeout(600);ok('added',g.locator('.bk9').count()==2);ok('units','3 units, 2 days' in g.inner_text('#s-head'),g.inner_text('#s-head'))
    ask('cs 549');g.wait_for_timeout(200);ok('clash told','Same time as CS 668' in g.inner_text('#s-out'));g.locator('#s-out .s-r').nth(2).hover();g.wait_for_timeout(200);ok('ghost',g.locator('.gh').count()==2,g.locator('.gh').count());g.screenshot(path='sc_1.png')
    g.locator('#s-out .s-r .s-b').nth(0).click();g.wait_for_timeout(600);ok('same time warned','same time' in g.inner_text('#s-say'),g.inner_text('#s-say'));g.screenshot(path='sc_2.png');g.click('#s-do >> text=Undo');g.wait_for_timeout(500);ok('undo',g.locator('.bk9').count()==2)
    g.locator('.bk9').first.click();g.wait_for_timeout(200);ok('details','Class number 10256' in g.inner_text('#s-say') and '1 of 50 seats' in g.inner_text('#s-say'),g.inner_text('#s-say'))
    g.locator('[data-c="0-14"]').click();g.wait_for_timeout(500);ok('press an hour',g.input_value('.s-q')=='Monday 2 pm' and 'class' in say(),say())
    # plan
    g.click('#s-mode >> text=Plan it for me');g.click('#s-pane >> text=Use the courses in my week');
    for q in('cs 549','cs 514','cs 577'):
        g.fill('.s-q',q);g.wait_for_timeout(300);g.keyboard.press('Enter');g.wait_for_timeout(300)
    ok('says full',g.inner_text('#s-pane .s-say').startswith('It works only'),g.inner_text('#s-pane .s-say'));g.click('#s-pane >> text=Show them anyway');g.wait_for_timeout(700);ok('names the full ones','full now' in g.inner_text('#s-say'),g.inner_text('#s-say'));print(g.inner_text('#s-head').replace('\n',' | '));g.screenshot(path='sc_3.png');h=g.inner_text('#s-head h3');g.click('#s-head .nx9');g.wait_for_timeout(700);ok('next',g.inner_text('#s-head h3')!=h);n0=h
    g.click('#s-pane >> text=Fri');g.wait_for_timeout(400);print('Fri free:',g.inner_text('#s-head h3'));ok('no Friday',not g.locator('.dy9').nth(4).locator('.bk9').count());g.locator('[data-c="0-14"]').click(force=True) if not g.locator('.dy9').nth(0).locator('.bk9').count() else None
    g.select_option('.s-two select >> nth=0','720');g.wait_for_timeout(400);g.click('#s-pane >> text=Tue');g.wait_for_timeout(400);print('impossible:',g.inner_text('#s-pane .s-say'));g.click('#s-pane >> text=Tue');g.wait_for_timeout(400)
    g.click('#s-head >> text=Use this one');g.wait_for_timeout(600);ok('used',g.locator('.bk9').count()>=7 and 'My week' in g.inner_text('#s-head'),g.inner_text('#s-head'));g.screenshot(path='sc_4.png')
    with g.expect_download() as d: g.click('#s-do >> text=Add to my calendar')
    d.value.save_as('t.ics');t=open('t.ics').read();print(re.search(r'BEGIN:VEVENT.*?END:VEVENT',t,re.S)[0])
    with g.expect_download() as d: g.click('#s-do >> text=Save a picture')
    d.value.save_as('t.png');g.click('#s-do >> text=Copy class numbers');g.wait_for_timeout(300);print(g.inner_text('#s-say'),'|',g.evaluate('navigator.clipboard.readText()'))
    # rooms
    g.click('#s-mode >> text=Empty rooms');g.wait_for_timeout(400);g.locator('[data-c="1-10"]').click();g.wait_for_timeout(300);print(g.inner_text('#s-pane .s-say'));g.locator('[data-r]').first.click();g.wait_for_timeout(700);g.screenshot(path='sc_5.png');ok('room week',g.locator('.bk9').count()>1);
    ch=g.evaluate("""async()=>{const R=await (await fetch('files/spring.json')).json();const mm=(s)=>{const m=/^(\\d+):(\\d+) ([AP])M$/.exec(s);return m?(+m[1]%12+(m[3]=='P'?12:0))*60+ +m[2]:null};const busy=new Set(R.filter(x=>x[8].includes('T')&&x[8].length<6&&mm(x[6])<=600&&mm(x[7])>600).map(x=>x[5]));return [...document.querySelectorAll('[data-r]')].filter(b=>busy.has(b.dataset.r)).map(b=>b.dataset.r)}""");ok('rooms really empty',not ch,ch)
    # keeps
    g.reload();g.wait_for_timeout(3000);ok('kept',g.locator('.bk9').count()>=7);g.click('#s-head .pl >> text=B');g.wait_for_timeout(400);ok('plan B empty',g.locator('.bk9').count()==0);g.click('#s-term >> text=Fall 2026');g.wait_for_timeout(1500);ok('fall','ended on December 11' in g.inner_text('#s-note'),g.inner_text('#s-note'));ok('no calendar in fall','calendar' not in g.inner_text('#s-do'));g.click('#pb');g.wait_for_timeout(900);ok('back home',g.evaluate("document.querySelector('#plan').hidden&&document.body.dataset.tab=='home'"))
