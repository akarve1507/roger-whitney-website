from playwright.sync_api import sync_playwright as P
I="COURSES.findIndex(c=>c[0]==2019&&c[1]=='f'&&c[2]=='CS 635')"
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h,t in((1470,840,0),(621,1021,0),(390,844,1)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=bool(t));g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(800)
        O=lambda:g.evaluate("dlg.open");nm=lambda:g.evaluate("getComputedStyle(document.querySelector('#home .box')).visibility")
        for way in(0,1):
            g.click(f'#ways button:not(#tofiles) >> nth={way}');g.evaluate(f"__open({I});World.step(2,12)");g.wait_for_timeout(600)
            f=g.evaluate("(()=>{const r=World.frame();return [r.left,r.width,r.bottom]})()");r=g.evaluate("(()=>{const r=dlg.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
            res=[]
            def hit(n,x,y):
                g.evaluate(f"dlg.open||__open({I})");g.wait_for_timeout(150);(g.touchscreen.tap if t else g.mouse.click)(x,y);g.wait_for_timeout(350);res.append((n,'open' if O() else 'closed',nm()))
            if way==0: hit('photo tile',f[0]+f[1]*.5,f[2]-f[1]*.6)
            hit('in the course',r[0]+30,min(r[3]-90,r[1]+150))
            hit('caption' if way==0 else 'sheet bottom',f[0]+f[1]*.5,(f[2]+15) if way==0 else r[3]-8)
            if w>1000: hit('right of photo',w-25,h*.4);hit('water',f[0]+f[1]*.8,h-20)
            else: hit('beside photo',8 if way==0 else 4,120 if way==0 else h*.62)
            print(w,way,res)
        g.close()
