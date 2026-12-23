"""42 bright stars, one for each year at SDSU, scattered at random. No lines."""
import numpy as np
from PIL import Image
rng=np.random.default_rng(19);S=[]
def free(x,y):
    if abs(x)<.25 and y<.585: return False          # his portrait
    if x<-.37 and y<.475: return False              # his name and details
    return True
while len(S)<42:
    x,y=rng.uniform(-.80,.40),rng.uniform(.10,.655)
    if not free(x,y): continue
    gap=.026 if rng.random()<.35 else .050          # some sit close together, as real stars do
    if all(np.hypot(x-a,y-b)>gap for a,b in S): S.append((x,y))
W,H=3200,1400;A0,A1,V=-1.,.6,.70;X,Y=np.meshgrid(A0+(np.arange(W)+.5)/W*(A1-A0),V*(1-(np.arange(H)+.5)/H))
star=np.zeros((H,W));best=np.full((H,W),9.);idx=np.zeros((H,W))
big=np.clip(.62+rng.exponential(.34,42),.62,1.9)
for i,(a,b) in enumerate(S):
    a=np.arctan(a);d=np.hypot(X-a,Y-b);r=.00092*big[i];star=np.maximum(star,np.clip(1.15-d/r,0,1)*min(1,.55+.35*big[i])+.20*np.exp(-(d/(r*2.4))**1.5))
    if big[i]>1.25:
        fx=np.exp(-np.abs(X-a)/(r*3.6))*np.exp(-(np.abs(Y-b)/.0005)**2)+np.exp(-np.abs(Y-b)/(r*3.6))*np.exp(-(np.abs(X-a)/.0005)**2);star=np.maximum(star,fx*.34)
    m=d<best;best[m]=d[m];idx[m]=(i+.5)/42
im=np.stack([np.clip(star,0,1),idx,np.zeros((H,W))],-1);Image.fromarray((im*255).astype(np.uint8)).save('/home/claude/one/years.png',optimize=True);print(len(S),sum(big>1.25))
