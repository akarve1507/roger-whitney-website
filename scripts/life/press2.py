from playwright.sync_api import sync_playwright as P
import sys
OUT="""()=>{const bad=[];for(const e of document.querySelectorAll('button,a,h1,h2,p,b,span')){const s=getComputedStyle(e);if(s.visibility==='hidden'||!e.offsetParent&&s.position!=='fixed')continue;if(e.closest('.off,[inert],[hidden]'))continue;let o=1,q=e;while(q&&q!==document.body){o*=+getComputedStyle(q).opacity;q=q.parentElement}if(o<.1)continue;const r=e.getBoundingClientRect();if(!r.width)continue;if(r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>innerHeight+1){if(e.closest('.teach'))continue;bad.push((e.id||e.textContent).slice(0,24)+' '+[r.left,r.top,r.right,r.bottom].map(Math.round))}}return bad.slice(0,5)}"""
with P() as p:
    b=p.chromium.launch()
    for W,H in [tuple(map(int,x.split('x'))) for x in (sys.argv[1:] or ['1470x790','390x720','844x390','1024x768','2560x1300','820x1100','360x620'])]:
        a=b.new_page(viewport={'width':W,'height':H},reduced_motion='reduce');er=[];a.on('pageerror',lambda e:er.append(str(e)));a.on('response',lambda r:r.status>=400 and 'favicon' not in r.url and er.append(r.url));a.goto('http://localhost:8320/index.html');a.wait_for_timeout(1000);n=0
        def chk(f,w):
            r=f.evaluate(OUT)
            if r: print('  outside',W,H,w,r)
        def tch(f,w,open_):
            f.click(open_);a.wait_for_timeout(300);assert f.locator('.teach .subj li').count()==6;f.locator('.teach .subj button').nth(2).click();assert 'Serverless' in f.inner_text('.teach');assert f.locator('.teach .keep a').count()==2;f.click('.teach .bk');assert f.locator('.teach').count()==0
        for d in('The window','Today','The year','The notebook','The trail','Then and now'):
            a.click(f'#bar >> text="{d}"');a.wait_for_timeout(1000);f=a.frames[-1];chk(f,d)
            if d=='The window': tch(f,d,'#cap')
            elif d in('Today','The year'): tch(f,d,'nav >> text="Teaching"')
            elif d=='The notebook':
                for i in range(16):
                    chk(f,'page %d'%i)
                    r=f.evaluate("[...document.querySelectorAll('#L .pg,#R .pg')].filter(e=>e.scrollHeight>e.clientHeight+2).length")
                    if r and H>480 and H>650: print('  page overflows',W,H,i)
                    if i<15: assert not f.locator('#b').is_disabled(),i;f.click('#b');n+=1
                assert f.locator('#b').is_disabled();f.locator('#R .subj button').first.click()
                for t in('Photos','Walks','Table','Books','Blog','Teaching'): f.click(f'#tabs >> text="{t}"');assert f.locator('#tabs [aria-current=true]').inner_text()==t
            elif d=='The trail':
                f.click('#go')
                for i in range(1,7):
                    f.locator('nav button').nth(i).click();a.wait_for_timeout(250);chk(f,'stop %d'%i)
                    if i==1: t=f.inner_text('#t h2');f.locator('#big button').first.click();assert t!=f.inner_text('#t h2')
                    if i in(2,3,5):
                        for k in range(3): f.locator('#t li button').nth(k).click();assert f.locator('#t li p:visible').count()==1
                    ov=f.evaluate("(()=>{const a=document.querySelector('#t').getBoundingClientRect(),b=document.querySelector('#big'),c=b.getBoundingClientRect(),n=document.querySelector('nav').getBoundingClientRect();return [!b.classList.contains('off')&&a.right>c.left&&a.left<c.right&&a.top<c.bottom&&a.bottom>c.top,a.bottom>n.top+4]})()")
                    if any(ov): print('  overlap',W,H,i,ov)
            else:
                for t in('Then','Both','Now'): f.click(f'#e >> text="{t}"');a.wait_for_timeout(200);chk(f,t)
                for t in('Walks','Table','Books','Blog','Photos'): f.click(f'#k >> text="{t}"')
                f.locator('#s').focus();a.keyboard.press('ArrowRight');assert f.get_attribute('#s','aria-valuenow')=='10'
                f.click('#e >> text="Then"');f.locator('#then .subj button').nth(1).click();a.wait_for_timeout(200)
            if d in('The window','Today','The year'):
                f.click('#jot' if d=='The window' else 'nav >> text="Blog"');a.wait_for_timeout(500);f=a.frames[-1];assert 'blog/index' in f.url;f.click('.pick >> text="Walks"');assert f.locator('.ls li:visible').count()==1;f.click('.pick >> text="Everything"');f.locator('.ls a').nth(1).click();a.wait_for_timeout(400);f=a.frames[-1];assert 'sunrise' in f.url;w=f.evaluate('document.documentElement.scrollWidth-innerWidth');assert w<=0,w
                f.click('aside a >> nth=0');a.wait_for_timeout(300);f=a.frames[-1];f.click('.me');a.wait_for_timeout(500);f=a.frames[-1];assert d.split()[-1].lower() in f.url,f.url
            a.screenshot(path=f'/tmp/p2_{W}_{d.split()[-1]}.png')
        print(W,H,'ok',er[:3]);a.close()
