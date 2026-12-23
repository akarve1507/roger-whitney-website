from playwright.sync_api import sync_playwright as P
import json,sys
src=open('/tmp/reg29.py').read();exec(src[:src.index('with P()')])
TXT="""Why I teach
I like the first week best. Everybody is curious.
And the last week too.

Awards:
• Outstanding faculty award, 2009
• Teaching prize (2015)
1. Service medal
https://www.cs.sdsu.edu/people
Closing line"""
with P() as p:
    b=p.chromium.launch();g=new(b)
    def say(t): g.fill('#fq',t);g.wait_for_timeout(120);return [x.split('\n')[0] for x in g.locator('#menu button').all_inner_texts()]
    for t in ['no class','no class thursday','No class tomorrow','there is no class january 21','no office hours next week','class online 1/26','class cancelled friday','office hours tuesday 3 to 4','my office hours are by appointment','change room to p 150','phone 619 555 0100','a@b.edu','sky nig','add a page Books','new page about hiking','undo','publish','foto','syllabus','ofice','xyzzy','no idea','class','office hours','no class feb 30','change my photo','bigger']: print(f'{t:32}',say(t)[:4])
    say('office hours tuesday 3 to 4');g.keyboard.press('Enter');g.wait_for_timeout(900);ok('hours set',J(g,'draft')['words']['hours']=='Office hours Tuesday 3 to 4',J(g,'draft')['words']);ok('box shown',g.is_visible('#hours') and g.input_value('#hours').endswith('3 to 4'));ok('checkup clear',g.locator('#links i').count()==0)
    g.click('#toast button');g.wait_for_timeout(400);ok('undone',J(g,'draft')['words']['hours']=='Office hours TBD')
    say('no class thursday');g.keyboard.press('ArrowDown');g.keyboard.press('Enter');g.wait_for_timeout(500);fr=[x for x in g.frames if 'home' in x.url][0];ok('notice sent','No class Thursday' in fr.evaluate("__m.notice"),fr.evaluate("__m.notice"));ok('not live',J(g,'home') is None);g.click('#publish');g.wait_for_timeout(300);ok('live after publish',J(g,'home')['notice']['on'])
    g.fill('#n-until','2026-01-02');g.wait_for_timeout(900);ok('finished goes',fr.evaluate("__m.notice")=='');ok('checkup says',g.locator('#links i').inner_text()=='2')
    say('add a page Books');g.keyboard.press('Enter');g.wait_for_timeout(900);ps=J(g,'draft')['pages'];ok('page made',[x['title'] for x in ps.values()]==['Books']);ok('in menu','Books' in g.inner_text('#links .kids'))
    g.click('.ready >> text="Links"');g.wait_for_timeout(300);q=list(J(g,'draft')['pages'].values())[0];ok('ready page',len(q['order'])==2 and q['title']=='Books',q)
    g.click('text="Paste text from Word or email"');g.keyboard.insert_text(TXT);g.click('text="Put it on the page"');g.wait_for_timeout(400);q=list(J(g,'draft')['pages'].values())[0]
    for k in q['order'][2:]: x=q['blocks'][k];print('   ',x['type'],'|',x.get('heading'),'|',repr(x.get('text','')),[(i.get('title') or i.get('label'),i.get('year')) for i in x.get('items',[])])
    g.click('text="Make a copy of this page"');g.wait_for_timeout(400);ok('copied page',len(J(g,'draft')['pages'])==2 and g.inner_text('#pages h1')=='Books copy',g.inner_text('#pages h1'))
    g.locator('#pages .rh').first.click();g.click('text="Make a copy"');g.wait_for_timeout(300);d=J(g,'draft');ok('copied block',len(d['pages'][d['pageOrder'][1]]['order'])==len(q['order'])+1)
    g.keyboard.press('Meta+z');g.wait_for_timeout(300);d=J(g,'draft');ok('keyboard undo',len(d['pages'][d['pageOrder'][1]]['order'])==len(q['order']))
    # photos
    g.click('#links >> text="Photos"');g.set_input_files('#photos input[type=file]',['/tmp/place.jpg','/tmp/place.jpg']);g.wait_for_timeout(2500);ok('two photos',len(J(g,'draft')['photos'])==2);g.click('.wall button >> nth=0');g.locator('.photo1 textarea').fill('Panes over water');g.wait_for_timeout(900);g.select_option('.photo1 select',index=1);g.wait_for_timeout(500);d=J(g,'draft');ok('on page with words',any(x.get('photo',{}).get('alt')=='Panes over water' for x in d['pages'][d['pageOrder'][0]]['blocks'].values()))
    g.click('#links >> text="Photos"');g.click('.wall button >> nth=0');ok('used on','Books' in g.inner_text('.photo1') and g.locator('.photo1 .red').count()==0);g.click('.backb');g.click('.wall button >> nth=1');g.click('text="Delete this photo"');g.click('text="Press again to delete this photo"');g.wait_for_timeout(300);ok('deleted one',len(J(g,'draft')['photos'])==1)
    # every Fix it and every Help button goes somewhere
    g.click('#links >> text="Checkup"');n=g.locator('.cards2 .b').count()
    for i in range(n):
        g.click('#links >> text="Checkup"');t=g.locator('.cards2 b').nth(i).inner_text();g.locator('.cards2 .b').nth(i).click();g.wait_for_timeout(150);print('   fix:',t,'->',g.evaluate("document.body.dataset.screen+' '+(document.activeElement.id||document.activeElement.className||document.activeElement.tagName)"))
    g.click('#links >> text="Help"');n=g.locator('.tasks button').count()
    for i in range(n):
        g.click('#links >> text="Help"');t=g.locator('.tasks button').nth(i).inner_text();g.locator('.tasks button').nth(i).click();g.wait_for_timeout(150);print('   help:',t,'->',g.evaluate("document.body.dataset.screen+' '+(document.querySelector('.one #pt2')||{textContent:''}).textContent+' ['+(document.activeElement.id||document.activeElement.className||document.activeElement.tagName)+']'"))
    # next goes through everything
    g.click('#links >> text="Home page"');g.click('#s-notice summary');l=[]
    while g.is_visible('#nextpart'): l.append(g.inner_text('#pt2'));g.click('#nextpart')
    print('   ',l,g.inner_text('#pt2'));g.click('#back');g.wait_for_timeout(200);print('   back focus',g.evaluate("document.activeElement.parentNode.id"))
    g.click('#biggerview');ok('bigger',not g.is_visible('#panel'));g.click('#biggerview');ok('smaller',g.is_visible('#panel'))
    w=new(b,390,844);w.click('#menub');w.click('#links >> text="Help"');ok('phone menu closes',not w.is_visible('#side') and w.is_visible('#help'))
