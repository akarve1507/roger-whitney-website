import numpy as np
from PIL import Image,ImageDraw,ImageFilter
W,H=6144,1280;A0,A1,V=-1.0,.6,.42;kx=W/(A1-A0);ky=H/V;rng=np.random.default_rng(7)
T=[]
def add(n,a,b,h0,h1,d0,d1):
    xs=np.linspace(a,b,n)+rng.uniform(-.4,.4,n)*(b-a)/max(n,1)
    for x in xs:
        d=rng.uniform(d0,d1);T.append((x,rng.uniform(h0,h1),d))
# az range, tree height, darkness: tall and dark at the edges, pale and low behind his details
add(9,-.93,-.67,.16,.31,.45,.95);add(17,-.63,-.32,.055,.125,.10,.26);add(8,-.62,-.34,.03,.07,.07,.14);add(9,-.285,-.17,.10,.235,.32,.72);add(7,-.16,.16,.05,.11,.12,.3);add(11,.175,.36,.10,.25,.32,.85);add(8,.17,.38,.05,.11,.10,.25);add(10,.40,.58,.14,.30,.4,.95)
assert len(T)==79,len(T)
tone=np.zeros((H,W),np.float32)
for x,h,d in sorted(T,key=lambda t:t[2]):
    hp=h*ky;w=hp*.21*kx/ky;X=(x-A0)*kx;m=int(w*1.5)+8;im=Image.new('L',(2*m,int(hp)+30),0);D=ImageDraw.Draw(im);b=im.height-4;D.polygon([(m-hp*.012,b),(m+hp*.012,b),(m+1,b-hp),(m-1,b-hp)],fill=255)
    n=int(20+h*70);lean=rng.uniform(-.02,.02)*hp
    for i in range(n):
        t=(i+.35)/n;y=b-hp*(1-t*.93);cx=m+lean*(1-t)
        for s in(-1,1):
            L=w*(t**.82)*rng.uniform(.62,1.12);dr=L*rng.uniform(.18,.42)*ky/kx;th=hp/n*rng.uniform(.75,1.35);P=[(cx,y-th*.35)]
            for q in(.35,.62,.84):P+=[(cx+s*L*q,y+dr*q-th*.15),(cx+s*L*(q+.05),y+dr*q+th*rng.uniform(.05,.3))]
            P+=[(cx+s*L,y+dr)]
            for q in(.86,.66,.45,.22):P+=[(cx+s*L*q,y+dr*q+th*rng.uniform(.65,1.15)),(cx+s*L*(q-.06),y+dr*q+th*.45)]
            P+=[(cx,y+th*.8)];D.polygon(P,fill=255)
    im=im.filter(ImageFilter.GaussianBlur(.8+(1-d)*2.2));a=np.asarray(im,np.float32)/255;x0=int(X)-m;y0=H-im.height+4
    xs0=max(0,x0);xs1=min(W,x0+2*m);
    if xs1<=xs0:continue
    a=a[-(H-max(y0,0)):, xs0-x0:xs1-x0][:H];yy=slice(H-a.shape[0],H);tone[yy,xs0:xs1]=tone[yy,xs0:xs1]*(1-a)+a*d
im=Image.fromarray((np.clip(tone,0,1)*255).astype(np.uint8)).resize((W//2,H//2),Image.LANCZOS);im.save('/home/claude/one/forest.jpg',quality=88);im.resize((1536,320)).save('/tmp/r.png')
