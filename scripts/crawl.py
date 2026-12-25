"""Press every button on every screen of the website. Report the ones that do nothing, break, or leave you stuck"""
exec(open('/tmp/sm.py').read().split('with P() as p:')[0])
import sys
live=open('/tmp/sm_live.json').read()
HOOK="""window.__n=0;window.__outs=[];addEventListener('DOMContentLoaded',()=>{new MutationObserver(l=>{for(const m of l)if(!(m.type==='attributes'&&/^(style)$/.test(m.attributeName)&&m.target.closest&&m.target.closest('canvas,#ball')))window.__n++;}).observe(document.documentElement,{subtree:true,childList:true,attributes:true,characterData:true})});document.addEventListener('scroll',()=>window.__n++,true);document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(a&&!e.defaultPrevented&&(a.target==='_blank'||/^(mailto|tel):/.test(a.href))){window.__outs.push(a.href);window.__n++;e.preventDefault();}});window.open=(u)=>{window.__outs.push(u);window.__n++;return null;};"""
SEL="button,a[href],summary,select,input"
VIS="""()=>[...document.querySelectorAll('button,a[href],summary')].filter(e=>{if(e.disabled||e.closest('[inert]'))return false;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width<4||r.height<4||s.visibility==='hidden'||+s.opacity===0||r.right<1||r.left>innerWidth-1)return false;const x=Math.min(innerWidth-2,Math.max(1,r.left+r.width/2)),y=r.top+r.height/2;if(y<0||y>innerHeight)return false;const t=document.elementFromPoint(x,y);return t&&(e.contains(t)||t.contains(e));}).map(e=>{window.__id=(window.__id||0)+1;e.dataset.cr=window.__id;return [window.__id,(e.getAttribute('aria-label')||e.textContent||e.id).trim().replace(/\\s+/g,' ').slice(0,60),e.id,e.getAttribute('aria-pressed')||e.getAttribute('aria-current')||e.getAttribute('aria-selected')]})"""
GO={'home':"",'left':"document.querySelector('#s1')&&0",'courses':"location.hash='courses'",'year':"location.hash='courses';setTimeout(()=>[...document.querySelectorAll('button')].find(x=>x.textContent.trim()=='By year').click(),700)",'library':"location.hash='library'",'schedule':"location.hash='schedule'",'class':"document.querySelector('#now').click()"}
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '1470x840').split('x'));only=sys.argv[2].split(',') if len(sys.argv)>2 else list(GO)
with P() as p:
    b=p.chromium.launch(args=A);dead=[];errs=[];bad=[];n=0
    for name in only:
        c=b.new_context(viewport={'width':W,'height':H},reduced_motion='reduce');c.add_init_script(path='/tmp/mockdb.js');c.add_init_script(HOOK);c.add_init_script("if(window.top===window)sessionStorage.setItem('mockdb',"+json.dumps(json.dumps({'site/home':{'json':live,'by':'x','at':1}}))+")")
        a=c.new_page();a.set_default_timeout(5000);a.on('pageerror',lambda e:errs.append((name,str(e)[:200])));a.on('response',lambda r:bad.append((name,r.status,r.url)) if r.status>=400 and 'favicon' not in r.url else 0);a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.route('**/_blob/**',lambda r:r.fulfill(body='Hello from the lecture',content_type='text/plain'))
        def fresh():
            a.goto('http://localhost:8311/index.html');a.wait_for_timeout(3200)
            if GO[name]: a.evaluate("s=>{(0,eval)(s)}",GO[name]);a.wait_for_timeout(1600)
        fresh();l=a.evaluate(VIS);print(name,len(l),[x[1][:22] for x in l][:60]);a.screenshot(path=f'cr_{name}.png');done=set()
        for q in range(len(l)):
            key=(l[q][1],l[q][2])
            if key in done or q>=70: continue
            done.add(key)
            now=a.evaluate(VIS);m=[x for x in now if (x[1],x[2])==key]
            if not m: fresh();now=a.evaluate(VIS);m=[x for x in now if (x[1],x[2])==key]
            if not m: continue
            a.wait_for_timeout(150);h0=a.evaluate("[window.__n=0,location.href]")[1]
            try: a.evaluate("id=>document.querySelector('[data-cr=\"'+id+'\"]').click()",m[0][0])
            except Exception as e: errs.append((name,key,str(e)[:100]))
            a.wait_for_timeout(500);n+=1;k=a.evaluate("[window.__n,location.href]")
            if k[0]==0 and k[1]==h0: dead.append((name,key,m[0][3]))
            # is there a way out?
            if a.evaluate("dlg.open||!document.querySelector('#shelf').hidden||location.hash.length>1"):
                out=a.evaluate("[...document.querySelectorAll('button,a')].some(e=>/back|close|home/i.test(e.textContent+(e.getAttribute('aria-label')||''))&&e.getBoundingClientRect().width>0)")
                if not out: dead.append((name,key,'NO WAY OUT'))
        c.close()
    print('pressed',n);print('nothing happened:',*dead,sep='\n  ');print('errors:',*errs,sep='\n  ');print('failed requests:',*set(bad),sep='\n  ')
