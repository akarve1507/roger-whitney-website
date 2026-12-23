from playwright.sync_api import sync_playwright as P
from PIL import Image
CK="""()=>{const d=dlg.getBoundingClientRect(),B=e=>{const r=e.getBoundingClientRect();return r},bad=[];for(const e of document.querySelectorAll('#cd>*')){const r=B(e);if(!r.height||e.id=='files')continue;for(const q of [e]){if(r.bottom>d.bottom+1||r.top<d.top-1)bad.push((e.id||e.className||'head')+' '+Math.round(r.bottom-d.bottom))}}
const k=kinds.offsetHeight?B(kinds):null,f=B(files),s=step.offsetHeight?B(step):null;if(k&&f.height>2&&k.bottom>f.top+1)bad.push('buttons over list');if(s&&f.bottom>s.top+1)bad.push('list over arrows');if(!dlg.classList.contains('shut')&&files.children.length&&files.clientHeight<90)bad.push('list '+files.clientHeight);if(files.scrollWidth>files.clientWidth+1)bad.push('wide');if(step.offsetHeight&&step.scrollWidth>step.clientWidth+1)bad.push('step wide');return bad}"""
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(2000,1800));z=0
    for w,h in((1470,840),(1280,640),(1920,1000),(621,1021),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(600)
        for way in range(5):
            g.click(f'#ways button:not(#tofiles) >> nth={way}');g.wait_for_timeout(700);bad=[]
            for i in ([0,7,22,41,48,52,60,77,97] if w!=1470 else range(0,98,3)):
                pass
                g.evaluate(f"__open({i})");g.wait_for_timeout(12)
                x=g.evaluate(CK)
                if x: bad.append((i,x))
            i=g.evaluate("COURSES.findIndex(c=>c[2]=='CS 520')");g.evaluate(f"__open({i})");g.wait_for_timeout(500);y0=g.evaluate("kinds.getBoundingClientRect().top");n=g.evaluate("files.scrollTop")
            pic=lambda x,y:(g.screenshot(path='q.png'),S.paste(Image.open('q.png').convert('RGB').resize((660,377)),(x,y)))
            if w==1470 and way in(1,3,0): k=(1,3,0).index(way);pic(k*670,0)
            if g.locator('#go2').is_visible(): g.click('#go2');g.wait_for_timeout(700);n=g.evaluate("files.scrollTop")
            g.click('.drop[aria-expanded=true]');g.wait_for_timeout(700);y1=g.evaluate("kinds.getBoundingClientRect().top");c=g.evaluate(CK);H=g.evaluate("Math.round(dlg.getBoundingClientRect().height)")
            if w==1470 and way in(1,3,0): pic(k*670,390)
            if w==621 and way in(0,1): g.screenshot(path='q.png');S.paste(Image.open('q.png').convert('RGB').resize((400,658)),(way*410,790))
            g.click('.drop >> nth=1');g.wait_for_timeout(600);y2=g.evaluate("kinds.getBoundingClientRect().top")
            if w==1470 and way==1: pic(1340,790)
            print(w,way+1,'bad',bad[:4],len(bad),'| arrow moved list',round(n),'| buttons moved',round(y1-y0),round(y2-y0),'| closed h',H,c)
        g.close()
    S.save('box.jpg',quality=88)
