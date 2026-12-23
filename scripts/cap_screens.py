import sys;sys.path.insert(0,'/tmp')
from sizes import S
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
import os
faceN=int(os.environ.get('FACE','0'))
sky=int(sys.argv[2]) if len(sys.argv)>2 else 1;only=sys.argv[3].split(',') if len(sys.argv)>3 else None;os.makedirs('/tmp/shots',exist_ok=True)
JS="""()=>{const r=q=>{const e=document.querySelector(q);if(!e)return null;const b=e.getBoundingClientRect();return[Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};const f=World.frame();return{box:r('#home .box'),say:r('#say'),ball:r('#ball'),f:[Math.round(f.left),Math.round(f.bottom-14*f.unit),Math.round(f.left+f.width),Math.round(f.bottom)],h1:getComputedStyle(document.querySelector('h1')).fontSize,scroll:[document.querySelector('#home').scrollHeight,innerHeight]}}"""
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for id,n,w,h,k in S:
        if only and id not in only: continue
        c=b.new_context(viewport={'width':w,'height':h},has_touch=k!='c',is_mobile=k!='c');g=c.new_page();g.set_default_timeout(170000);g.on('pageerror',lambda e:print('ERR',id,e))
        g.goto('http://localhost:8310/'+sys.argv[1]);g.wait_for_timeout(500);g.evaluate(f"document.querySelectorAll('#faces button')[{faceN}].click()");g.wait_for_timeout(300);g.evaluate("World.paused=true;World.step(24,3)")
        if sky>1: g.evaluate(f"document.querySelector('#skies button:nth-child({sky})').click();World.step(9,3)")
        g.wait_for_timeout(300);g.evaluate("document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})");g.wait_for_timeout(100);g.screenshot(path=f'/tmp/shots/{id}.png');m=g.evaluate(JS);bx,f=m['box'],m['f'];bad=[]
        if bx[3]>h-4: bad.append('words below screen %d'%(bx[3]-h))
        if bx[0]<8 or bx[2]>w-8: bad.append('words side')
        if f[1]<4: bad.append('photo top %d'%f[1])
        if f[2]>w-4 or f[0]<4: bad.append('photo side')
        if bx[2]>f[0] and bx[0]<f[2] and bx[1]<m['say'][3] and bx[3]>f[1]: bad.append('overlap')
        if m['ball'][3]>h: bad.append('ball off')
        print(id,w,h,'words',bx,'photo',f,'strip',m['say'],m['h1'],bad or 'ok',flush=True);c.close()
rows=[];x=y=0;H=300;o=Image.new('RGB',(1900,3000),(20,20,20));d=ImageDraw.Draw(o)
for id,n,w,h,k in S:
    if only and id not in only: continue
    i=Image.open(f'/tmp/shots/{id}.png').convert('RGB');W=int(H*w/h)
    if x+W>1900: x=0;y+=H+26
    o.paste(i.resize((W,H),Image.LANCZOS),(x,y+16));d.text((x+2,y+2),f'{id} {w}x{h}',fill=(255,255,255));x+=W+10
o.crop((0,0,1900,y+H+26)).save('/tmp/e.jpg',quality=90)
