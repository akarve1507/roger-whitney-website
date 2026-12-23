src=open('/tmp/reg29.py').read();exec(src[:src.index('with P()')])
with P() as p:
    b=p.chromium.launch();g=new(b);H=lambda:(g.click('#links >> text="History and undo"'),g.locator('.log').all_inner_texts())[1]
    g.click('#links >> text="Look and feel"');g.click('#s-film summary')
    for n in(1,2,3,4,8): g.click(f'#film button >> nth={n}');g.wait_for_timeout(120)
    g.wait_for_timeout(900);l=H();ok('five tries, one change',len(l)==1,l);print('   ',l[0].replace('\n',' | '),g.inner_text('#state'))
    g.click('#undo');g.wait_for_timeout(300);ok('undo goes to the start',J(g,'draft')['film']==0)
    g.click('#undo') if g.is_enabled('#undo') else None
    g=new(b);g.click('#links >> text="Look and feel"');g.click('#s-film summary');g.click('#film button >> nth=2');g.wait_for_timeout(900);g.click('#back');g.click('#s-sky summary');g.click('#sky button >> nth=4');g.wait_for_timeout(900);g.click('#back');g.click('#s-film summary');g.click('#film button >> nth=5');g.wait_for_timeout(900);l=H();ok('two things, two changes',len(l)==2,l)
    g.click('#links >> text="Look and feel"');g.click('#s-film summary');g.click('#film button >> nth=0');g.wait_for_timeout(900);l=H();ok('back to the first, nothing left',len(l)==1 and 'Sky' in l[0],l);g.click('#publish');g.wait_for_timeout(300);g.click('#links >> text="Look and feel"');g.click('#s-sky summary');g.click('#sky button >> nth=1');g.wait_for_timeout(900);ok('after publish a new one',len(H())==2);g.reload();g.wait_for_timeout(900);ok('reload same',len(H())==2)
    # what she already has saved: one line for every press
    import json as K
    c=b.new_context();c.add_init_script(path='/tmp/mockdb.js');db={'site/draft':{'json':K.dumps({'film':4}),'by':'x','at':9},'site/home':{'json':K.dumps({}),'by':'x','at':1}}
    for n in range(4): db[f'site/log/entries/e{n}']={'at':10+n,'what':'Opening film','state':'draft','was':'','json':K.dumps([{'p':['film'],'had':True,'x':n,'has':True,'y':n+1}])}
    c.add_init_script("if(window.top===window&&!sessionStorage.getItem('mockdb'))sessionStorage.setItem('mockdb',"+K.dumps(K.dumps(db))+")");g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://localhost:8310/index.html');g.wait_for_timeout(1500);l=H();ok('old presses become one',len(l)==1 and 'Walk' in l[0] and 'Light' in l[0],l);g.wait_for_timeout(500);g.reload();g.wait_for_timeout(1500);ok('and stay one',len(H())==1)
    # arrows
    ok('open',g.is_visible('.kids >> text="Course files"'));g.click('.fold >> nth=0');g.wait_for_timeout(80);ok('closed',g.locator('.kids').count()==0);g.reload();g.wait_for_timeout(1000);ok('stays closed',g.locator('.kids').count()==0);g.click('.fold >> nth=1');g.wait_for_timeout(80);ok('focus stays on the arrow',g.evaluate("document.activeElement.className")=='fold');ok('life open, no move',g.locator('.kids').count()==1 and g.evaluate("document.body.dataset.screen")=='start');g.click('.kids >> text="Add a page"');g.keyboard.type('Walks');g.wait_for_timeout(800);ok('page in life',list(J(g,'draft')['pages'].values())[0]['site']=='life');g.click('.fold >> nth=0');g.wait_for_timeout(80);ok('both open',g.locator('.kids').count()==2);g.screenshot(path='/tmp/n1.png');g.click('.web >> nth=0');g.wait_for_timeout(300);ok('name goes there',g.is_visible('#homepage'))
    g.click('#s-photo summary');g.screenshot(path='/tmp/n2.png');print('   ',g.inner_text('#pt2'),g.is_visible('#slot'))
