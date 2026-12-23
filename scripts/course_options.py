from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
base="dialog::backdrop{background:#0000!important}dialog[open]{animation:none!important}"
A=base+"""#dlg{position:fixed;margin:0;left:var(--pl);top:calc(var(--pt) - var(--pw)*1.25);width:var(--pw);height:calc(var(--pw)*1.25 + var(--ph));border-radius:0;background:linear-gradient(#F7F6F2F2,#F7F6F2F7);box-shadow:inset 0 0 0 1px #fff}
#dlg::before{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(90deg,#9fb4b03d 0 1px,#0000 1px calc(100%/7)),repeating-linear-gradient(0deg,#9fb4b03d 0 1px,#0000 1px calc(100%/15))}
#cd{padding:20px 26px;gap:14px}#cd h2{font-size:31px;line-height:1.12}#files a{min-height:42px;padding:9px 0}"""
B=base+"""#home .box{visibility:hidden}#dlg{position:fixed;margin:0;left:calc(var(--off) + max(20px,58px*var(--k)));top:40px;width:calc(var(--pl) - var(--off) - max(20px,58px*var(--k)) - 70px);height:calc(100vh - 80px);background:none}#cd{padding:0;gap:16px}#cd h2{font-size:46px;line-height:1.05}#cd .k button:not([aria-pressed=true]){background:#ffffff66}#files a{border-color:#0E202733}#files span,#cd dt,#cd .m{color:#22343B}"""
C=base+"""#stage canvas{filter:blur(7px) brightness(1.06)}#home .box,#say,#again{visibility:hidden}#dlg{position:fixed;inset:0;margin:0;width:100vw;height:100vh;background:#F3F1EA8c}#cd{max-width:1240px;margin:auto;padding:46px 40px;grid-template-columns:minmax(0,5fr) minmax(0,6fr);grid-template-rows:auto minmax(0,1fr) auto;column-gap:90px}#cd .x{grid-column:1/-1}#cd h2{font-size:64px;line-height:1.04}#cd>div:nth-child(2){grid-column:1}#files{grid-column:2;grid-row:2/4}#cd dl{margin-top:26px;font-size:19px}#files a{border-color:#0E202733;font-size:18px;min-height:52px;padding:13px 0}#files span,#cd dt,#cd .m{color:#22343B}"""
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);S=Image.new('RGB',(1470,3*(840+56)+0),'#ffffff')
    for i,(css,t) in enumerate([(A,'1  In the glass: the photo turns over and becomes the course'),(B,'2  Beside him: his photo stays, the words on the left change'),(C,'3  A whole page: large, calm, with room for everything')]):
        g=b.new_page(viewport={'width':1470,'height':840});g.goto('http://localhost:8311/index.html');g.wait_for_timeout(2500);g.evaluate("World.paused=true;World.step(12,30)");g.wait_for_timeout(1500);g.click('#now');g.add_style_tag(content=css);g.wait_for_timeout(900);g.mouse.move(5,5);g.screenshot(path=f'op{i}.png');g.close()
        S.paste(Image.open(f'op{i}.png').convert('RGB'),(0,i*896+56));ImageDraw.Draw(S).text((16,i*896+16),t,font=F,fill='#0E2027')
    S.save('/tmp/course-display-options.png')
