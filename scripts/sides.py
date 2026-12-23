import numpy as np,cv2,math
W,H=960,1200; rng=np.random.RandomState(4)
def grid(): return np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
X,Y=grid()
def noise(sx,sy,seed):
    r=np.random.RandomState(seed); return cv2.GaussianBlur(cv2.resize(r.rand(max(2,H//sy),max(2,W//sx)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),2)
def poly(p,b=1.0):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(p,np.float32)*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m,(0,0),b).astype(np.float32)/255
def circ(x,y,rx,ry=None):
    m=np.zeros((H,W),np.uint8); cv2.ellipse(m,(int(x*16),int(y*16)),(int(rx*16),int((ry or rx)*16)),0,0,360,255,-1,cv2.LINE_AA,4); return m.astype(np.float32)/255
def lay(t,m,v): return t*(1-m)+v*m
def save(name,tone,mask):
    inside=cv2.distanceTransform((mask>.5).astype(np.uint8),cv2.DIST_L2,5); b=np.clip(inside/40,0,1)
    out=np.dstack([b,np.clip(mask,0,1),np.clip(tone,0,1)]); cv2.imwrite(name,(out*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
    # what it looks like as an engraving, day and night
    d=np.power(1-np.clip(tone,0,1),.68); L=(1-Y/H)*168; dd=np.abs(L%1-.5)*2; ink=np.clip((d*.98-dd)/.3+.5,0,1)*np.clip((d-.03)/.06,0,1); ink=np.maximum(ink,d*d*.42)
    return (232-215*ink).astype(np.uint8)
# 1 the light on the coast
tone=np.ones((H,W),np.float32); mask=np.zeros((H,W),np.float32); lx,ly=600,300
ang=np.arctan2(Y-ly,X-lx); r=np.hypot(X-lx,Y-ly)
sky=1.0-.24*np.exp(-((r-40)/430)**2)*(.6+.8*noise(300,60,1)); tone=np.minimum(tone,np.where(r>0,sky,1))
for a,w,l in ((math.pi+.10,.085,1),(-.10,.085,.9)):
    da=np.angle(np.exp(1j*(ang-a))); bm=np.exp(-(da/w)**4)*np.clip(1-r/900,0,1)**.5; tone=lay(tone,bm,1.0); mask=np.maximum(mask,bm*l)
sea=np.clip((Y-820)/2,0,1); wv=noise(130,7,2); st=.62+.34*(wv>.52)*np.exp(-((X-lx)/ (120+ (Y-820)*.6))**2)+.18*(wv-.5); tone=lay(tone,sea,st); mask=np.maximum(mask,sea)
def cliff(pts,base,seed,k):
    global tone,mask
    m=poly(pts,1.2); n=noise(26,90,seed)*.6+noise(60,34,seed+9)*.4; v=base+k*(n-.5)+.16*np.exp(-((X-430)/260)**2); tone=lay(tone,m,v); mask=np.maximum(mask,m)
cliff([(0,770),(90,752),(190,760),(300,796),(380,828),(0,834)],.55,3,.35)
cliff([(330,1200),(352,1080),(396,1010),(420,930),(470,884),(520,868),(690,860),(780,874),(860,850),(960,842),(960,1200)],.30,5,.75)
m=poly([(345,1200),(380,1130),(440,1150),(520,1120),(640,1165),(780,1130),(960,1160),(960,1200)],2); tone=lay(tone,m,.92); 
# the tower, round: light from the left
def solid(pts,x0,x1,lo=.10,hi=.98):
    global tone,mask
    u=np.clip((X-x0)/(x1-x0),0,1); v=lo+(hi-lo)*np.power(np.clip(1-np.abs(u-.30)/.72,0,1),1.3); m=poly(pts,.8); tone=lay(tone,m,v); mask=np.maximum(mask,m)
solid([(545,868),(566,372),(634,372),(655,868)],548,652)
for y0,y1 in ((470,560),(660,760)):
    f=lambda y:(868-y)/(868-372); a=lambda y:(545+21*f(y),655-21*f(y)); m=poly([(a(y0)[0],y0),(a(y0)[1],y0+6),(a(y1)[1],y1+6),(a(y1)[0],y1)],.8); u=(X-550)/100; tone=lay(tone,m,.05+.38*np.clip(1-np.abs(u-.30)/.6,0,1))
for y in (430,610,800): m=poly([(592,y),(608,y),(608,y+30),(592,y+30)],.6); tone=lay(tone,m,.05)
solid([(548,372),(548,352),(652,352),(652,372)],548,652,.05,.7)
for x in range(550,653,12): m=poly([(x,328),(x+3,328),(x+3,354),(x,354)],.5); tone=lay(tone,m,.05); mask=np.maximum(mask,m)
m=poly([(548,326),(652,326),(652,331),(548,331)],.5); tone=lay(tone,m,.05); mask=np.maximum(mask,m)
m=poly([(572,352),(572,272),(628,272),(628,352)],.6); tone=lay(tone,m,1.0); mask=np.maximum(mask,m)
for x in (572,589,608,625): q=poly([(x,272),(x+4,272),(x+4,352),(x,352)],.4); tone=lay(tone,q,.1)
g=np.exp(-(r/26)**2); tone=np.maximum(tone,g)
solid([(562,274),(600,226),(638,274)],562,638,.05,.6); solid([(596,230),(596,196),(604,196),(604,230)],590,610,.1,.4)
# the keeper's house
solid([(690,862),(690,800),(810,800),(810,866)],640,900,.45,.95); solid([(678,802),(712,756),(790,756),(824,802)],640,900,.08,.4)
for x in (714,770): q=poly([(x,820),(x+18,820),(x+18,846),(x,846)],.5); tone=lay(tone,q,.98); 
a=save('/home/claude/one/left.jpg',tone,mask)
# 2 the university: a walk under white arches, light on the floor, someone on his way to class
S=2; x,y=np.meshgrid((np.arange(W*S)+.5)/S,(np.arange(H*S)+.5)/S); x=x.astype(np.float32);y=y.astype(np.float32)
f=760.; vx,vy=430.,640.; dx=(x-vx)/f; dy=(vy-y)/f; A,EYEH,TOP,P,TH,END=1.55,1.55,4.15,2.5,.42,34.
def hole(z,yy,w=.86,spring=2.35):
    q=np.abs((z%P)-P/2); return (q<w)&((yy<spring)|((q*q)+((yy-spring)*1.0)**2<w*w))&(z<END)
big=1e9; tr=np.where(dx>1e-6,A/np.maximum(dx,1e-6),big); tl=np.where(dx<-1e-6,-A/np.minimum(dx,-1e-6),big); tf=np.where(dy<-1e-6,-EYEH/np.minimum(dy,-1e-6),big); tc=np.where(dy>1e-6,(TOP-EYEH)/np.maximum(dy,1e-6),big); te=np.full_like(dx,END)
s=np.minimum.reduce([tr,tl,tf,tc,te]); px,py,pz=dx*s,EYEH+dy*s,s; T2=np.full_like(dx,.5)
sun=np.array([.78,.62,.30]); 
def lit(px,py,pz):
    k=(A-px)/sun[0]; return hole(pz+k*sun[2],py+k*sun[1]) & ( (lambda k2: hole(pz+k2*sun[2],py+k2*sun[1]))((A+TH-px)/sun[0]) )
fall=np.exp(-pz/26)
isr=(s==tr)&(s<END); isl=(s==tl)&(s<END); isf=(s==tf)&(s<END); isc=(s==tc)&(s<END); ise=s>=END
o=hole(pz,py)&isr; k2=(A+TH)/np.maximum(dx,1e-6); o2=hole(k2,EYEH+dy*k2)
T2=np.where(isr,.40+.20*(1-fall),T2); T2=np.where(o&~o2,.60+.22*np.clip((py-2)/1.5,0,1),T2); far=np.clip((py*0+EYEH+dy*24.)/9,0,1); T2=np.where(o&o2,.99,T2)
L=lit(px,py,pz); T2=np.where(isl,np.where(L,.95,.40+.12*np.sin(0)),T2); niche=hole(pz,py,.80,2.3)&isl; q=np.abs((pz%P)-P/2); T2=np.where(niche,np.where(L,.80,.20+.10*py/3),T2)
tile=((np.floor(pz/.62)+np.floor((px+A)/.62))%2)*.10; T2=np.where(isf,np.where(L,.97,.22+.14*(1-fall)+tile),T2)
beam=np.abs((pz%P)); T2=np.where(isc,.46+.18*(1-fall)-.22*((beam<.24)|(beam>P-.24)),T2)
endhole=(np.abs(px)<1.0)&((py<2.6)|((px**2+(py-2.6)**2)<1.0)); T2=np.where(ise,np.where(endhole,1.,.42),T2)
edge=(isr|isl)&(((py>TOP-.22))|(py<.16)); T2=np.where(edge&~o,T2*.62,T2)
tone=cv2.resize(T2.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); mask=np.ones((H,W),np.float32)
# someone walking away, with a long shadow
Zp=8.2; sc=f/Zp; fx=vx-.18*sc; foot=vy+EYEH*sc; h=1.74*sc
def P2(l,b=.7): return poly([(fx+a*h,foot-c*h) for a,c in l],b)
sh=poly([(fx-.03*h,foot),(fx+.08*h,foot),(fx-.98*h,foot+.30*h),(fx-1.16*h,foot+.22*h)],2.5); tone=lay(tone,sh*(tone>.6),.35)
man=np.maximum.reduce([circ(fx+.004*h,foot-.925*h,.052*h,.070*h),P2([(-.028,.88),(.032,.88),(.038,.80),(-.034,.80)]),P2([(-.045,.835),(.045,.835),(.118,.795),(.132,.70),(.120,.46),(-.112,.46),(-.130,.70),(-.115,.795)],1),P2([(-.108,.47),(.112,.47),(.098,.26),(.090,.02),(.112,.0),(.040,.0),(.030,.24),(.004,.42),(-.030,.26),(-.070,.05),(-.052,.03),(-.112,.045),(-.100,.27)],1),P2([(.112,.78),(.158,.60),(.150,.44),(.122,.44),(.120,.60),(.085,.72)],1),P2([(-.108,.78),(-.150,.62),(-.168,.47),(-.140,.45),(-.118,.60),(-.085,.72)],1),P2([(-.215,.46),(-.115,.46),(-.115,.315),(-.215,.315)],.8)])
u=(X-fx)/(.13*h); tone=lay(tone,np.clip(man,0,1),np.clip(.07+.62*np.clip((u-.45)/.5,0,1)**1.5,0,1))
tone=np.clip(tone+.03*(noise(8,5,8)-.5),0,1)
b=save('/home/claude/one/right.jpg',tone,mask)
cv2.imwrite('/tmp/sides.png',cv2.resize(np.hstack([a,b]),(1280,800),interpolation=cv2.INTER_AREA))
