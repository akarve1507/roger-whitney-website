import cv2,numpy as np
im=cv2.imread('/home/claude/roger-whitney-website/data/original-site/Roger2.jpg');h,w=im.shape[:2];S=6
big=cv2.resize(im,(w*S,h*S),interpolation=cv2.INTER_CUBIC);big=cv2.bilateralFilter(big,9,28,9)
m=np.full((h*S,w*S),cv2.GC_PR_BGD,np.uint8)
def P(p):return (np.array(p)*S).astype(np.int32)
# probable subject, sure subject, sure background
cv2.fillPoly(m,[P([(18,48),(20,30),(28,16),(44,9),(66,9),(82,18),(92,34),(101,54),(104,66),(98,78),(97,104),(88,122),(112,126),(114,142),(0,142),(2,128),(22,116),(30,100),(24,76)])],cv2.GC_PR_FGD)
cv2.fillPoly(m,[P([(26,50),(26,32),(34,20),(48,14),(64,14),(77,22),(86,36),(93,56),(94,78),(90,100),(80,116),(60,124),(40,118),(34,96),(30,70)])],cv2.GC_FGD)
cv2.fillPoly(m,[P([(4,138),(26,120),(44,122),(66,128),(100,130),(108,141),(3,141)])],cv2.GC_FGD)
m[:5*S]=cv2.GC_BGD;m[:100*S,:12*S]=cv2.GC_BGD;m[:112*S,106*S:]=cv2.GC_BGD
b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(big,m,None,b,f,8,cv2.GC_INIT_WITH_MASK)
a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8)
a=cv2.GaussianBlur(cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((13,13))),(0,0),5).astype(np.float32)/255;a=np.clip((a-.3)/.4,0,1)
g=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
g=cv2.GaussianBlur(g,(0,0),2.2)
cl=cv2.createCLAHE(1.6,(4,4)).apply((g*255).astype(np.uint8)).astype(np.float32)/255;g=.45*g+.55*cl
lo,hi=np.percentile(g[a>.5],[3,98]);g=np.clip((g-lo)/(hi-lo),0,1)**.8
t=g*a+(1-a)
# fit 4:5 with air above
H,Wd=t.shape;W2=int(H*1.04*.8);
out=np.ones((int(H*1.04),max(W2,Wd)),np.float32);out[-H:,(out.shape[1]-Wd)//2:(out.shape[1]-Wd)//2+Wd]=t
al=np.zeros_like(out);al[-H:,(out.shape[1]-Wd)//2:(out.shape[1]-Wd)//2+Wd]=a
o=cv2.merge([np.zeros_like(out),al,out]);o=cv2.resize(o,(640,800),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('/home/claude/one/portrait.png',np.clip(o*255,0,255).astype(np.uint8))
t=np.clip(o[...,2],0,1);H,W=t.shape;K=2.0;t2=cv2.resize(t,None,fx=K,fy=K);yy,xx=np.mgrid[0:t2.shape[0],0:t2.shape[1]]
N=98;ph=(yy/t2.shape[0]*N+.0)%1;d=np.abs(ph-.5)*2;th=1-(1-t2)**.8*.92;e=np.clip((d-(1-th*1.0))/.12+.5,0,1);th=(1-t2)**.9*.95;e=np.clip((th-d)/.14+.5,0,1)*(th>.03)
cv2.imwrite('/tmp/eng.png',np.hstack([(t2*255),(1-e)*255]).astype(np.uint8))

cv2.imwrite('/tmp/cmp.png',np.hstack([cv2.resize(im,(800,996),interpolation=cv2.INTER_CUBIC),cv2.cvtColor(cv2.resize(cv2.imread('/tmp/eng.png',0)[:, :],(1600,1000))[:996],cv2.COLOR_GRAY2BGR)]))
