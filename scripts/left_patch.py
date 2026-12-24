"""His photo on the left, his words on the right. The side can be changed in the bar and in the admin. Phones and foldables keep the photo on top."""
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
def world(w):
    w=once(w,"base = () => { if (fold) return bent();","leftU = false, base = () => { if (fold) return bent();") if False else once(w,"const bandNow = ","let leftU = false; const bandNow = ")
    w=once(w,"ex: 1 - 2 * even(big).g - even(big).f, ey: mid / big - .20","ex: (1 - 2 * even(big).g - even(big).f) * (leftU ? -1 : 1), ey: mid / big - .20")
    w=once(w,"shot.ex = mix(b.ex ? .95 : 0, b.ex, w);","shot.ex = mix(b.ex ? .95 * Math.sign(b.ex) : 0, b.ex, w);")
    w=once(w,"tmp.set(Math.min(.335, (1 - even(b.half).g - b.ex) * b.half * as), .30, -1).normalize();","tmp.set(leftU ? Math.min(.335, (even(b.half).g + even(b.half).f) * b.half * as) : Math.min(.335, (1 - even(b.half).g - b.ex) * b.half * as), .30, -1).normalize();")
    # the sky pictures turn round with him, so his words keep the calm side
    w=once(w,"uniform vec3 wipe, moon, hour, luna; uniform float veil;","uniform vec3 wipe, moon, hour, luna; uniform float veil, flipx;")
    w=once(w,"veil: { value: 0 } };","veil: { value: 0 }, flipx: { value: 1 } };")
    for f in('mist','storm','peaks','night'):
        i=w.index('vec3 '+f+'(vec3 d, float e, float mu)');j=w.index('atan(d.x, -d.z)',i);assert j-i<120,f;w=w[:j]+'flipx * '+w[j:]
    w=once(w,"pow((az - wipe.x) / .15, 2.)","pow((az - wipe.x * flipx) / .15, 2.)")
    return once(w,"api.even = ","api.left = (v) => { leftU = !!v; shared.flipx.value = leftU && W / H > 1.05 && !fold ? -1 : 1; }; api.even = ")
CSS=r"""/* his photo on the left */
@media not all and (max-aspect-ratio:21/20){body.lft:not(.fold) #home .box{max-width:none}body.lft:not(.fold) #home::before{inset:0 0 0 41%;background:radial-gradient(ellipse 70% 60% at 62% 57%,#24120FB8 0,#24120F8C 45%,#24120F00 100%)}
body.lft:not(.fold):not([data-tab=courses]) #dlg:not([data-way="2"]){left:calc(var(--pl) + var(--pw) + max(26px,60px*var(--k)));width:calc(100vw - var(--pl) - var(--pw) - max(26px,60px*var(--k)) - var(--off) - max(20px,44px*var(--k)))}
body.lft:not(.fold) #dlg#dlg[data-way="2"] #cx{left:auto;right:20px}body.lft #dlg[data-way="4"]::backdrop{background:linear-gradient(270deg,#04080CEB 0 40%,#04080C8c 62%,#04080C3d)}
body.lft #dlg[data-way="4"] #beam{background:linear-gradient(270deg,#FFF1CC 0,#FFF1CC calc(100vw - var(--pl) - var(--pw) - 70px),#D3C49C calc(100vw - var(--ox) - 90px),#FFF8E4 calc(100vw - var(--ox)))}}
@media(min-aspect-ratio:21/20) and (max-height:520px){body.lft:not(.fold)>#ways.min{right:auto;left:8px}}
"""
def page(x):
    k=x.rindex("</style>");return x[:k]+CSS+x[k:]
