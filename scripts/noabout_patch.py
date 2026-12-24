"""No About page. Its last version is kept in scripts/about_story.py."""
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
def world(w): return w
def page(x):
    i=x.index('<button type="button" data-page="about">');j=x.index('</button>',i)+9
    x=x[:i]+x[j:]
    assert '*100%/3' in x; x=x.replace('*100%/3','*100%/2')
    i=x.index('<section id="about"');j=x.index('</section>',i)+10
    return x[:i]+'<section id="about" hidden></section>'+x[j:]
def site(s):
    s=once(s,"PG = ['courses', 'about', 'schedule', 'files']","PG = ['courses', 'schedule', 'files']")
    s=once(s,"$('#ab').onclick = $('#pb').onclick","$('#pb').onclick")
    s=once(s," || here() === 'about') turn(here());",") turn(here());")
    return s.replace('The three buttons','The page buttons')
