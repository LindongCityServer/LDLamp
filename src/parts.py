from math import *
from pathlib import Path
import json,math,numpy as np
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parents[1]
keys=['steel','ink','led','blue']
colors=['bfc5c9','343c46','fff0bf','104376']
RGB=np.array([list(bytes.fromhex(v)) for v in colors],float)
I=np.eye(3)
def rx(a):return np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
def ry(a):
 a=radians(a)
 return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
def rz(a):
 a=radians(a)
 return np.array([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]])
# Centres in mm, measured from the pole axis. The adjacent cell centre is 1000.
def model(t):
 p=[]
 def b(c,d,a=0,l=False):p.append((np.array(c,float),np.array(d,float),a,l))
 def run(xy,w,d):
  for (x,y),(u,v) in zip(xy,xy[1:]):
   b(((x+u)/2,(y+v)/2,0),(hypot(u-x,v-y)+9,w,d),degrees(atan2(v-y,u-x)))
 def lamp(x,y,L,W,theta):
  def at(u,v,w,h,d,l=False,delta=0):
   b(np.array([x,y,0])+rz(theta)@[u,v,0],(w,h,d),theta+delta,l)
  if t=='B':
   at(75,0,168,80,129)
   at(233,5,281,60,232)
   at(359,7,95,42,190)
   at(404,6,51,28,134)
   at(239,-32,236,21,208,True)
   return
  at(101,0,216,82,126)
  at(311,5,367,60,232)
  at(477,7,131,42,190)
  at(529,6,81,28,134)
  at(328,-32,307,21,208,True)
 if t=='P':b((0,500,0),(280,1000,280))
 if t in 'AB':
  # Shanghai A.4.3-11. Socket datum at 140 mm, 1500 mm to insertion.
  b((161,500,0),(54,98,108))
  pts=[(140+1500*(763-u)/548,500+1500*(384-v)/548) for u,v in [(763,384),(661,377),(568,350),(487,308),(412,263),(326,229),(258,211),(215,205)]]
  if t=="B":pts=pts[:5]+[(1255,893)]
  for aa,bb in zip(pts,pts[1:]):run([aa,bb],76,76)
  if t=="B":lamp(1215,877,430,232,15)
  else:lamp(1410,946,570,232,9)
 if t=='C':
  b((147,419,0),(57,387,158))
  run([(134,315),(255,577),(432,772),(697,880),(1180,961),(1450,1005)],79,111)
  run([(153,330),(198,148),(340,132),(386,245),(297,293)],46,68)
  b((293,547,0),(455,138,105),47)

  def case(u,v,L,h,W,lit=False,tilt=0):
   b(np.array([1118.,949.,0])+rz(9.1)@[u,v,0],(L,h,W),9.1+tilt,lit)
  case(411,5,692,69,244)
  case(243,-10,348,78,274)
  case(772,6,110,49,203)
  case(819,4,58,32,132)
  for n in (0,1):case(491+n*185,-38,178,29,186,True,-4+8*n)
 if t!='P':
  # Vertical controller. Rigid socket pad seats into the inclined back cover.
  x0,y0,ang,u,h={'A':(1410,946,9,106,41),'B':(1215,877,15,78,41),'C':(1118,949,9.1,199,39.5)}[t]
  point=np.array([x0,y0,0])+rz(ang)@[u,h,0]
  top=point[1]+14
  b((point[0],top-14,0),(85,28,81))
  for j,(D,Y,H) in enumerate(([(86.,0.,62.4)] if t in "AB" else [(86.,0.,18.),(80.,18.,44.4)])):
   D*=cos(pi/8)
   for yaw in (0,45,90,135):
    b((point[0],top+Y+H/2,0),(D,H,D*tan(pi/8)),yaw,'ring' if not j else 'node')
 if t=='B':
  # 865 mm beam end vs 140 mm pole face; move the entire assembly unchanged.
  for c,_,_,_ in p:c[0]+=725
  p[0]=(np.array([858.,500.,0.]),np.array([68.,126.,126.]),0,False)
 return p
