"""The portrait: tone (R), subject (G), depth inside the outline (B). The outline is traced by hand from the photo's brightness."""
import cv2,numpy as np
from PIL import Image
from scipy.interpolate import splprep,splev
from skimage.restoration import denoise_tv_chambolle
im=cv2.imread('/home/claude/roger-whitney-website/data/original-site/Roger2.jpg');h,w=im.shape[:2];S=9
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
def curve(p,n=400,s=1.2):
    p=np.array(p,float);t,_=splprep(p.T,s=s,k=3);return np.stack(splev(np.linspace(0,1,n),t),1)
neck=curve([(0,125.6),(10,121),(20,116.6),(27,113.7),(31.6,111.6),(34.1,108.5),(35,103.5),(35,97),(34.3,90),(32.9,84.3),(30.6,80)],s=.6)
skull=curve([(30.6,80),(27.6,76.8),(24.4,73),(22.1,68.6),(21,63.8),(20.6,59),(20.3,54.5),(19.9,50),(19.7,45),(19.9,39),(20.7,33.5),(22.6,28.6),(25.8,24.2),(30.2,20.2),(35.6,16.8),(42,14),(49.5,12),(59.5,11.1),(69.5,12.6),(78.4,16.7),(85.4,22.4),(90.4,29.2),(93.6,37),(95.1,44.5),(95.6,51)],1000,.5)
face=curve([(95.5,51),(97.4,53.6),(100.2,55.4),(100.6,58),(98.6,61.3),(96.4,65),(95.2,70),(95,76),(95.5,82),(96.1,88),(96.2,94),(96.4,100),(97.1,105.5),(97.3,110.5),(96.2,115),(94.6,118.6)],500,.8)
shirt=curve([(94.6,118.6),(97.4,119.4),(102,119.9),(107,120.9),(114,123)],150,.2)
P=np.vstack([neck,skull,face,shirt,[(114.5,150),(-1,150)]])
K=4;big=np.zeros((h*S*K//2,w*S*K//2),np.uint8);cv2.fillPoly(big,[np.round((P+.0)*S*K/2*16).astype(np.int32)],255,cv2.LINE_AA,4)
a=cv2.resize(big,(w*S,h*S),interpolation=cv2.INTER_AREA).astype(np.float32)/255
# the shine on his head takes the tone of the skin around it
spot=np.zeros((h,w),np.uint8);cv2.ellipse(spot,(71,20),(11,9),20,0,360,255,-1);fixed=cv2.inpaint(g,spot,5,cv2.INPAINT_TELEA);sf=cv2.GaussianBlur(cv2.erode(spot,np.ones((3,3)))/255.,(0,0),1.2);g=np.clip(g*(1-sf)+cv2.GaussianBlur(fixed,(0,0),1.6)*sf,0,255).astype(np.uint8)
# the shadow and bright fold on his neck take the tone of the neck beside them
nk=np.zeros((h,w),np.uint8);cv2.fillPoly(nk,[np.array([(67,122),(72,120),(81,120),(83,125),(83,134),(81,141),(66,141)])],255)
tone=np.convolve(np.pad([g[r,54:65].mean() for r in range(h)],8,mode='edge'),np.ones(17)/17,'valid')
xs=np.arange(w);skin=tone[:,None]*(1-.16*np.clip((xs-64)/20.,0,1)[None,:]**1.4);sn=np.clip(cv2.GaussianBlur(nk/255.,(0,0),1.1)*1.15,0,1);sn[:,85:]=0;sn[:119]=0;g=np.clip(g*(1-sn)+skin*sn,0,255).astype(np.uint8)
# clean the photo first, then enlarge it
f=g.astype(np.float32)/255;f=.5*f+.5*denoise_tv_chambolle(f,weight=.03).astype(np.float32)
# enlarge in steps; at each step edges are drawn along their own direction, then checked against the photo so nothing is invented
def crisp(x,n,sg,st,bl):
    for _ in range(n):
        u8=np.clip(x*255,0,255).astype(np.float32);e=cv2.cornerEigenValsAndVecs(u8,int(sg)|1,3).reshape(x.shape+(3,2));ex,ey=e[...,1,0],e[...,1,1]
        xx=cv2.Sobel(u8,cv2.CV_32F,2,0,ksize=sg|1);xy=cv2.Sobel(u8,cv2.CV_32F,1,1,ksize=sg|1);yy=cv2.Sobel(u8,cv2.CV_32F,0,2,ksize=sg|1)
        v=ex*ex*xx+2*ex*ey*xy+ey*ey*yy;k=np.ones((st,st),np.uint8);x=x*(1-bl)+np.where(v<0,cv2.dilate(x,k),cv2.erode(x,k))*bl
        x=cv2.GaussianBlur(x,(0,0),.8)
    return x
def true(x,ref,n=6):
    for _ in range(n): x=x+cv2.resize(ref-cv2.resize(x,(ref.shape[1],ref.shape[0]),interpolation=cv2.INTER_AREA),(x.shape[1],x.shape[0]),interpolation=cv2.INTER_CUBIC)*.8
    return x
t=cv2.resize(f,(w*3,h*3),interpolation=cv2.INTER_CUBIC);t=true(crisp(t,3,5,3,.45),f);t=crisp(t,1,5,3,.3)
m3=t.copy();t=cv2.resize(t,(w*S,h*S),interpolation=cv2.INTER_CUBIC);t=true(crisp(t,4,7,3,.45),m3,3);t=cv2.bilateralFilter(t.astype(np.float32),13,.07,7);t=cv2.GaussianBlur(t,(0,0),S*.16)
# tones near the outline come from inside it, so the wall never shows through
core=cv2.erode((a>.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*S+1,2*S+1)))
core[int(h*S)-S*3:,:]=(a[int(h*S)-S*3:,:]>.5)
glasses=np.zeros_like(core);cv2.rectangle(glasses,(int(92*S),int(52.5*S)),(int(101*S),int(63*S)),1,-1);core|=(glasses&(a>.5))
ring=((a>.002)&(core==0)).astype(np.uint8);sm=cv2.resize((np.clip(t,0,1)*255).astype(np.uint8),None,fx=1/3,fy=1/3,interpolation=cv2.INTER_AREA);rs=cv2.resize(cv2.dilate(ring,np.ones((7,7))),(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
fill=cv2.resize(cv2.inpaint(sm,rs,9,cv2.INPAINT_TELEA),(w*S,h*S),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
soft=cv2.GaussianBlur(core.astype(np.float32),(0,0),S*.5);t=t*soft+fill*(1-soft)
cl=cv2.createCLAHE(1.5,(4,4)).apply((np.clip(t,0,1)*255).astype(np.uint8)).astype(np.float32)/255;t=.45*t+.55*cl
lo,hi=np.percentile(t[a>.5],[3,98]);t=np.clip((t-lo)/(hi-lo),0,1)**.8;t=np.clip(t+.55*(t-cv2.GaussianBlur(t,(0,0),S*.8))+.30*(t-cv2.GaussianBlur(t,(0,0),S*3.2)),0,1)
# smooth skin on the forehead, cheek and neck; eyes, glasses and beard stay sharp
sk=np.zeros((h*S,w*S),np.uint8);[cv2.fillPoly(sk,[(np.array(q)*S).astype(np.int32)],255) for q in ([(44,8),(90,8),(99,30),(97,49),(84,53),(66,53),(56,56),(44,53),(42,40)],[(48,64),(59,66),(59,76),(52,80),(47,72)],[(40,112),(47,111),(56,117),(68,123),(82,124),(81,142),(50,142),(36,122)])]
sk=cv2.GaussianBlur(sk.astype(np.float32)/255,(0,0),S*1.5);t=t*(1-sk)+cv2.GaussianBlur(t,(0,0),S*2.2)*sk
t=np.where(t>.76,.76+.20*(1-np.exp(-(t-.76)/.20)),t)   # the brightest skin still carries lines
pad=cv2.copyMakeBorder((a>.5).astype(np.uint8),0,S*8,S*8,S*8,cv2.BORDER_REPLICATE);dist=cv2.distanceTransform(pad,cv2.DIST_L2,5)[:h*S,S*8:S*8+w*S]/S;inner=np.clip(dist/3.,0,1)
H,Wd=t.shape;hh=int(H*1.04);ww=max(int(hh*.8),Wd)
def seat(x,v):
    o=np.full((hh,ww),v,np.float32);x0=(ww-Wd)//2;o[-H:,x0:x0+Wd]=x
    o[-H:,:x0]=x[:,:1]; o[-H:,x0+Wd:]=x[:,-1:]
    return o
T=seat(t*a+(1-a),1.);A=seat(a,0.);B=seat(inner,0.)
o=cv2.resize(np.dstack([T,A,B]),(960,1200),interpolation=cv2.INTER_AREA)
Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save('/home/claude/one/portrait.jpg',quality=92,subsampling=0)
c=(np.clip(o,0,1)*255).astype(np.uint8);v=cv2.resize(im,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC);cv2.polylines(v,[np.round(P*8*16).astype(np.int32)],True,(0,0,255),2,cv2.LINE_AA,4)
Image.fromarray(np.hstack([cv2.resize(cv2.cvtColor(v,cv2.COLOR_BGR2RGB),(960,1200)),np.dstack([c[...,0]]*3),np.dstack([c[...,2]]*3)])).resize((1920,800)).save('/tmp/p.jpg')
