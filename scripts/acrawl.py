"""Press every button on every screen of the admin"""
src=open('/tmp/crawl.py').read();exec(open('/tmp/sm.py').read().split('with P() as p:')[0])
import sys,re
HOOK=re.search(r'HOOK="""(.*?)"""',src,re.S)[1];VIS=re.search(r'VIS="""(.*?)"""',src,re.S)[1].replace("if(y<0||y>innerHeight)return false;const t=document.elementFromPoint(x,y);return t&&(e.contains(t)||t.contains(e));","return !e.closest('#side')&&!e.closest('#top');")
MENU=['Start','Home page','Look and feel','Courses page','Schedule page','Course files','All pages','Photos','History and undo','Checkup','Help','SEM','PAGE','LIFE','MENU','OPENSEC']
only=sys.argv[1].split(',') if len(sys.argv)>1 else MENU
state=json.loads(open('/tmp/sm_live.json').read())
with P() as p:
    b=p.chromium.launch(args=A);dead=[];errs=[];bad=[];n=0
    for name in only:
        c=b.new_context(viewport={'width':1470,'height':840},reduced_motion='reduce',accept_downloads=True);c.add_init_script(path='/tmp/mockdb.js');c.add_init_script("if(window.top===window){"+HOOK+"}")
        a=c.new_page();a.set_default_timeout(5000);a.on('pageerror',lambda e:errs.append((name,str(e)[:200])));a.on('response',lambda r:bad.append((name,r.status,r.url)) if r.status>=400 and 'favicon' not in r.url and '_blob' not in r.url else 0);a.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        choose=[];a.on('filechooser',lambda f:choose.append(1))
        def boot(): a.goto('http://localhost:8310/index.html');a.wait_for_timeout(3000);nav()
        def m(t): a.evaluate("t=>{const l=[...document.querySelectorAll('#links button')].filter(x=>x.textContent.trim().replace(/\d+$/,'')===t);l[0].click()}",t);a.wait_for_timeout(350)
        def nav():
            if a.locator('#gal').count(): a.keyboard.press('Escape')
            if name=='SEM': m('Courses page');a.evaluate("[...document.querySelectorAll('#cpage button')].find(x=>x.textContent=='Start a new semester').click()")
            elif name=='PAGE': m('Add a page')
            elif name=='LIFE': a.evaluate("[...document.querySelectorAll('#links .web')].at(-1).click()")
            elif name=='MENU': m('Start')
            elif name=='OPENSEC': m('Home page')
            else: m(name)
            a.wait_for_timeout(300)
        boot();vis=VIS if name!='MENU' else VIS.replace("!e.closest('#side')&&!e.closest('#top')","!!e.closest('#side,#top')")
        def press(l,label,again):
            global n
            done=set()
            for x in l:
                key=(x[1],x[2])
                if key in done: continue
                done.add(key);again();now=[y for y in a.evaluate(vis) if (y[1],y[2])==key]
                if not now: boot();again();now=[y for y in a.evaluate(vis) if (y[1],y[2])==key]
                if not now: continue
                a.wait_for_timeout(250);a.evaluate("window.__n=0");choose.clear();outs=len(a.evaluate("window.__outs"))
                try: a.evaluate("id=>document.querySelector('[data-cr=\"'+id+'\"]').click()",now[0][0])
                except Exception as e: errs.append((label,key,str(e)[:100]))
                a.wait_for_timeout(260);n+=1
                try: k=a.evaluate("window.__n")
                except Exception: k=1
                if not k and not choose: dead.append((label,key,now[0][3]))
        if name=='OPENSEC' or name=='Look and feel':
            secs=a.evaluate("[...document.querySelectorAll('.sec')].filter(e=>e.getBoundingClientRect().height>0).map(e=>e.id)");print(name,secs)
            for s in secs:
                def again(s=s): nav();a.evaluate("s=>{const d=document.getElementById(s);if(!d.open)d.querySelector('summary').click()}",s);a.wait_for_timeout(350)
                again();l=[x for x in a.evaluate(vis)];press(l,name+' '+s,again)
        else:
            l=a.evaluate(vis);print(name,len(l),[x[1][:24] for x in l][:80]);press(l,name,nav)
        c.close()
    print('pressed',n);print('nothing happened:',*dead,sep='\n  ');print('errors:',*errs,sep='\n  ');print('failed requests:',*set(bad),sep='\n  ')
