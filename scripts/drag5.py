from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':900,'height':520});g.set_default_timeout(60000);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8310/home.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(16,4)")
    st=lambda:g.evaluate("[World.parked,World.info().locked,document.querySelector('#say').textContent.slice(0,26),getComputedStyle(document.querySelector('#home')).getPropertyValue('--lean')+' '+getComputedStyle(document.querySelector('#home')).getPropertyValue('--rise')]")
    q=g.locator('#ball').bounding_box();cx,cy=q['x']+q['width']/2,q['y']+q['height']/2
    def drag(x0,y0,x1,y1):
        g.mouse.move(x0,y0);g.mouse.down()
        for i in range(1,6): g.mouse.move(x0+(x1-x0)*i/5,y0+(y1-y0)*i/5);g.evaluate("World.step(.1,20)")
        g.mouse.up();g.evaluate("World.step(6,12)")
    for n,d in (('up',(0,-110)),('down',(0,110)),('left',(-110,0)),('right',(110,0)),('half',(45,0))): drag(cx,cy,cx+d[0],cy+d[1]);print('ball',n,st())
    drag(cx,cy,cx,cy-110);drag(cx,cy,cx,cy+95);print('up then pulled back',st())
    drag(450,250,250,250);print('scene drag left',st());drag(250,250,450,250);print('scene back',st());drag(400,120,400,330);print('scene drag down',st());g.keyboard.press('ArrowDown');g.evaluate("World.step(6,12)");print('key back',st())
    g.keyboard.press('ArrowRight');g.evaluate("World.step(6,12)");print('key right',st());g.keyboard.press('ArrowUp');g.evaluate("World.step(6,12)");print('key up',st());g.mouse.click(cx,cy);g.evaluate("World.step(6,12)");print('press returns',st())
    g.mouse.click(cx,cy);o=[]
    for i in range(6): g.evaluate("World.step(4.4,12)");o.append(st()[0])
    print('tour',o,st());g.mouse.move(700,200);g.wait_for_timeout(100);print('point',g.inner_text('#say'));g.evaluate("document.querySelectorAll('#films button')[1].click();World.step(14,10)");print('film',st())
