import sys,json,os;sys.path.insert(0,'/tmp')
from folds import F
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
sky=int(sys.argv[1]);out=sys.argv[2];only=sys.argv[3].split(',') if len(sys.argv)>3 else None;os.makedirs(out,exist_ok=True)
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for id,n,w,h,f in F:
        if only and id not in only: continue
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True);g=c.new_page();g.set_default_timeout(170000);g.on('pageerror',lambda e:print('ERR',id,e))
        g.goto('http://localhost:8310/home.html');g.wait_for_timeout(500);g.evaluate("f=>{World.paused=true;window.postMessage({fold:f},'*')}",f);g.wait_for_timeout(200);g.evaluate("World.step(24,3)")
        if sky>1: g.evaluate(f"document.querySelector('#skies button:nth-child({sky})').click();World.step(9,3)")
        g.wait_for_timeout(300);r=g.evaluate("()=>{const r=document.querySelector('#ruler').getBoundingClientRect();return [r.left,r.top,r.width,r.height]}")
        g.evaluate("([x,y])=>{const r=document.querySelector('#ruler');for(const t of ['pointerdown','pointerup']) try{r.dispatchEvent(new PointerEvent(t,{clientX:x,clientY:y,pointerId:1,bubbles:true}))}catch(e){}}",[r[0]+r[2]*(15.5/31),r[1]+r[3]/2]);g.evaluate("World.step(3,4)")
        g.evaluate("document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})");g.wait_for_timeout(100);g.screenshot(path=f'{out}/{id}.png')
        m=g.evaluate("()=>{const q=s=>{const b=document.querySelector(s).getBoundingClientRect();return[b.left,b.top,b.right,b.bottom].map(Math.round)};const f=World.frame();return{box:q('.box'),dt:q('#dt'),dc:q('#dc'),ruler:q('#ruler'),ball:q('#ball'),photo:[f.left,f.bottom-14*f.unit,f.left+f.width,f.bottom].map(Math.round),cls:document.body.className,y:document.querySelector('#dy').textContent}}");print(id,w,h,f,m,flush=True);c.close()
