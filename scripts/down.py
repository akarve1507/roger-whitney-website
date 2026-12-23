import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=960,1200;m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',150)
for i,t in enumerate(['for each','student:','  teach','  listen','  repeat']): d.text((78,150+i*180),t,font=f,fill=255)
a=np.asarray(m).astype(np.float32)/255;Y,X=np.mgrid[0:H,0:W].astype(np.float32)
t=1-a*(.86-.22*(X/W)-.10*np.sin(Y/90));b=np.clip(cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5)/16,0,1)
# at night the letters are the light
cv2.imwrite('/home/claude/one/down.jpg',(np.dstack([b,a,t])*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
