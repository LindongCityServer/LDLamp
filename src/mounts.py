"""Reference render only. Reads local LD Signal RP and previously authored CN-Lamps geometry."""
import draw as b, joint, raster
from draw import canvas,tx,paste,panel,save,ink,quiet,accent,rust
from parts import *
signalRP=root.parents[1]/'LDSignal/RP'
atlas=Image.open(signalRP/'textures/blocks/ld_signal.png').convert('RGBA')
maps=root.parent/'CN-Lamps/models'
pal=Image.open(maps/'palette.png').convert('RGB')
swatches={}
def color(c):
 c=tuple(c[:3])
 if c not in swatches:
  swatches[c]=len(raster.RGB)
  raster.RGB=np.vstack([raster.RGB,c])
  raster.keys.append('stop' if c[0]>200 and c[1]<110 else 'led' if c[1]>175 and c[0]<70 else 'surface')
 return swatches[c]
def sig(k,x,level,t='round',lamp='lamp3',yaw=0):
 bones=json.loads((signalRP/('models/blocks/'+t+'.geo.json')).read_bytes())['minecraft:geometry'][0]['bones']
 M=ry(yaw)@(np.diag([1.,1.,-1.]) if yaw else I)
 for bone in bones:
  if bone['name'] not in ('body',lamp):continue
  for q in bone['cubes']:
   d=np.array(q['size']);p=np.array(q['origin'])+d/2
   def put(p,d,c):
    c0=M@((p-[0,8,0])*[62.5,62.5,-62.5]+[x,level*1000-500,1000])
    scenes[k].append(('signal',c0,d*62.5,color(c),M))
   face=q['uv'].get('north',next(iter(q['uv'].values())))
   u,v=face['uv'];w,h=face['uv_size']
   if d[2]<.1 and w>30:
    img=atlas.crop((u,v,u+w,v+h)).resize((24,24),Image.Resampling.NEAREST)
    for j in range(24):
     for i in range(24):
      c=img.getpixel((i,j))
      if c[3]>128 and max(c[:3])>100:put(p+[(i-11.5)*d[0]/24,(11.5-j)*d[1]/24,0],np.array([d[0]/24,d[1]/24,.012]),(254,50,32) if lamp=='lamp3' else (27,239,162))
   elif d[2]>.1:
    put(p,d,atlas.getpixel((int(u),int(v))))
def sign(k,id,groups,delta):
 for bone in json.loads((maps/(id+'.geo.json')).read_bytes())['minecraft:geometry'][0]['bones']:
  if bone['name'] not in groups:continue
  for q in bone['cubes']:
   d=np.array(q['size'])*62.5;c=(np.array(q['origin'])*62.5+d/2)*[-1,1,1]
   a,beta,g=q.get('rotation',[0,0,0])
   m=rz(g)@ry(-beta)@rx(radians(-a))
   R=ry(-90 if id=='NJ-26' else 0)
   scenes[k].append(('sign',R@c+delta,d,color(pal.getpixel(tuple(q['uv']['north']['uv']))),R@m))
def render():
 joint.build()
 sig('JG-01',-4000,7);sig('JG-01',-3000,6,'round','lamp5',90)
 sign('JG-02','NJ-25',('map','lettering','arrows'),[0,250,0])
 sig('JG-03',-4000,7,'left');sig('JG-03',-2000,7)
 sign('JG-04','NJ-23',('lane','arrows'),[370,-245,0])
 sig('JG-04',3000,7)
 sign('JG-05','NJ-25',('map','lettering','arrows'),[-590,750,0])
 sig('JG-05',-3000,7,'round','lamp3',90)
 sig('JG-06',-4000,7,'round');sig('JG-06',-2000,6,'left','lamp3',90)
 sign('JG-06','NJ-26',('plate','lettering','coupler','fix'),[0,-400,0])
 canvas('信号灯与指路牌  /  挂载参考','LD Lamp Lite    ×    LD Signal     /     牌面取自前期模型','05     /     MOUNTING',2410)
 texts=[('转角双向信号','西伸 5 节、南伸 4 节，中心高 6.5 / 5.5 m'),('双梁指路牌','两梁相距 1 m，牌宽 4.63 m，牌下沿 5.88 m'),('左转与圆灯','横杆中心高 6.5 m，两组灯中心相距 2 m'),('分道牌与信号','东西两臂各 4 节，牌面与信号分侧布置'),('正面指路与侧向信号','正面牌中心 7.5 m，侧臂中心 6.5 m'),('双路名牌与信号','路名牌在下，两个方向的信号分层设置')]
 for i,(name,detail) in enumerate(texts):
  k=f'JG-{i+1:02d}';x=73+i%3*938;y=248+i//3*1027
  panel(x,y,913,1004,'#e2eaeb' if info[k][2] else '#849eaf')
  tx(x+32,y+30,k,28,ink,True);tx(x+181,y+22,name,37,ink,True)
  paste(k,x+26,y+98,861,772,[43,-20,-19,-13,32,40][i],8,info[k][0]-[4,4,4,4,4,2][i])
  panel(x+33,y+900,843,2,'#798d95')
  tx(x+33,y+937,detail,27,ink,True)
 save('mounts','图示为杆上部，标高按地面算。信号取 LDSignal 外形，灯色只示意朝向。牌面为选型示意，支架节点简化。Lite 安装包不含信号灯和路牌。')
if __name__=='__main__':render()
