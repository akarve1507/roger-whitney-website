# Reading: the controls are one slim row that slides away while the page moves, and comes back at the top edge
import sys
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/one/'
def rw(f,g):
    t=open(R+f).read(); n=g(t); open(R+f,'w').write(n)
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]); return t.replace(a,b)
CSS='''/*calm9*/
#shelf.read #sheet{position:relative;overflow:hidden}#shelf.read #sl#sl{position:absolute;inset:0;padding-top:calc(var(--hh,60px) + 10px);padding-bottom:calc(var(--ha,56px) + 12px)}
#shelf.read :is(#sh,#sa){position:absolute;left:0;right:0;z-index:4;background:#F7F6F2;transition:transform .26s cubic-bezier(.3,.7,.2,1),visibility .26s}#shelf.read #sh{top:0;box-shadow:0 3px 14px #0E20271f}#shelf.read #sa#sa{bottom:0;right:16px;min-height:52px;padding-block:3px}
#shelf.read.hid9:not(.top9) #sh{transform:translateY(-104%);visibility:hidden}#shelf.read.hid9:not(.bot9) #sa{transform:translateY(104%);visibility:hidden}
#tab9{display:none}#shelf.read.hid9:not(.top9) #tab9{display:block;position:absolute;z-index:3;top:0;left:50%;translate:-50% 0;width:76px;height:26px;border-radius:0 0 8px 8px;background:#0E2027b8}#tab9::after{content:"";position:absolute;left:50%;top:5px;width:9px;height:9px;border:solid #fff;border-width:0 2.5px 2.5px 0;translate:-50% 0;rotate:45deg}#tab9:hover{background:#0E2027}@media(pointer:coarse){#tab9{height:34px!important}}
#rb button,#rb input{min-height:40px;height:40px}#rb button{min-width:40px;padding:0 11px;font-size:15px}#rb input{font-size:15px;width:3em}#rb label{font-size:15px}#rb{gap:7px}#rb .z button:nth-child(2){min-width:58px}#shelf #rt #fbar :is(input,button){height:40px;min-height:40px}#shelf #rt #fbar button{width:36px}#rt #fbar button::after{left:12px;top:16px}#rt #fbar #fd::after{top:11px}#shelf #rt #fbar button:disabled{display:none}#rt #fbar span{min-width:0;font-size:15px;white-space:nowrap}#sa .ud{height:44px;width:50px}#sa .nx{min-height:42px}
@media(min-width:1001px) and (min-aspect-ratio:21/20){#shelf.read #sh#sh{display:flex;align-items:center;gap:16px;padding:7px clamp(12px,1.2vw,24px)}#shelf.read #sh #sh1{flex:0 1 auto;min-width:90px;margin:0;font-size:clamp(20px,1.35vw,28px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#shelf.read #sn#sn{display:none}#shelf.read #rt{flex:1 0 auto;margin:0;flex-wrap:nowrap;justify-content:flex-end;gap:9px}#shelf #rt #fbar#fbar{flex:0 1 auto;gap:6px;width:auto}#shelf #rt #fbar input{width:clamp(140px,12vw,300px);flex:none}#rb{flex-wrap:nowrap}
#shelf.nav.off9#shelf{grid-template:minmax(0,1fr)/minmax(0,1fr);padding:14px}#shelf.nav.off9 #sheet#sheet{grid-row:1}#shelf.nav.off9 #sh#sh{padding-left:226px}}
@media(max-width:1000px),(max-aspect-ratio:21/20){#shelf.read#shelf{grid-template:minmax(0,1fr)/minmax(0,1fr);padding:0;gap:0}#shelf.read #sheet#sheet{grid-row:1;grid-column:1}#shelf.read #sh#sh{padding-top:58px}#shelf.nav.open9 #rn#rn{grid-row:1;margin-top:56px;background:#F7F6F2;position:relative;z-index:6}}
@media(max-width:1000px),(max-aspect-ratio:21/20),(min-width:0){#shelf:is(.off9,.full9) #sb,#none9{transition:transform .26s,visibility .26s}}
#shelf.nav.off9 #sb{position:absolute;left:22px;top:21px;z-index:5;min-height:40px;height:40px;font-size:16px;padding:0 16px 0 36px;box-shadow:none}#shelf.nav.off9.hid9:not(.top9) #sb{transform:translateY(-70px);visibility:hidden}
@media(max-width:1000px),(max-aspect-ratio:21/20){#shelf.read #sb#sb{position:absolute;left:10px;top:8px;z-index:5;min-height:42px;font-size:16px;padding:0 16px 0 36px;box-shadow:none;transition:transform .26s,visibility .26s}#shelf.read.hid9:not(.top9):not(.open9) #sb{transform:translateY(-70px);visibility:hidden}#shelf.nav.open9 #sheet{visibility:hidden}}
@media(min-width:1001px) and (max-width:1600px) and (min-aspect-ratio:21/20){#shelf.read.nav:not(.off9) #sh #sh1{display:none!important}}
@media(min-width:1001px) and (max-width:1380px) and (min-aspect-ratio:21/20){#rw{display:none!important}#shelf #rt #fbar input{width:130px}}
@media(max-width:1000px),(max-aspect-ratio:21/20){#shelf.read #sn#sn,#rf{display:none!important}#shelf.nav #rl{position:absolute;right:10px;top:8px;height:42px}#shelf.read #sh h2#sh1{font-size:22px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#rt{margin-top:6px}#rb#rb{justify-content:space-between;gap:5px}#rb label{gap:5px}#rb#rb button{padding:0 9px}#rb#rb .z button:nth-child(2){min-width:50px;padding:0 4px}#rb#rb input{width:2.6em}}
@media(max-height:520px){#shelf.nav #rl{top:5px}#shelf.read #sh#sh{padding:5px 118px 5px 214px;gap:8px}#shelf.read #sh#sh #sh1{display:none}#shelf.read #sb#sb{top:5px;min-height:40px}}
#shelf.full9.full9.full9#shelf #sh{display:flex;justify-content:center;padding:6px 12px;background:#0E2027}
@media(prefers-reduced-motion:reduce){#shelf.read :is(#sh,#sa,#sb){transition:none!important}}
</style>'''
rw('index.html',lambda t:sub(t[:t.rfind('</style>')]+CSS+t[t.rfind('</style>')+8:],'<div id="sheet"><div id="sh">','<div id="sheet"><button type="button" id="tab9" aria-label="Show the controls"></button><div id="sh">'))
def js(t):
    t=sub(t,"/* Every lecture, assignment and syllabus opens here, never on the old website */",'''/* The controls slide away while the page moves, and come back at the edge */
{ const H = $('#sh'), A = $('#sa'), T = $('#sheet'); let last = 0, near = 0, up = 0; const set = (c, on) => S.classList.toggle(c, on), sizes = () => { T.style.setProperty('--hh', H.offsetHeight + 'px'); T.style.setProperty('--ha', A.offsetHeight + 'px'); }; new ResizeObserver(sizes).observe(H); new ResizeObserver(sizes).observe(A);
[H, A].forEach((x) => ['keydown', 'pointerdown', 'focusin', 'input'].forEach((k) => x.addEventListener(k, () => { near = performance.now(); if (x === H) set('hid9', false); })));
L.addEventListener('scroll', () => { const y = L.scrollTop, d = y - last; last = y; if (!S.classList.contains('read')) return; if (y < 6) { set('hid9', false); return; } up = d < 0 ? up - d : 0; if (matchMedia('(pointer:coarse)').matches && up > 60) { set('hid9', false); return; } if (Math.abs(d) > 1 && d > 0 | !matchMedia('(pointer:coarse)').matches && performance.now() - near > 900) set('hid9', true); }, { passive: true });
S.addEventListener('pointermove', (e) => { if (e.pointerType === 'touch') return; const r = T.getBoundingClientRect(); set('top9', e.clientY - r.top < (S.classList.contains('top9') || !S.classList.contains('hid9') ? H.offsetHeight + 14 : 46)); set('bot9', r.bottom - e.clientY < (S.classList.contains('bot9') ? A.offsetHeight + 14 : 46)); }); S.addEventListener('pointerleave', () => { set('top9', false); set('bot9', false); });
new MutationObserver(() => { if ($('#fc').textContent) { near = performance.now(); set('hid9', false); } }).observe($('#fc'), { childList: true, characterData: true, subtree: true }); $('#tab9').onclick = () => { near = performance.now(); set('hid9', false); }; let tap = null; L.addEventListener('pointerdown', (e) => { tap = e.pointerType === 'touch' ? [e.clientX, e.clientY] : null; }); L.addEventListener('click', (e) => { if (tap && !e.target.closest('a,button') && Math.hypot(e.clientX - tap[0], e.clientY - tap[1]) < 8) set('hid9', !S.classList.contains('hid9') && L.scrollTop > 6); }); }

/* Every lecture, assignment and syllabus opens here, never on the old website */''')
    t=sub(t,"if (p) L.scrollTo({ top: L.scrollTop + p.getBoundingClientRect().top - L.getBoundingClientRect().top - 8,","if (p) L.scrollTo({ top: n === 1 ? 0 : L.scrollTop + p.getBoundingClientRect().top - L.getBoundingClientRect().top - 8,")
    t=sub(t,"S.hidden = false; list9(d);","S.hidden = false; S.classList.remove('hid9'); list9(d);")
    return t
rw('site.js',js)
