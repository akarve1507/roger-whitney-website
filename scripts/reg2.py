from playwright.sync_api import sync_playwright as P
import json,importlib.util
STUB="<!doctype html><body><script>onmessage=(e)=>{(window.__m=window.__m||{});for(const k in e.data)window.__m[k]=e.data[k]};parent.postMessage({home:'ready'},'*')</script>"
J=lambda g,k:json.loads((g.evaluate("k=>(__db()['site/'+k]||{}).json||'null'",k)));ok=lambda n,v,x='':print('ok  ' if v else 'FAIL',n,x if not v else '')
A=lambda g:g.evaluate("document.activeElement.tagName")
def new(b,w=1470,h=840):
    c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(path='/tmp/mockdb.js');g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:print('   ERR',e));g.route('**/home.html',lambda r:r.fulfill(body=STUB,content_type='text/html'));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.route('**/_blob/*',lambda r:r.fulfill(path='/tmp/place.jpg'));g.goto('http://localhost:8310/index.html');g.wait_for_timeout(700);return g
other=lambda g,d:g.evaluate("j=>__other('site/draft',{json:j,by:'x',at:Date.now()})",json.dumps(d))
with P() as p:
    b=p.chromium.launch();g=new(b);g.click('#links .new');g.keyboard.type('One ');g.wait_for_timeout(900);ok('8 menu follows typing','One' in g.inner_text('#links'));d=J(g,'draft');d['words']['office']='X';other(g,d);g.wait_for_timeout(500);g.keyboard.type('ABCD');g.wait_for_timeout(1000);ok('1 typing kept with other window',list(J(g,'draft')['pages'].values())[0]['title']=='One ABCD' and J(g,'draft')['words']['office']=='X',list(J(g,'draft')['pages'].values()))
    d=J(g,'draft');d['pages']={};d['pageOrder']=[];other(g,d);g.wait_for_timeout(600);ok('1 deleted page closes',g.locator('[data-k=p-title]').count()==0)
    # focus after menu actions
    for sel in ('#links >> text="Home page"','#links >> text="Course files"'): g.click(sel);ok('10 focus '+sel,A(g)!='BODY',A(g))
    g.click('#links .web >> nth=1');g.wait_for_timeout(1500);ok('10 focus site',A(g)!='BODY');ok('life cover',g.is_visible('#cover') and 'Life' in g.inner_text('#cover'));g.click('#cover button');g.keyboard.type('Trips');g.wait_for_timeout(900);ok('page belongs to life',list(J(g,'draft')['pages'].values())[-1]['site']=='life');ok('cover gone',not g.is_visible('#cover'))
    g.click('#links >> text="All pages"');g.fill('text=Name of this website >> xpath=.. >> input' if 0 else '#pages label:has-text("Name of this website") input','A very long name for a website that never seems to end at all');g.wait_for_timeout(300);ok('9 long name fits',g.evaluate("document.querySelector('#links').scrollWidth<=document.querySelector('#links').clientWidth+1"));g.fill('#pages label:has-text("Name of this website") input','');ok('9 empty name','Website' in g.inner_text('#links'))
    # larger text menus
    g.click('#larger');g.wait_for_timeout(300);g.fill('#fq','photo');g.wait_for_timeout(400);q=g.locator('#menu').bounding_box();ok('4 menu on screen',q['x']>=0 and q['x']+q['width']<=1471 and q['y']+q['height']<=841,q);g.keyboard.press('Escape');ok('escape returns',g.evaluate("document.activeElement.id")=='fq')
    # pictures
    g=new(b);g.click('#links >> text="Home page"');g.click('#s-photo summary');g.click('#slot button >> nth=1');g.set_input_files('#file','/tmp/place.jpg');ok('3 locked while opening',g.is_disabled('#slot button >> nth=2'));g.wait_for_function("!document.querySelector('#slot button').disabled",timeout=60000);g.click('#whole') if g.is_visible('#whole') else None;g.click('#slot button >> nth=2');g.wait_for_function("!document.querySelector('#slot button').disabled",timeout=60000);g.wait_for_timeout(1500);s=J(g,'draft')['sides'];ok('3 kept in Left',bool(s['left']['portrait']) and not s['right']['portrait'],s)
    # history words and log out
    g.click('#out');g.wait_for_timeout(1500);ok('door',g.is_visible('#login') and g.evaluate("document.querySelector('#top').inert"));g.reload();g.wait_for_timeout(900);ok('door after reload',g.is_visible('#login'));g.click('#login');g.wait_for_timeout(300);ok('in',not g.is_visible('#door') and A(g)=='H1')
    for w,h in ((390,844),(820,1180),(1280,640),(1920,1000)):
        g=new(b,w,h);x=g.evaluate("document.documentElement.scrollWidth-innerWidth");g.click('.site >> nth=0');g.wait_for_timeout(1300);y=g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('#panel').getBoundingClientRect().height,document.querySelector('#shell').getBoundingClientRect().width]");ok(f'size {w}x{h}',x<=0 and y[0]<=0 and y[1]>150 and y[2]>150,(x,y));g.screenshot(path=f'/tmp/sz-{w}.png')
