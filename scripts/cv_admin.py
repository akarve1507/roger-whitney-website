"""Admin: which of the seven ways the Courses page is shown."""
D='/home/claude/admin/'
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
a=open(D+'admin.js').read()
a=once(a,", OPENS = [['Beside him'",", COURSES5 = [['One sentence', 'I want to learn, then one word they choose'], ['Big words', 'Six large names; press one to see its courses'], ['One sun', 'Move the sun along the years'], ['Long lines', 'One line for each subject, as long as you taught it'], ['Contents page', 'Every course on one page, like a book'], ['Two choices', 'In your class now, or looking back'], ['Year by year', 'Every year, with the courses you taught in it']], OPENS = [['Beside him'")
a=once(a,"Object.assign(FIRST, { way: 0,","Object.assign(FIRST, { cv: 0, way: 0,")
a=once(a,"icons: s.icons || 0, pace","icons: s.icons || 0, cv: s.cv || 0, pace")
a=once(a,"['icons', 'icons', ICONS5, 'Contact icons']].forEach","['icons', 'icons', ICONS5, 'Contact icons'], ['cv', 'cv', COURSES5, 'Courses page']].forEach")
a=once(a,"key !== 'nav' && key !== 'icons'","key !== 'nav' && key !== 'icons' && key !== 'cv'",2)
a=once(a,"key === 'nav' || key === 'icons'","key === 'nav' || key === 'icons' || key === 'cv'")
a=once(a,"'way', 'nav', 'icons', 'fonts']","'way', 'nav', 'icons', 'cv', 'fonts']")
a=once(a,"press($('icons'), now.icons || 0);","press($('icons'), now.icons || 0); press($('cv'), now.cv || 0);")
a=once(a,"set('icons', ICONS5[now.icons || 0][0]);","set('icons', ICONS5[now.icons || 0][0]); set('cv', COURSES5[now.cv || 0][0]);")
a=once(a,"icons: ICONS5, turn: TURN,","icons: ICONS5, cv: COURSES5, turn: TURN,")
a=once(a,"['Contact icons', 'icons'], ['Speeds'","['Contact icons', 'icons'], ['Courses page', 'cv'], ['Speeds'")
a=once(a,"|Contact icons|","|Contact icons|Courses page|")
a=once(a,"['Turn the contact icons on or off'","['Change the Courses page', 'courses page style sentence words', () => jump('cv')], ['Turn the contact icons on or off'")
open(D+'admin.js','w').write(a)
h=open(D+'index.html').read()
w='<details class="sec l" id="s-icons">';i=h.index(w);j=h.index('</details>',i)+10
h=h[:j]+'<details class="sec l" id="s-cv"><summary><b>Courses page</b><span></span></summary><div class="si"><div class="list" id="cv" role="group" aria-label="Courses page"></div></div></details>'+h[j:]
open(D+'index.html','w').write(h)
