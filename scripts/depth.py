import json,numpy as np,cv2
from scipy.interpolate import LinearNDInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
W,H=240,300
im=cv2.imread('/home/claude/one/portrait.jpg');m=cv2.resize(im[:,:,1],(W,H),interpolation=cv2.INTER_AREA)/255.;M=m>.5
lm=np.array(json.load(open('/tmp/fm/lm.json')));x,y,z=lm[:,0]*W,lm[:,1]*H,-lm[:,2]*W
def solve(rhs,fix,val,inside):
    idx=-np.ones((H,W),int);un=inside&~fix;idx[un]=np.arange(un.sum());I=[];J=[];V=[];b=np.zeros(un.sum())
    for r,c in zip(*np.nonzero(un)):
        k=idx[r,c];n=0
        for dr,dc in((0,1),(0,-1),(1,0),(-1,0)):
            rr,cc=r+dr,c+dc
            if rr<0 or rr>=H or cc<0 or cc>=W: continue
            n+=1
            if un[rr,cc]: I.append(k);J.append(idx[rr,cc]);V.append(-1)
            else: b[k]+=val[rr,cc] if inside[rr,cc] else 0
        I.append(k);J.append(k);V.append(n);b[k]+=rhs[r,c]
    s=spsolve(coo_matrix((V,(I,J)),shape=(len(b),)*2).tocsr(),b);o=val.copy();o[un]=s;return o
z0=np.zeros((H,W));p=solve(np.ones((H,W)),np.zeros((H,W),bool),z0,M);inf=np.sqrt(np.maximum(p,0)*2);inf*=62/inf.max()   # round body
keep=np.ones(len(x),bool)
for i in range(len(x)):
    d=np.hypot(x-x[i],y-y[i])
    if np.any((d<4.5)&(z>z[i]+8)): keep[i]=False
x,y,z=x[keep],y[keep],z[keep];print('points',keep.sum())
hull=cv2.convexHull(np.stack([x,y],1).astype(np.float32));hm=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(hm,hull.astype(int),1);hm=cv2.erode(hm,np.ones((3,3),np.uint8),iterations=3).astype(bool)&M
Y,X=np.mgrid[0:H,0:W];f=LinearNDInterpolator(np.stack([x,y],1),z)(X,Y);f=np.where(np.isnan(f),0,f)
# a round head, with the features of the face carved into it
md=np.median(f[hm]);hf=hm.astype(np.float32);f0=np.where(hm,f-md,0).astype(np.float32);f0=cv2.GaussianBlur(f0,(0,0),1.6)/np.maximum(cv2.GaussianBlur(hf,(0,0),1.6),.05)
low=cv2.GaussianBlur(f0*hf,(0,0),24)/np.maximum(cv2.GaussianBlur(hf,(0,0),24),1e-3);det=np.clip(f0-low,-14,20)
d=cv2.distanceTransform(hm.astype(np.uint8),cv2.DIST_L2,5);w=np.clip(d/22,0,1);w=w*w*(3-2*w);md2=cv2.distanceTransform(M.astype(np.uint8),cv2.DIST_L2,5);w=w*np.clip(md2/9,0,1)
h=np.where(M,inf+det*w*1.25,0);h=np.maximum(h,0);h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.3)*M
# shoulders lie further back than the head
yy=np.clip((Y-190)/75,0,1);yy=yy*yy*(3-2*yy);h=h*(1-.34*yy)
print('depth',h.max(),'face range',f[hm].min(),f[hm].max());np.save('/tmp/fm/h.npy',h)
full=cv2.resize(h.astype(np.float32),(480,600),interpolation=cv2.INTER_CUBIC);cv2.imwrite('/home/claude/one/depth.png',np.clip(full/100*255,0,255).astype(np.uint8))
gx=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,1,0)/8;gy=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,0,1)/8;n=1/np.sqrt(1+gx**2+gy**2);sh=np.clip((-gx*.5-gy*.4+1)*n*.75,0,1)
cv2.imwrite('/tmp/fm/d.png',np.hstack([cv2.resize((h/ h.max()*255).astype(np.uint8),(480,600)),cv2.resize((sh*255).astype(np.uint8),(480,600))]))
