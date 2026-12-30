P='/home/claude/one/';i=open(P+'index.html').read();o=open('/home/claude/admin/home.html').read()
h=i.replace('<html lang="en">','<html lang="en" data-admin>',1).replace("<script>if (location.hash !== '#admin') document.documentElement.className = 'hold';</script>\n",'',1)
k=h.rfind('</style>');h=h[:k]+'.preview header{display:none}\n'+h[k:]
a=h.index("<script>\n{ const admin = ()");b=h.index('</script>',a)+9
s=o.index('<script src="data.js">');e=o.index('</script>',o.index('<script src="site.js">'))+9
h=h[:a]+o[s:e]+h[b:]
assert 'data-admin' in h and h.count('src="site.js"')==1 and 'id="rk"' in h and "=== '#admin'" not in h
open(P+'home.html','w').write(h);print('home.html',len(h))
