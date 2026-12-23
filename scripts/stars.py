import numpy as np
from PIL import Image
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(5);P=np.array([(-.72,.40),(-.55,.452),(-.36,.525),(-.17,.585),(0,.603),(.14,.585),(.245,.49),(.318,.372)])
s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];cs=CubicSpline(s,P);u=np.linspace(0,s[-1],42);u[1:-1]+=np.random.default_rng(3).uniform(-.006,.006,40);S=cs(u);tan=cs(u,1);nrm=np.stack([-tan[:,1],tan[:,0]],1);nrm/=np.linalg.norm(nrm,axis=1)[:,None]
S=S+nrm*(np.clip(rng.normal(0,.021,42),-.042,.036)*np.where(np.abs(S[:,0])<.19,.45,1))[:,None]
W,H=3200,1400;A0,A1,V=-1.,.6,.70;X,Y=np.meshgrid(A0+(np.arange(W)+.5)/W*(A1-A0),V*(1-(np.arange(H)+.5)/H))
star=np.zeros((H,W));line=np.zeros((H,W));best=np.full((H,W),9.);idx=np.zeros((H,W))
big=rng.choice([.8,.95,1.1,1.35,1.7],42,p=[.25,.3,.25,.12,.08]);big[0]=1.6;big[-1]=1.8
for i,(a,b) in enumerate(S):
    d=np.hypot(X-a,Y-b);r=.00098*big[i];star=np.maximum(star,np.clip(1.15-d/r,0,1)+.20*np.exp(-(d/(r*2.4))**1.5));
    fx=np.exp(-np.abs(X-a)/(r*5))*np.exp(-(np.abs(Y-b)/.00055)**2)+np.exp(-np.abs(Y-b)/(r*5))*np.exp(-(np.abs(X-a)/.00055)**2);star=np.maximum(star,fx*.42*(big[i]>1.3))
    m=d<best;best[m]=d[m];idx[m]=(i+.5)/42
    if i:
        p=S[i-1];q=S[i]-p;L=np.hypot(*q);t=np.clip(((X-p[0])*q[0]+(Y-p[1])*q[1])/L**2,.09,.91);dd=np.hypot(X-p[0]-t*q[0],Y-p[1]-t*q[1]);line=np.maximum(line,np.clip(1.25-dd/.00036,0,1))
im=np.stack([np.clip(star,0,1),idx,line],-1);Image.fromarray((im*255).astype(np.uint8)).save('/home/claude/one/years.png',optimize=True);print(len(S))
