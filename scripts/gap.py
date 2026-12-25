exec(open('/tmp/sm.py').read().split('with P() as p:')[0])
import sys
tag=sys.argv[1]
S=[(1743,958),(1470,840),(1470,790),(1920,1080),(1280,720),(1366,768),(1024,768),(2560,1300),(1180,820),(844,390),(820,1180),(390,844)]
with P() as p:
    b=p.chromium.launch(args=A)
    for W,H in S:
        a=b.new_page(viewport={'width':W,'height':H},reduced_motion='reduce');a.on('pageerror',lambda e:print('ERR',e));a.route('**/fonts.googleapis.com/**',lambda r:r.abort());a.goto('http://localhost:8311/index.html');a.wait_for_timeout(5500)
        print(W,H,a.evaluate("(()=>{const r=s=>{const e=document.querySelector(s);if(!e)return s;const q=e.getBoundingClientRect();return [q.top,q.bottom,q.left,q.right].map(Math.round)};const c=document.documentElement.style,cs=getComputedStyle(document.documentElement);return JSON.stringify({h1:r('#home h1'),who:r('.who'),edu:r('.edu'),now:r('#now'),con:r('#home .con'),pages:r('#pages'),pt:cs.getPropertyValue('--pt'),ph:cs.getPropertyValue('--ph'),k:cs.getPropertyValue('--k'),say:r('#say')})})()"))
        a.screenshot(path=f'/tmp/gp_{tag}_{W}.png');a.close()
