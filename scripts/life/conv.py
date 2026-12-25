from PIL import Image;import os
R='/home/claude/life/r/';O='/home/claude/life/site/img/'
for n in 'lake peaks coast snow lake2 shore dusk jars books'.split():
    f=R+n+'.png'
    if not os.path.exists(f): f=R+('t_' if n in('jars','books') else 'l_')+n+'.png'
    Image.open(f).convert('RGB').save(O+n+'.jpg',quality=86,progressive=True)
for a,b in(('room','t_room'),('room_night','t_room_night'),('tall','t_tall'),('tall_night','t_tall')):
    f=R+a+'.png'
    if not os.path.exists(f): f=R+b+'.png'
    Image.open(f).convert('RGBA').save(O+a+'.webp',quality=88,method=5)