parts={t:model(t) for t in 'PABC'}
names={'P':'标准杆','A':'长弧 · 立杆直装','B':'长弧 · 横杆延长','C':'回钩挑'}
# height H, root cell level is H-1-offset. 0 east,1 north,2 west,3 south.
rows=[
('SH','沿街单挑',10,'B2',1,'浦东云台路单侧照明参考'),
('SH','中央双挑',10,'B2 B0',1,'云台路双挑参考'),
('SH','高低双弯',12,'B2 B0-2',1,'主路与慢行道分层'),
('SH','主弯辅直',11,'B2 A0',1,'窄人行道侧换直挑'),
('SH','转角双向',10,'B2 B3',1,'转角双横臂思路，仅保留照明'),
('SH','丁字三向',12,'B2 B0 B3',1,'路口照明推演'),
('NJ','江北单挑',12,'A2',0,'厂前路、环山路杆高参考'),
('NJ','浦六路双挑',12,'A2 A0',0,'中央分隔带双挑参考'),
('NJ','团结圩高低臂',11,'A2 A0-2',0,'11 / 9 m 灯位关系'),
('NJ','农场河路双臂',10,'A2 B0-3',0,'10 / 7 m 灯位关系，弯臂为推演'),
('NJ','交会区三头',15,'A2 A0 A3',0,'江北新区三光源，方向按方格简化'),
('NJ','十字四向',12,'A2 A0 A1 A3',0,'路口四向照明推演'),
('SY','回钩单挑',10,'C2',1,'街路更新导则灯臂轮廓参考'),
('SY','中央双回钩',12,'C2 C0',1,'中央分隔带拼装'),
('SY','高低双回钩',12,'C2 C0-2',1,'街路更新导则第 27 页参考'),
('SY','主钩辅直',12,'C2 A0-3',1,'主路与辅路分层'),
('SY','转角错层',11,'C2 C3-1',1,'转角两向分层照明推演'),
('SY','丁字回钩',12,'C2 C0 C3',1,'路口三向照明推演'),
('MX','杭州高低双叉',10,'B2 A0-2',0,'康园路 10 / 8 m 分层参考'),
('MX','街角长短挑',9,'A2 B3',0,'窄街支路转角'),
('MX','桥头错层',12,'B2 C0-2',1,'主桥和步行侧两种轮廓'),
('MX','分岔侧向补光',11,'A2 A0 B3-2',0,'主线双挑，支路补光'),
('MX','广场四向',12,'B2 B0 B1 B3',1,'广场中柱四向'),
('MX','两轴分层',12,'C2 C0 A1-2 A3-2',1,'上层双回钩，下层双直挑')]
data={};scenes={};info={};mesh={}
def assembly(H,s,col):
 obs=[];compact=[]
 def put(t,level,d=0):
  for c,size,a,led in parts[t]:
   pos=ry(d*90)@c+[0,level*1000,0]
   node=isinstance(led,str)
   n='pole' if t=='P' else 'arm_'+t+('_4g' if node else '')
   i=0 if node else 2 if led else col
   yrot=d*90+(a if node else 0);a=0 if node else a
   obs.append((n,pos,size,i,ry(yrot)@rz(a)))
   compact.append([n,i,*pos.round(4).tolist(),*size.round(4).tolist(),0,yrot,a])
 for j in range(H):put('P',j)
 for q in s.split():put(q[0],H-1-int(q[3:] or '0'),int(q[1]))
 return obs,compact
for ix,(city,name,H,s,col,note) in enumerate(rows):
 k=city+'-%02d'%(ix%6+1)
 scenes[k],mesh[k]=assembly(H,s,col)
 info[k]=(H,s,col)
 steps='，'.join('第'+str(H-int(q[3:] or '0'))+'格向'+'东北西南'[int(q[1])]+'装 '+q[0] for q in s.split())
 data[k]=dict(name=name,source=note,dims=f'杆 {H} m　共 {H+len(s.split())} 块　'+['银灰','炭黑'][col],note=f'从下往上叠 {H} 个 P。{steps}。A 斜直挑，B 浅弯挑，C 回钩挑。每盏均带灰色 4G 单灯控制器外形。杆高为搭建值，灯臂长度与灯壳按通用件简化。',angle=42 if '3' in [q[1] for q in s.split()] and len(s.split())==2 else -32 if len(s.split())>2 else -23,el=22 if ix%6>=4 else 8)
if __name__=='__main__':
 print({k:len(v) for k,v in parts.items()})
 print(list(data))



