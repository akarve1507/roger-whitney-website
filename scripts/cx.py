exec(open('/tmp/sm.py').read().split('with P() as p:')[0])
with P() as p:
    b=p.chromium.launch(args=A)
    for W,H in((1470,840),(390,844)):
        a=b.new_page(viewport={'width':W,'height':H});a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8311/index.html#courses');a.wait_for_timeout(5000)
        O="(()=>{const s=getComputedStyle(document.activeElement);return [document.activeElement.id,s.outlineStyle,s.outlineOffset].join()})()"
        L=a.locator('.v button',has_text='Client-Server Programming').first
        L.click();a.wait_for_timeout(1500);print(W,'mouse',a.evaluate(O));a.screenshot(path=f'cx{W}m.png',clip={'x':0,'y':0,'width':min(W,700),'height':200});a.click('#cx');a.wait_for_timeout(900);print('back works',a.evaluate("!dlg.open"))
        L.focus();a.keyboard.press('Enter');a.wait_for_timeout(1500);print('keyboard',a.evaluate(O));a.screenshot(path=f'cx{W}k.png',clip={'x':0,'y':0,'width':min(W,700),'height':200});a.close()
