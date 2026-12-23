cd /home/claude/one; cp index-data.js left.jpg right.jpg up.jpg down.jpg depth.png site.js world.js *.woff2 font-LICENSES.txt /home/claude/admin/; python3 - <<'P'
h=open('/home/claude/one/index.html').read();h=h.replace('<html lang="en">','<html lang="en" data-admin>',1).replace('</style>','.preview header{display:none}\n</style>',1).replace('<script src="site.js"></script>','<script src="edit.js"></script><script src="site.js"></script>',1);assert 'edit.js' in h;open('/home/claude/admin/home.html','w').write(h)
P
