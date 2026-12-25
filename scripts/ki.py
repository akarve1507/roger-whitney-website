from playwright.sync_api import sync_playwright as P
import json,subprocess
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '',flush=True)
mock=open('/tmp/mockdb.js').read().replace('sessionStorage','localStorage')
FONT=subprocess.run("fc-list | grep -i ttf | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(mock)
    a=c.new_page();a.set_default_timeout(15000);a.on('pageerror',lambda e:print('ERR',str(e)[:300]));a.on('console',lambda m:m.type in('error','warning') and 'ERR_FAILED' not in m.text and 'GPU' not in m.text and 'three.js' not in m.text and 'GL' not in m.text and print('LOG',m.text[:200]));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000)
    F=lambda:next(f for f in a.frames if f!=a.main_frame);J=lambda s:a.evaluate(s)
    jc=lambda q,t:a.evaluate("([q,t])=>[...document.querySelectorAll(q)].find(b=>b.textContent.trim().startsWith(t)).click()",[q,t])
    draft=lambda:(a.wait_for_timeout(900),json.loads(J("__db()['site/draft'].json")))[1]
    def add(k): J("()=>document.querySelector('#add').click()");J(f"()=>document.querySelector('.gi[data-k={k}] .gc').click()")
    def rect(s): # in the outer page
        s0=J("(()=>{const r=document.querySelector('#home').getBoundingClientRect();return [r.left,r.top,r.width/document.querySelector('#home').offsetWidth]})()");r=F().evaluate("s=>{const e=[...document.querySelectorAll(s)].pop(),r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}",s);return [s0[0]+r[0]*s0[2],s0[1]+r[1]*s0[2],r[2]*s0[2],r[3]*s0[2]]
    def drag(x,y,dx,dy): a.mouse.move(x,y);a.mouse.down();a.mouse.move(x+dx/2,y+dy/2,steps=3);a.mouse.move(x+dx,y+dy,steps=3);a.mouse.up();a.wait_for_timeout(500)
    # a page
    jc('#links button','Add a page');a.wait_for_timeout(1500);a.fill('[data-k="p-title"]','Books');add('title');a.fill('[data-k="heading"]','What I read');add('text');a.fill('[data-k="heading"]','Reading now');a.fill('[data-k="text"]','A book about mountains.');add('list');add('button');a.fill('[data-k="label"]','Library');a.wait_for_timeout(900)
    d=draft();pid=d['pageOrder'][0];O=d['pages'][pid]['order'];ok('starts on auto arrange',d['pages'][pid]['how']==1)
    r=rect(f'[data-part="block:{O[1]}"]');t=rect(f'[data-part="block:{O[2]}"]');drag(r[0]+30,r[1]+20,t[0]+t[2]-r[0]-50,10);o=draft()['pages'][pid]['order'];ok('drag changes the order',o==[O[0],O[2],O[1],O[3]],[O.index(x) for x in o])
    a.mouse.click(*[rect(f'[data-part="block:{O[1]}"]')[0]+20,rect(f'[data-part="block:{O[1]}"]')[1]+15]);a.wait_for_timeout(500);k=rect('.mark.on i');drag(k[0]+k[2]/2,k[1]+k[3]/2,-150,0);ok('corner changes the width',draft()['pages'][pid]['blocks'][O[1]].get('span',0) in range(2,6),draft()['pages'][pid]['blocks'][O[1]].get('span'))
    jc('.arr9 button','By hand');a.wait_for_timeout(1200);d=draft()['pages'][pid];ok('by hand keeps the arrangement',d['how']==2 and all('at' in x for x in d['blocks'].values()));a.screenshot(path='ki1.png')
    r=rect(f'[data-part="block:{O[1]}"]');q0=draft()['pages'][pid]['blocks'][O[1]]['at'];drag(r[0]+30,r[1]+18,-60,90);q=draft()['pages'][pid]['blocks'][O[1]]['at'];ok('drag by hand',q['y']>q0['y']+.05,(q0,q))
    k=rect('.mark.on i');drag(k[0]+k[2]/2,k[1]+k[3]/2,70,60);q2=draft()['pages'][pid]['blocks'][O[1]]['at'];ok('size by hand',q2['w']>q['w'] and q2.get('h',0)>q.get('h',0),(q,q2));a.screenshot(path='ki2.png')
    a.keyboard.press('ArrowRight');a.wait_for_timeout(900);ok('arrow key',draft()['pages'][pid]['blocks'][O[1]]['at']['x']>q2['x'])
    a.keyboard.press('Control+z');a.wait_for_timeout(500);ok('undo from the picture',abs(draft()['pages'][pid]['blocks'][O[1]]['at']['x']-q2['x'])<1e-6)
    J("()=>document.querySelector('#tidy').click()");a.wait_for_timeout(900);z=draft()['pages'][pid]['blocks'];ok('auto arrange by hand tidies',z[O[1]]['at']!=q2)
    # look
    J(f"()=>{{const h=document.querySelector('[data-row=\"{O[1]}\"] .rh');if(h.getAttribute('aria-expanded')!='true')h.click()}}");J("()=>document.querySelectorAll('.rows .open .fold9').forEach(d=>d.open=true)");a.wait_for_timeout(300)
    jc('.rows .open .sw9 button','Dark');jc('.rows .open .seg button','Middle');J("()=>{const i=[...document.querySelectorAll('.rows .open .sl9 input')][0];i.value=150;i.oninput()}");J("()=>{const i=[...document.querySelectorAll('.rows .open .sl9 input')].pop();}");a.wait_for_timeout(900);st=F().evaluate(f"(()=>{{const e=document.querySelector('[data-part=\"block:{O[1]}\"] .kb'),s=getComputedStyle(e);return [s.backgroundColor,s.color,s.textAlign,s.getPropertyValue('--z')]}})()");ok('look',st==['rgb(14, 32, 39)','rgb(255, 255, 255)','center','1.5'],st);a.screenshot(path='ki3.png')
    # font for one thing, and a font file of his own
    J("()=>[...document.querySelectorAll('.rows .open .fonts9 button')][0].click()");a.wait_for_timeout(400);ok('font list',J("document.querySelector('#pt').textContent")=='Font for these words',J("document.querySelector('#pt').textContent"));a.locator('#ph input[type=file]').set_input_files(FONT);a.wait_for_timeout(1200);d=draft();ok('own font kept',len(d['ownFonts'])==1 and d['fonts'].get('b:'+O[1],[0])[0]==d['ownFonts'][0][0],d['fonts']);a.screenshot(path='ki4.png');J("()=>document.querySelector('#pb').click()")
    ok('own font shows',d['ownFonts'][0][0] in F().evaluate(f"getComputedStyle(document.querySelector('[data-part=\"block:{O[1]}\"] .kb')).fontFamily"))
    # home
    jc('#links button','Home page');a.wait_for_timeout(5000);add('box');a.fill('[data-row] .open [data-k="heading"], .rows .open [data-k="heading"]','News');a.fill('.rows .open [data-k="text"]','New lectures are up.');add('button');a.fill('.rows .open [data-k="label"]','Syllabus');add('picture');a.wait_for_timeout(900);ids=list(draft()['boxes']);a.screenshot(path='ki5.png')
    hit0=F().evaluate("(()=>{const h=document.querySelector('#home h1').getBoundingClientRect();return [...document.querySelectorAll('#mine .it')].filter(e=>{const a=e.getBoundingClientRect();return a.left<h.right&&a.right>h.left&&a.top<h.bottom&&a.bottom>h.top}).length})()");ok('new things land in free space',hit0==0,hit0)
    ok('on home',F().evaluate("document.querySelectorAll('#mine .it .kb').length")==3)
    J("()=>document.querySelector('#tidy').click()");a.wait_for_timeout(1500);print('toast:',J("document.querySelector('#toast span').textContent"));a.screenshot(path='ki6.png')
    hit=F().evaluate("""()=>{const R=q=>[...document.querySelectorAll(q)].map(e=>e.getBoundingClientRect()).filter(r=>r.width),I=R('#mine .it'),C=R('#home h1,#home .who,#home .edu,#now,#home .con,#pages');const f=World.frame();C.push({left:f.left,right:f.left+f.width,top:f.bottom-14*f.unit,bottom:f.bottom});let n=0;I.forEach((a,i)=>[...C,...I.slice(i+1)].forEach(b=>{if(a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top)n++}));return n}""");ok('nothing overlaps after auto arrange',hit==0,hit)
    r=rect('#home .edu');drag(r[0]+20,r[1]+8,-40,120);a.wait_for_timeout(1200);s=draft().get('spots',{});print(s);ok('his own words move',s.get('wide',{}).get('edu',{}).get('y',0)>.05,s);r=rect(f'[data-part="box:{ids[0]}"]');drag(r[0]+20,r[1]+12,30,20);a.wait_for_timeout(300);k=rect('.mark.on i');w0=draft()['boxes'][ids[0]]['at']['wide'].get('w',0);drag(k[0]+k[2]/2,k[1]+k[3]/2,60,0);ok('size on home',draft()['boxes'][ids[0]]['at']['wide']['w']>w0)
    a.screenshot(path='ki7.png');jc('.lead9 button','Put your words back');a.wait_for_timeout(500);ok('words back',not draft()['spots']['wide'])
    J("()=>document.querySelector('#publish').click()");a.wait_for_timeout(1500);live=json.loads(J("__db()['site/home'].json"));json.dump(live,open('ki_live.json','w'));ok('published',len(live['boxes'])==3)
