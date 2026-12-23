from playwright.sync_api import sync_playwright as P
import re
src=open('/tmp/adw.py').read()
JS="""()=>{const o=[];document.querySelectorAll('button,a[href],input,select,textarea,summary,label.s,[role=button],[role=slider]').forEach(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(!r.width||c.visibility=='hidden'||r.bottom<0)return;if(r.height<44||r.width<36){let q=e.closest('label');if(q){const s=q.getBoundingClientRect();if(s.height>=44)return}o.push((e.id||e.className||e.tagName)+' '+(e.textContent||e.type||'').trim().slice(0,22)+' '+Math.round(r.width)+'x'+Math.round(r.height))}});return [...new Set(o)]}"""
SC="""()=>[...document.querySelectorAll('*')].filter(e=>{const c=getComputedStyle(e);return /auto|scroll/.test(c.overflowY)&&e.scrollHeight>e.clientHeight+4&&e.clientHeight>40}).map(e=>(e.id||e.className||e.tagName)+' '+e.clientHeight+'/'+e.scrollHeight+' '+getComputedStyle(e).scrollbarWidth)"""
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':1470,'height':840});c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8310/index.html');a.wait_for_timeout(4000)
    print('START',a.evaluate(JS),a.evaluate(SC))
    n=a.evaluate("document.querySelectorAll('#links button').length");seen=set()
    names=a.evaluate("[...document.querySelectorAll('#links .fold')].map(e=>e.getAttribute('aria-expanded'))");print(names)
    a.evaluate("document.querySelectorAll('#links .fold[aria-expanded=false]').forEach(e=>e.click())");a.wait_for_timeout(300)
    for t in a.evaluate("[...document.querySelectorAll('#links button')].filter(e=>!e.matches('.fold')&&e.offsetHeight).map(e=>e.textContent)"):
        try:
            a.evaluate("t=>[...document.querySelectorAll('#links button')].find(e=>e.textContent==t).click()",t);a.wait_for_timeout(450)
            r=[x for x in a.evaluate(JS) if x not in seen];seen|=set(r);print(t,'| small:',r,'| scroll:',a.evaluate(SC))
        except Exception as e: print(t,'fail',str(e)[:80])
    a.screenshot(path='/tmp/q.png')
