from playwright.sync_api import sync_playwright as P
import json
def ok(n,v,x=''): print('ok  ' if v else 'FAIL',n,x if not v else '')
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
with P() as p:
    b=p.chromium.launch(args=A);c=b.new_context(viewport={'width':1470,'height':840},accept_downloads=True);c.add_init_script(path='/tmp/mockdb.js');a=c.new_page();a.set_default_timeout(9000);a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    a.goto('http://localhost:8310/index.html?tour=1');a.wait_for_timeout(4500);ok('tour opens',a.locator('#tour').count()==1)
    for i in range(4): a.screenshot(path=f'sm_t{i}.png');a.click('#tour-n');a.wait_for_timeout(500)
    ok('tour gone',a.locator('#tour').count()==0);a.screenshot(path='sm_start.png')
    a.goto('http://localhost:8310/index.html');a.wait_for_timeout(3500);ok('tour once',a.locator('#tour').count()==0)
    f=next(x for x in a.frames if 'home.html' in x.url);J=lambda k:json.loads(a.evaluate("k=>(__db()['site/'+k]||{}).json||'null'",k))
    up=lambda n:a.set_input_files('#files input[type=file] >> nth=0',{'name':n,'mimeType':'text/plain','buffer':b'hello lecture'})
    a.click('#links >> text="Course files"');a.wait_for_timeout(900);up('Week 1.txt');a.wait_for_timeout(900);a.screenshot(path='sm_f0.png')
    # older class from the archive
    a.select_option('#files select >> nth=0','+');a.wait_for_timeout(300);a.fill('#ncls','cs696');a.select_option('#files select >> nth=1','Spring 2019');a.screenshot(path='sm_f1.png');a.click('text="Open this class"');a.wait_for_timeout(600);print(a.input_value('#files select >> nth=0'))
    up('Extra notes.txt');a.wait_for_timeout(1500);a.screenshot(path='sm_f2.png');ok('preview shows archive class with his file',f.evaluate("dlg.open&&document.querySelector('#files').textContent.includes('Extra notes')"),f.evaluate("[dlg.open,document.querySelector('#ct').textContent,document.querySelector('#files').textContent.slice(0,200)]"))
    # a new older class
    a.select_option('#files select >> nth=0','+');a.fill('#ncls','CS 696');a.select_option('#files select >> nth=1','Fall 2026');a.click('text="Open this class"');a.wait_for_timeout(300);ok('asks the name',a.locator('#files .warn').count()==1,a.inner_text('#files'));a.fill('#ncls','CS 696 Agents and Tools');a.click('text="Open this class"');a.wait_for_timeout(600);up('Agents intro.txt');a.wait_for_timeout(1500);a.screenshot(path='sm_f3.png');ok('preview new older class',f.evaluate("dlg.open&&document.querySelector('#ct').textContent=='Agents and Tools'&&document.querySelector('#files').textContent.includes('Agents intro')"),f.evaluate("[dlg.open,document.querySelector('#ct').textContent,document.querySelector('#files').textContent.slice(0,200)]"))
    # new semester
    a.click('#links >> text="Courses page"');a.wait_for_timeout(1200);a.screenshot(path='sm_c.png');a.click('#cpage >> text="Start a new semester"');a.wait_for_timeout(400);a.screenshot(path='sm_s0.png');a.click('text="Start the new semester"');a.wait_for_timeout(200);ok('needs a course',a.locator('#sem .warn[role=alert]').count()==1)
    a.fill('#x-name','cs 635 Advanced Object-Oriented Design');a.fill('#x-when','Monday, 7 pm');a.fill('#x-where','GMCS 333');a.click('text="Start the new semester"');a.wait_for_timeout(1500);a.screenshot(path='sm_s1.png')
    d=J('draft');ok('moved',d['course']['name'].startswith('CS 635 Adv') and d['course']['term']=='Fall 2027' and any(x['name'].startswith('CS 668') for x in d['past'].values()),[d['course'],d['past']]);ok('home shows it',f.evaluate("document.querySelector('#now').textContent.includes('635')"),f.evaluate("document.querySelector('#now').textContent"))
    a.click('#publish');a.wait_for_timeout(900);h=J('home');open('/tmp/sm_live.json','w').write(json.dumps(h));ok('published',h and 'past' in h)
    pass
    # copy
    a.click('#links >> text="History and undo"');a.wait_for_timeout(400)
    print(a.inner_text('.logs')[:500].replace('\n',' | '))
    with a.expect_download() as dl: a.click('#copy9')
    dl.value.save_as('/tmp/sm_copy.json');print(dl.value.suggested_filename);a.wait_for_timeout(300);a.screenshot(path='sm_h.png');before=json.dumps(J('draft'),sort_keys=True)
    a.click('#links >> text="Home page"');a.wait_for_timeout(300);a.click('#s-name summary');a.fill('#name','Somebody');a.wait_for_timeout(1200);ok('changed',J('draft')['words']['name']=='Somebody')
    a.click('#links >> text="History and undo"');a.set_input_files('#history input[type=file]','/tmp/sm_copy.json');a.wait_for_timeout(1300);ok('copy back',json.dumps(J('draft'),sort_keys=True)==before);a.set_input_files('#history input[type=file]',{'name':'x.json','mimeType':'application/json','buffer':b'{"a":1}'});a.wait_for_timeout(300);ok('refuses other files','not a copy' in a.inner_text('#copysay'))
    a.click('#undo');a.wait_for_timeout(900);ok('undo of put back',J('draft')['words']['name']=='Somebody');a.click('#undo');a.wait_for_timeout(900)
    # no class
    a.click('#links >> text="Start"');a.click('#start >> text="New semester"');a.wait_for_timeout(300);a.click('text="No class"');a.wait_for_timeout(300);a.screenshot(path='sm_s2.png');a.click('text="Finish this semester"');a.wait_for_timeout(1200);ok('no class',f.evaluate("getComputedStyle(document.querySelector('#now')).display=='none'"));a.screenshot(path='sm_s3.png');a.click('#links >> text="Course files"');a.wait_for_timeout(500);a.screenshot(path='sm_f4.png');a.click('#links >> text="Start"');a.wait_for_timeout(500);a.screenshot(path='sm_st2.png')
