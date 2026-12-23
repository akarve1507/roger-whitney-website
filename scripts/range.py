import json,numpy as np,collections
from PIL import Image
C=json.load(open('/home/claude/roger-whitney-website/data/courses.json'));cnt=collections.Counter(c['year'] for c in C)
print([ (c['year'],c['semester']) for c in C[:4]], sorted(cnt.items()), 'chronological', all((a['year'],a['semester']=='fall')<=(b['year'],b['semester']=='fall') for a,b in zip(C,C[1:])))
Y=sorted(cnt)
def az_of(i,n=len(Y)):
    L=round(n*.72); return -.70+(i/(L-1))*.53 if i<L else .185+((i-L)/(n-L-1))*.155
az=np.array([az_of(i) for i in range(len(Y))]);hh=np.array([cnt[y] for y in Y])/max(cnt.values())
rng=np.random.default_rng(12);S=512;G=[rng.random((S,S)) for _ in range(8)]
def vn(x,y,k):
    g=G[k%8];xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*u*(u*(u*6-15)+10);v=v*v*v*(v*(v*6-15)+10)
    f=lambda a,b:g[(yi+b)%S,(xi+a)%S];return (f(0,0)*(1-u)+f(1,0)*u)*(1-v)+(f(0,1)*(1-u)+f(1,1)*u)*v
def ridged(x,y,o=6):
    s=0;a=.5;w=1;t=0
    for k in range(o):
        n=1-np.abs(vn(x,y,k)*2-1);n=n*n;s+=a*n*w;t+=a;w=np.clip(n*1.6,0,1);x,y=x*2.03+17.3,y*2.03+5.1;a*=.5
    return s/t
zc=9.5+np.array([0,1.5,-.9,2.3,.5,-1.4,1.0])[np.arange(len(Y))%7]
px=np.tan(az)*zc;ph=(.05+.27*hh**1.25)*zc;pr=.40+.56*hh
def H(x,z):
    wx=x+.30*(vn(x*1.7,z*1.7,6)-.5)+.12*(vn(x*5,z*5,7)-.5);wz=z+.30*(vn(x*1.7+40,z*1.7,5)-.5)
    r=ridged(x*1.15+3,z*1.15+8);best=np.zeros_like(x)
    for a,b,c,d in zip(px,zc,ph,pr):
        q=np.sqrt((wx-a)**2+((wz-b)*.8)**2)/d;q=np.sqrt(q*q+.035)-.187;p=c*np.exp(-q*1.35)*(1-.10*q);best=np.maximum(best,p)
    far=1.15*ridged(x*.42+60,z*.42+20,5)*np.clip((z-10.5)/3,0,1)*.62
    base=.30*ridged(x*.8+9,z*.8+31,5)*np.clip((z-4.4)/2,0,1)*np.clip((9-z)/3,.35,1)
    return np.maximum(best*(.80+.42*r)+base*.35,np.maximum(base,far))-.05
W,HT=6144,1280;A0,A1,V=-1.0,.6,.42
a=np.linspace(A0,A1,W);ta=np.tan(a);Z=np.geomspace(4.2,17,820);cam=.03
Hs=np.empty((len(Z),W),np.float32);Li=np.empty_like(Hs);L=np.array([.72,.42,-.30]);L=L/np.linalg.norm(L)
for k,z in enumerate(Z):
    x=ta*z;zz=np.full(W,z);h=H(x,zz);e=.02;dx=(H(x+e,zz)-h)/e;dz=(H(x,zz+e)-h)/e
    n=np.stack([-dx,np.ones(W),-dz]);n/=np.linalg.norm(n,axis=0);Hs[k]=h;Li[k]=np.clip(L@n,0,1)
El=(Hs-cam)/Z[:,None];M=np.maximum.accumulate(El,0);ys=(np.arange(HT)+.5)/HT*V
light=np.zeros((HT,W),np.float32);dist=np.ones((HT,W),np.float32);line=np.zeros((HT,W),np.float32);col=np.arange(W)
for r,y in enumerate(ys):
    idx=(M>=y).argmax(0);ok=M[-1]>=y;p=np.maximum(idx-1,0);e0=El[p,col];e1=El[idx,col];f=np.clip((y-e0)/np.where(np.abs(e1-e0)<1e-6,1,e1-e0),0,1);z=Z[p]*(1-f)+Z[idx]*f
    light[r]=np.where(ok,Li[p,col]*(1-f)+Li[idx,col]*f,0);dist[r]=np.where(ok,np.clip((z-4.2)/12.8,0,1)*.8,1)
    h=y*z+cam;st=.085;q=np.abs((h/st)%1-.5)*2;line[r]=np.where(ok,np.clip((q-.80)/.12,0,1),0)
img=np.stack([light,dist,line],-1)[::-1];img=img.reshape(HT//2,2,W//2,2,3).mean((1,3))
Image.fromarray((img*255).astype(np.uint8)).save('/home/claude/one/range.jpg',quality=88,subsampling=0)
json.dump([[int(y),round(float(v),4)] for y,v in zip(Y,az)],open('/tmp/az.json','w'));print(open('/tmp/az.json').read())
