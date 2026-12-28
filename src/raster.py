from parts import *
from PIL import ImageFilter,ImageFont
import cv2
from functools import lru_cache
cv2.setNumThreads(1)
def view(k,w,h,az=None,el=None,scale=None,ss=2,shade=True):
 d=data[k];az=d['angle'] if az is None else az;el=d['el'] if el is None else el
 objs=scenes[k];R=rx(radians(el))@ry(az);R[1]*=-1
 P=np.array([b[1] for b in objs])@R.T
 B=R@np.array([b[4] for b in objs])*np.array([b[2] for b in objs])[:,None,:]
 hd=abs(B).sum(2)/2
 lo=(P-hd).min(0);hi=(P+hd).max(0)
 S=min((w-12)/(hi[0]-lo[0]),(h-12)/(hi[1]-lo[1]))
 if scale is not None:S=min(S,scale)
 origin=np.array([w/2,h-6,0])-np.array([(hi[0]+lo[0])/2,hi[1],0])*S
 if k.startswith('T'):origin[1]=(h-(hi[1]+lo[1])*S)*.5
 S=scale;origin=np.array([w*.5,h*.5,0])-R@d["target"]*S
 P=(P*S+origin)*ss;B*=S*ss
 W,H=w*ss,h*ss
 depth=np.full((H,W),-1e7,np.float32)
 pixels=np.zeros((H,W,4),np.uint8)
 for p,F,b in zip(P,B,objs):
  Ns=R@b[4]
  for a in range(3):
   if abs(Ns[2,a])<1e-6:continue
   sg=1 if Ns[2,a]>0 else -1
   u,v=F[:,(a+1)%3],F[:,(a+2)%3];q=p+(F[:,a]*sg-u-v)*.5
   x0,y0=np.maximum(np.floor(q+u.clip(max=0)+v.clip(max=0))[:2].astype(int),[0,0])
   x1,y1=np.minimum(np.ceil(q+u.clip(min=0)+v.clip(min=0))[:2].astype(int),[W,H])
   if x0>=x1 or y0>=y1:continue
   x=np.arange(x0,x1,dtype=np.float32)+.5-q[0];y=(np.arange(y0,y1,dtype=np.float32)+.5-q[1])[:,None]
   det=u[0]*v[1]-u[1]*v[0]; U=(x*v[1]-y*v[0])/det; Vv=(y*u[0]-x*u[1])/det
   Z=q[2]+U*u[2]+Vv*v[2];zz=depth[y0:y1,x0:x1]
   m=(U>=0)&(Vv>=0)&(U<=1)&(Vv<=1)&(Z>zz)
   if b[0]=='shaft' and a==0:continue
   if not m.any():continue
   zz[m]=Z[m]
   norm=Ns[:,a]*sg
   fac=.63+.53*max(0,norm@[-.70,-.59,.41])+.14*max(0,norm@[.85,-.4,-.15])+.08*norm[2]-.13*norm[1]
   spec=(max(0,norm@[-.78,-.17,.595])**14)*25+max(0,norm@[.69,-.12,.71])**22*29
   if keys[b[3]] in ('stop','go','led','sun','ivory','ceramic','opal'):fac=1.02;spec=0
   if b[3]==0:fac=.79*fac+.18;spec*=.22
   col=RGB[b[3]]*fac+spec
   if b[0]=="led" and a==1 and sg==-1:col=np.array([255,244,203])
   pixels[y0:y1,x0:x1][m]=[*np.clip(col,0,255).astype('uint8'),255]
 if shade:
  y,x=np.where(pixels[:,:,3]>0)
  if len(x):
   z=depth[y,x];ao=np.zeros_like(z)
   for rad in [ss,ss*3,ss*7]:
    for dx,dy in [(0,1),(1,0),(0,-1),(-1,0),(-1,1),(1,1),(-1,-1),(1,-1)]:
     dz=(depth[np.clip(y+dy*rad,0,H-1),np.clip(x+dx*rad,0,W-1)]-z)/rad
     ao+=((dz>.75)&(dz<16))*.019
   pixels[y,x,:3]=(pixels[y,x,:3].astype(float)*(1-ao[:,None])).clip(0,255).astype('uint8')
 canvas=Image.new('RGBA',(W,H))
 if not k.startswith('T'):
  cx,cy=(origin[:2]*ss).round().astype(int)
  rad=max(7*ss,min(500*S*ss,W//5));a=min(int(rad*2.4),W//2)
  shadow=Image.new('RGBA',(2*a,2*a))
  for r,A in [(1.7,26),(.78,56)]:
   w1=rad*r;h1=max(w1*.18,ss*2)
   ImageDraw.Draw(shadow).ellipse((a-w1,a-h1,a+w1,a+h1),fill=(24,43,66,A))
  canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(float(max(1,rad*.12)))),(int(cx-a),int(cy-a)))
 canvas.alpha_composite(Image.fromarray(pixels))
 return canvas.resize((w,h),Image.Resampling.LANCZOS)
