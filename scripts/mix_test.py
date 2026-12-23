src=open('/tmp/reg29.py').read();exec(src[:src.index('with P()')])
with P() as p:
    b=p.chromium.launch();g=new(b);M=lambda:[x for x in g.frames if 'home' in x.url][0].evaluate("({sky:__m.sky,film:__m.film,light:__m.light,water:__m.water,turn:__m.turn,play:__m.play})")
    D=lambda:(g.wait_for_timeout(900),J(g,'draft'))[1]
    g.click('#links >> text="Look and feel"');g.click('#s-mix summary');g.click('#mix .sw input');d=D();ok('on',d['mix']['on']);a=M();print('   now',g.inner_text('.nowis').replace('\n',' | '),a)
    g.click('text="Every 2 hours"');print('   ',g.inner_text('.nowis').replace('\n',' | '));ok('2h',D()['mix']['every']=='hours');ok('focus kept',g.evaluate("document.activeElement.textContent")=='Every 2 hours')
    for t in('Every day','Every 7 days','Every month','Every visit'): g.click(f'text="{t}"');print('   ',g.inner_text('.nowis').replace('\n',' | '))
    g.click('text="Every day"');g.wait_for_timeout(200);a=M();g.click('text="See the next one"');g.wait_for_timeout(200);c=M();ok('next differs in all',all(a[k]!=c[k] for k in('sky','film','light','water')),(a,c));g.click('text="Back to now"');g.wait_for_timeout(200);ok('back',M()['sky']==a['sky'])
    g.click('#mix label:has-text("Sky") input');g.wait_for_timeout(200);ok('sky held',M()['sky']==0);g.screenshot(path='/tmp/mx1.png')
    g.click('#back');print('   ',[x.replace('\n',': ') for x in g.locator('#homepage .l summary').all_inner_texts()])
    g.click('#s-film summary');g.click('#film button >> nth=6');g.wait_for_timeout(300);ok('hand pick holds',M()['film']==6 and not D()['mix']['parts']['film']);print('   ',g.inner_text('#toast'))
    g.click('#back');g.click('#s-mix summary');g.click('text="My combinations"');ok('one from now',len(D()['mix']['items'])==1);g.click('text="Add a combination"');g.select_option('#mix fieldset >> nth=1 >> select >> nth=0',label='Night');g.wait_for_timeout(200);ok('second',D()['mix']['items'][1]['sky']==4);g.click('text="Later"');ok('order',D()['mix']['items'][0]['sky']==4);g.screenshot(path='/tmp/mx2.png')
    g.locator('text="Remove"').first.click();ok('removed',len(D()['mix']['items'])==1);g.click('#toast button');ok('undo remove',len(D()['mix']['items'])==2)
    g.click('#publish');g.wait_for_timeout(500);ok('live',J(g,'home')['mix']['on'])
    for t in ['shuffle','shuffle every week','every 2 hours','change sky every month','shuffle every visit']: g.fill('#fq',t);print('   ',t,'->',g.locator('#menu button').first.inner_text().split('\n')[0])
    g.fill('#fq','change sky every month');g.keyboard.press('Enter');d=D()['mix'];ok('typed',d['every']=='month' and d['parts']['sky'] and not d['parts']['film'],d)
    g.click('#links >> text="History and undo"');print('   ',g.locator('.log').first.inner_text().replace('\n',' | ')[:200]);g.click('#undo');g.wait_for_timeout(400);ok('undone',J(g,'draft')['mix']['every']=='day')
    # an older saved website, before all this
    c=b.new_context();c.add_init_script(path='/tmp/mockdb.js');c.add_init_script("if(window.top===window)sessionStorage.setItem('mockdb',sessionStorage.getItem('mockdb')||JSON.stringify({'site/home':{json:JSON.stringify({sky:3}),by:'x',at:1}}))");h=c.new_page();h.on('pageerror',lambda e:print('ERR',e));h.route('**/fonts.googleapis.com/**',lambda r:r.abort());h.goto('http://localhost:8310/index.html');h.wait_for_timeout(1200);h.click('#links >> text="Look and feel"');ok('older work opens','Mountains' in h.inner_text('#s-sky summary') and 'Off' in h.inner_text('#s-mix summary'))

    g=new(b);g.click('#links >> text="Look and feel"');g.click('#s-film summary');F=lambda q:[x for x in g.frames if 'home' in x.url][0].evaluate('__m.'+q)
    g.wait_for_timeout(1500);ok('starts right',F('again')==True and F('loop')==0);g.click('#f-loop >> text="Every 30 seconds"');g.click('#f-again');g.wait_for_timeout(900);ok('loop and button',F('again')==False and F('loop')==30);g.screenshot(path='/tmp/n3.png');g.click('#links >> text="History and undo"');print('   ',g.locator('.log').count(),g.locator('.log').first.inner_text().replace('\n',' | '))
