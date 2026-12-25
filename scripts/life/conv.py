from PIL import Image;import os
R='/home/claude/life/r/';O='/home/claude/life/site/img/'
for n in 'lake peaks coast snow lake2 shore dusk jars books'.split():
    f=R+n+'.png'
    if not os.path.exists(f): f=R+('t_' if n in('jars','books') else 'l_')+n+'.png'
    Image.open(f).convert('RGB').save(O+n+'.jpg',quality=86,progressive=True)
for a,b in(('room','t_room'),('room_night','t_room_night'),('tall','t_room_tall'),('tall_night','t_room_tall')):
    f=R+a+'.png'
    if not os.path.exists(f): f=R+b+'.png'
    Image.open(f).convert('RGBA').save(O+a+'.webp',quality=88,method=5)
if os.path.exists(R+'cap.png') or os.path.exists(R+'t_cap.png'):
    f=R+'cap.png' if os.path.exists(R+'cap.png') else R+'t_cap.png';Image.open(f).convert('RGB').save(O+'cap.jpg',quality=87,progressive=True)
    f=R+'desk.png' if os.path.exists(R+'desk.png') else R+'t_desk.png';Image.open(f).convert('RGB').save(O+'desk.jpg',quality=84,progressive=True)
for i in [0,1,2,3,4,5,9]:
    f=R+f's{i}.jpg';Image.open(f if os.path.exists(f) else R+f'q{3 if i==9 else i}.jpg').save(O+f'trail{i}.jpg',quality=86,progressive=True)

# trail9