def site(s):
    s=once(s,"set('wl', v.g * innerWidth + 'px');","set('wl', (document.body.classList.contains('lft') ? 2 * v.g + v.f : v.g) * innerWidth + 'px');")
    s=once(s,"o = from || (f && f.width ? [f.left + f.width * .93, f.bottom - f.unit * .5]","lf = document.body.classList.contains('lft') && !document.body.classList.contains('fold') && !upright(), o = from || (f && f.width ? [f.left + f.width * (lf ? .07 : .93), f.bottom - f.unit * .5]")
    s=once(s,"(o[1] - 7) + 'px,' + (r.right - 1) + 'px ' + (r.top + 1) + 'px,' + (r.right - 1) + 'px '","(o[1] - 7) + 'px,' + (lf ? r.left + 1 : r.right - 1) + 'px ' + (r.top + 1) + 'px,' + (lf ? r.left + 1 : r.right - 1) + 'px '")
    s=once(s,"room = f ? f.left - 14 - r.right : 0;","room = document.body.classList.contains('lft') ? innerWidth * (1 - W.even().g) - r.right : f ? f.left - 14 - r.right : 0;")
    s=once(s,"['Courses page', 'cv']], row","['Courses page', 'cv'], ['His photo', 'side']], side9 = (i) => { sideNow9 = i ? 1 : 0; document.body.classList.toggle('lft', !i); W.left(!i); place(); clear5(); const q = $('#home .box').getBoundingClientRect(); if (!upright()) W.words = [q.left / innerWidth * 2 - 1, 1 - q.top / innerHeight * 2, q.right / innerWidth * 2 - 1, 1 - q.bottom / innerHeight * 2]; }, row")
    s=once(s,"let sp = { film: {}, light: {}, way: {} }, g = 0;","let sp = { film: {}, light: {}, way: {} }, g = 0, sideNow9 = 0;")
    s=once(s,".click(); });\nconst paceOf",".click(); }); row(6, ['On the left', 'On the right'], (i) => { side9(i); store('side', i); });\nconst paceOf")
    s=once(s,"[1, 2, 3, 4, 5].forEach((n) => { const now = n === 5","[1, 2, 3, 4, 5, 6].forEach((n) => { const now = n === 6 ? sideNow9 : n === 5")
    s=once(s,"const still5 = k === 'cv' ||","const still5 = k === 'side' || k === 'cv' ||")
    s=once(s,"if (m.icons != null) icons(m.icons);","if (m.icons != null) icons(m.icons); if (m.photoSide != null && m.photoSide !== sideNow9) side9(m.photoSide);")
    s=once(s,"icons(+(had('icons') || 0)); pace(); marks();","icons(+(had('icons') || 0)); side9(+(had('side') || 0)); addEventListener('resize', () => W.left(!sideNow9)); pace(); marks();")
    return s
# Walk plays faster and Dawn uses the Sweep light; the sun stands past his words, on the far right, so it no longer washes out the photo
_w0,_s0=world,site
def world(w):
    return once(_w0(w),"leftU ? Math.min(.335, (even(b.half).g + even(b.half).f) * b.half * as) :","leftU ? (1 - even(b.half).g - b.ex) * b.half * as :")
_w1=world
def world(w):
    w=_w1(w)
    # a stronger photo: fuller darks, cleaner lights, and no haze over the ink
    w=once(w,"dk = pow(1. - tone, .68);","dk = pow(1. - tone, .68); dk = mix(dk, smoothstep(.10, .74, dk), .75);")
    w=once(w,"vec3 col; float a; float face = step(.5, abs(lN.z));","vec3 col; float a, inky = 0.; float face = step(.5, abs(lN.z));")
    w=once(w,"float k = clamp(max(inkA, t * .9), 0., 1.); vec3 inkc","float k = clamp(max(inkA, t * .9), 0., 1.); inky = k; vec3 inkc")
    w=once(w,"hz * .5 * (1. - .7 * lit));","hz * .5 * (1. - .7 * lit) * (1. - .9 * inky));")
    # the sun and the moon stay round wherever they stand
    w=once(w,"vec3 one(float id, vec3 d){ float e = max(d.y, 0.), mu = max(dot(d, sun), 0.);","float near5(vec3 d){ if (d.z > -.02) return 0.; vec2 q = (d.xy / -d.z - sun.xy / -sun.z) * .86; return 1. / sqrt(1. + dot(q, q)); }\nvec3 one(float id, vec3 d){ float e = max(d.y, 0.), mu = near5(d);")
    return once(w,"vec3 dawn(vec3 d){\nfloat e = max(d.y, 0.), mu = max(dot(d, sun), 0.);","vec3 dawn(vec3 d){\nfloat e = max(d.y, 0.), mu = near5(d);")
def site(s):
    s=_s0(s)
    s=once(s,"let sp = { film: {}, light: {}, way: {} }, g = 0, sideNow9 = 0; try { sp = { ...sp, ...JSON.parse(had('speed')","let sp = { film: { 0: 3 }, light: {}, way: {} }, g = 0, sideNow9 = 0; try { sp = { ...sp, ...JSON.parse(had('speed2')")
    n=s.count("store('speed',");assert n>=1,n; s=s.replace("store('speed',","store('speed2',")
    return once(s,"pace(); marks(); { const c5","lights[2].onclick(); pace(); marks(); { const c5")
