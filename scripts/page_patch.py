"""The three pages, Courses, About and Schedule, and the buttons that open them."""
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
def world(w):
    return once(w,"(H < 700 ? 332 : 380) * f.s","((H < 700 ? 332 : 380) + 54) * f.s")
def page(x):
    x=once(x,'<div class="box"><h1>','<div class="box"><nav id="pages" aria-label="Pages"><button type="button" data-page="courses">Courses</button><button type="button" data-page="about">About</button><button type="button" id="toplan" data-page="schedule">Schedule</button></nav><h1>')
    x=once(x,'<button type="button" class="to" id="toplan">Schedule</button>','')
    x=once(x,'<button type="button" class="homeward" data-go="home">Roger Whitney</button>','<button type="button" class="bk homeward">Back</button>')
    x=once(x,'<section id="plan"','<section id="about" role="dialog" aria-modal="true" aria-labelledby="ah" hidden><button type="button" class="bk" id="ab">Back</button><h2 id="ah" tabindex="-1">About</h2></section><section id="plan"')
    x=once(x,'body:has(:is(#shelf,#plan):not([hidden]))','body:has(:is(#shelf,#plan,#about):not([hidden]))')
    k=x.rindex("</style>")
    return x[:k]+"""/* the three pages */
#pages{display:flex;gap:8px;pointer-events:auto;text-shadow:none}#pages button,.seg button,.chips button{text-align:center}#pages button{flex:1 1 auto;min-height:44px;padding:0 10px;border:1.5px solid var(--ink,#0E2027);border-radius:4px;background:#ffffff4d;color:var(--ink,#0E2027);font-size:17px;font-weight:600;white-space:nowrap;transition:background .2s,color .2s}#pages button:hover{background:#0E2027;color:#fff}body.dark #pages button{background:#0E202766}body.dark #pages button:hover{background:#FFD79A;border-color:#FFD79A;color:#0E2027}
@media not all and (max-aspect-ratio:21/20){body:not(.fold) #home .box{position:relative}body:not(.fold) #pages{position:absolute;right:0;top:var(--ct,auto);bottom:var(--cb,0px);width:max-content;min-width:calc(128px*var(--k));height:var(--ch,auto);min-height:max-content;flex-direction:column;gap:calc(7px*max(1,var(--k)))}#pages button{min-height:max(34px,38px*var(--k));padding:0 calc(16px*max(1,var(--k)));font-size:max(15.5px,17px*var(--k))}}
@media(min-aspect-ratio:21/20) and (max-height:520px){body:not(.fold) #pages{bottom:auto;top:calc(100% + 5px);width:max-content;min-width:100%;height:auto;flex-direction:row;right:auto;left:0}body:not(.fold) #pages button{min-height:42px;font-size:15.5px}body>#ways{left:auto;right:10px;bottom:6px;translate:none}#ways p,#ways span{display:none}#ways button{min-width:46px}}
@media(max-aspect-ratio:21/20){body:not(.fold) #home .box{display:flex;flex-direction:column}body:not(.fold) #pages{order:9;width:calc(var(--T)*1px);max-width:calc(100vw - 40px);margin-top:calc(9px*var(--s))}#pages button{font-size:calc(16px*var(--s));min-height:calc(44px*var(--s))}}
body.fold #pages{margin-bottom:calc(8px*var(--u))}body:not([data-tab=home]) #ways{display:none}
#ask .homeward{font-size:18px;font-weight:600;min-height:52px;margin-bottom:10px}#ask .homeward:hover{text-decoration:none}@media(max-height:760px),(max-aspect-ratio:21/20){#ask .homeward{min-height:46px;font-size:17px;margin-bottom:6px}}
#about{position:fixed;inset:0;z-index:74;display:grid;grid-template-rows:auto minmax(0,1fr);gap:clamp(16px,3vh,34px);padding:22px clamp(16px,3vw,44px) 26px;color:#0E2027;background:linear-gradient(90deg,#E9EDECB3,#E9EDEC8c);animation:seen .4s}#about[hidden]{display:none}#about h2{font-size:clamp(40px,min(6vw,11vh),120px);line-height:1.05;outline:0}body.dark #about{background:#0A171D8c;color:#F5F2EC}@media(prefers-reduced-motion:reduce){#about{animation:none}}
"""+x[k:]
JS=r"""
/* The three pages. The address follows the page, so the browser's own Back works too */
{ const PG = ['courses', 'about', 'schedule', 'files'], A = $('#about'), P = $('#plan'), H = $('#shelf'), open4 = () => tab === 'courses' ? 'courses' : !A.hidden ? 'about' : !P.hidden ? 'schedule' : '', here = () => { const h = location.hash.slice(1); return PG.includes(h) ? h : ''; };
const turn = (n) => { if (n !== 'about') A.hidden = true; if (n !== 'schedule' && !P.hidden) shutPlan(); if (n !== 'files' && !H.hidden) $('#sb').click(); if (n === 'courses') go('courses', false); else if (tab !== 'home') go('home', false); if (n === 'about') { A.hidden = false; $('#ah').focus({ preventScroll: true }); } if (n === 'schedule' && P.hidden) showPlan(); };
const leave = () => { const was = open4(); turn(''); try { history.pushState(null, '', location.pathname + location.search); } catch (e) {} const b = $('#pages [data-page="' + was + '"]'); if (b) b.focus({ preventScroll: true }); };
$('#pages').onclick = (e) => { const b = e.target.closest('[data-page]'); if (!b) return; try { history.pushState(null, '', '#' + b.dataset.page); } catch (x) {} turn(b.dataset.page); };
$('#ab').onclick = $('#pb').onclick = $('#ask .homeward').onclick = leave; addEventListener('keydown', (e) => { if (e.key !== 'Escape') return; if (!A.hidden || !P.hidden) { e.stopImmediatePropagation(); leave(); } else if (tab === 'courses' && !dlg.open && H.hidden && !$('#q').value) leave(); }, true);
/* beside his contact details, wherever the admin puts them */
const cn = $('#home .con'), bx = $('#home .box'), beside = () => { const r = document.documentElement.style, off = !cn.offsetHeight; if (off) { r.setProperty('--ct', 'calc(100% + 14px)'); r.setProperty('--ch', 'auto'); } else { r.setProperty('--ct', cn.offsetTop + 'px'); r.setProperty('--ch', cn.offsetHeight + 'px'); } r.setProperty('--cb', 'auto'); }; new ResizeObserver(beside).observe(bx); new ResizeObserver(beside).observe(cn); new MutationObserver(beside).observe(bx, { childList: true }); beside();
addEventListener('popstate', () => { const h = here(); if (h !== open4() && h !== 'files') turn(h); }); if (here() === 'courses' || here() === 'about') turn(here()); }
"""
def site(s):
    s=once(s," $('#toplan').onclick = show3; $('#pb').onclick = shut3;","")
    s=once(s,"shut3 = () => { S.hidden = true; if (location.hash === '#schedule') history.replaceState(null, '', ' '); $('#toplan').focus({ preventScroll: true }); };","shut3 = () => { S.hidden = true; }; showPlan = show3; shutPlan = shut3;")
    s=once(s,"if (e.key === 'Escape') { e.stopImmediatePropagation(); shut3(); } if ((e.metaKey","if ((e.metaKey")
    i=s.index("/* His class schedule:");s=s[:i]+"let showPlan, shutPlan;\n"+s[i:]
    k=s.rindex('})();');return s[:k]+JS+s[k:]
