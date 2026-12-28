"""Extended arms and utility bars. All dimensions in mm."""
from parts import *
import csv
# (lamp, outward cardinal, level from ground, number of extension cells)
rows_jg=[
('上海 · 转角双横杆',10,0,[('B',2,10,0),('B',3,10,0)],[(2,7,5),(3,6,4)],42,15),
('南京 · 双层长横杆',12,0,[('A',2,12,0)],[(2,8,4),(2,7,4)],-23,9),
('沈阳 · 高低回钩',12,1,[('C',2,12,0),('C',0,10,0)],[(2,7,5),(0,5,2)],-22,9),
('上海 · 双向共杆',10,1,[('B',2,10,0),('B',0,10,0)],[(2,7,4),(0,7,4)],-17,7),
('南京 · 丁字三灯',15,0,[('A',2,15,0),('A',0,15,0),('A',3,15,0)],[(2,8,5),(2,7,5),(3,7,4)],34,19),
('沈阳 · 路口错层',11,1,[('C',2,11,0),('C',3,10,0)],[(2,7,5),(3,6,3)],42,12)]
def side(d):return '东北西南'[d]
def build():
 records=[]
 for i,(title,H,col,heads,bars,az,el) in enumerate(rows_jg):
  k=f'JG-{i+1:02d}'
  obs,compact=assembly(H,'',col)
  used=set()
  def put(g,c,s,d,j,a=0,spin=0):
   pos=ry(90*d)@np.array(c,float)
   obs.append((g,pos,np.array(s,float),j,ry(90*d+spin)@rz(a)))
   compact.append([g,j,*pos.round(5).tolist(),*s,0,d*90+spin,a])
  def beam(d,l,n,ext=False):
   assert 0<l<=H
   for r in range(1,n+1):
    assert (d,l,r) not in used
    used.add((d,l,r))
    for x,w,t in [(0,1000,103.125),(0,1756.25,98.75)]:
     put('arm_extend' if ext else 'beam',(1000*r+x,l*1000-500,0),(w,t,t),d,col)
  for t,d,l,n in heads:
   beam(d,l,n,True)
   assert (d,l,n+1) not in used
   used.add((d,l,n+1))
   for c,s,a,led in parts[t]:
    node=isinstance(led,str)
    put('arm_'+t+('_4g' if node else ''),c+[1000*n,1000*(l-1),0],s,d,0 if node else 2 if led else col,0 if node else a,a if node else 0)
  for d,l,n in bars:beam(d,l,n)
  scenes[k]=obs;mesh[k]=compact;info[k]=(H,'',col)
  L='、'.join(f'{side(d)}{l}层 '+('H×'+str(n)+' + ' if n else '')+t for t,d,l,n in heads)
  B='、'.join(f'{side(d)}{l}层 H×{n}' for d,l,n in bars)
  count=H+len(used)
  data[k]=dict(name=title,source='炭黑 · Axis 横杆' if col else '冷银灰 · Axis 横杆',dims=f'杆 {H} m　合计 {count} 块',note=f'从下往上叠 P × {H}。照明臂装在{L}。设备横杆装在{B}。H 为侧放 P，可逐块刷色。每盏自带灰色 4G 圆头。层号从 1 开始，长度为展示选值。',angle=az,el=el)
  records.append([k,title,H,count,len(obs),L,B])
 return records
def render():
 import draw as b
 from draw import canvas,tx,paste,panel,save,ink,quiet,accent,rust
 rows=build()
 with (root/'joint.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['编号','场景','杆高 m','含横杆总块数','长方体总数（按图）','照明臂及延长段','设备横杆']);w.writerows(rows)
 canvas('多杆合一  /  六种路口横杆','上层独立照明    ·    中层预留挂载    ·    每节横杆 1 m','03     /     CROSSARMS',2470)
 for i,(k,title,H,count,_,L,B) in enumerate(rows):
  x=73+i%3*938;y=255+i//3*1050
  panel(x,y,913,1028,'#dee6e8' if info[k][2] else '#829cae')
  tx(x+33,y+35,k,29,accent,True);tx(x+171,y+27,title,39,ink,True)
  tx(x+870,y+36,f'{H} m  /  {count} 块',24,quiet,True,'rt')
  paste(k,x+37,y+108,835,748)
  panel(x+34,y+881,842,2,'#abbfbe')
  tx(x+34,y+913,'灯臂    '+L,26,ink,True)
  tx(x+34,y+970,'横杆    '+B,25,quiet)
 save('combined','银灰和炭黑均用 Axis 侧放 P 作为 H。格数从地面第 1 层起算，图中为组合示例，未挂装信号灯或标牌。')
 canvas('灯头出挑  /  逐格加长','同尺正面    ·    每条竖线相距 1 米    ·    银灰喷塑漆','04     /     REACH',1650)
 for i,t in enumerate('ABC'):
  x=73+i*938
  panel(x,267,913,1210,'#97afbe' if i%2==0 else '#a5bbc3')
  tx(x+42,310,t+'    '+names[t],41,ink,True)
  for n in range(3):
   if t=='C':
    if n==1:
     tx(x+50,833,'回钩直接抱杆',46,ink,True);tx(x+50,944,'下方装独立设备横杆，避免遮挡回钩。',31,quiet)
    continue
   y=396+n*348
   for z in range(5):
    xx=x+62+z*191
    panel(xx,y,1,249,'#afc2c8')
    tx(xx,y+253,str(z)+' m',20,quiet,False,'mt')
   # front, orthographic. Crop to one pole segment and move the socket.
   seq=assembly(1,t+'0',0)[0];key='Treach'
   a=[seq[0]]+[(g,c+[1000*n,0,0],s,j,R) for g,c,s,j,R in seq[1:]]
   for r in range(n):
    for u,w,h in [(0,1000,103.125),(-689.0625,378.125,98.75),(689.0625,378.125,98.75)]:
     a.append(('beam',np.array([(r+1)*1000+u,500,0]),np.array([w,h,h]),0,I))
   scenes[key]=a;data[key]=data['JG-01']
   p=b.view(key,890,248,0,0,scale=.191,ss=2)
   X=max(c[0]+abs(M[0]*d).sum()/2 for g,c,d,j,M in a)
   xx=round(x+62-445+(X-125)*.191/2)
   b.im.paste(p,(xx,y),p)
   tx(x+56,y-4,'直接安装' if n==0 else f'延长 {n} 格',23,accent,True)
   tx(x+850,y-20,f'至灯端 {X/1000:.2f} m',24,quiet,True,'rt')
 save('reach','出挑从立杆中心量到灯具最外缘。仅 Axis 版以细横杆加长 A、B。双灯面采用不同倾角，Lite 只表现发光材质。')
