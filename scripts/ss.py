from playwright.sync_api import sync_playwright as P
CK="""()=>{const o=[],W=innerWidth,H=innerHeight;document.querySelectorAll('#plan *').forEach(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(!r.width||s.visibility=='hidden'||e.closest('#s-mode'))return;if(r.right>W+1||r.left<-1)o.push('wide '+e.tagName+e.className+e.textContent.slice(0,20));});const w=document.querySelector('#s-week');if(w.offsetHeight&&w.scrollHeight>w.clientHeight+2&&H>520)o.push('week tall '+w.scrollHeight+'/'+w.clientHeight);document.querySelectorAll('#plan button').forEach(b=>{const r=b.getBoundingClientRect();if(r.width&&!b.closest('#s-grid')&&r.height<42)o.push('small '+b.textContent+r.height)});return [...new Set(o)].slice(0,5)}"""
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in((1470,840),(1280,640),(1920,1000),(1024,600),(2560,1080),(390,844),(375,667),(820,1180),(844,390),(320,568)):
        c=b.new_context(viewport={'width':w,'height':h});g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.set_default_timeout(15000)
        g.add_init_script("localStorage.setItem('whitney-week-Spring 2027',JSON.stringify({p:0,a:[['10256','8993','8495','5904'],[],[]],want:['CS 668|Applied LLMs','CS 549|Machine Learning'],open:false}))")
        g.goto('http://localhost:8311/index.html#schedule');g.wait_for_timeout(2500);g.evaluate('World.paused=true');bad=[]
        if h==1000: g.evaluate("document.body.classList.add('dark')")
        for m in('find','plan','rooms','week'):
            if not g.locator(f'#s-mode [data-m={m}]').is_visible(): continue
            g.click(f'#s-mode [data-m={m}]');g.wait_for_timeout(500)
            if m=='find': g.fill('.s-q','cs 549');g.wait_for_timeout(350)
            bad+=[(m,x) for x in g.evaluate(CK)];g.screenshot(path=f'ss_{w}_{m}.png')
        print('ok  ' if not bad else 'FAIL',f'{w}x{h}',bad or '');c.close()
