import draw as b, raster
from draw import canvas,tx,panel,save,ink,quiet,accent,paste
from parts import *
def render():
 canvas('漆面与轮廓  /  同角度对照','同一根灯杆     ·     上排看灯臂，下排看灯底','06     /     FINISHES',1600)
 for i,(label,code,desc) in enumerate([('上一版银灰','a4b0bb','上一版配色，仅供比较'),('冷银灰','bfc5c9','与 LDSignal 原杆颜色和 MER 一致'),('炭黑','343c46','保留原有深色漆面')]):
  x=73+i*938
  panel(x,261,913,1180,'#92a8b6')
  tx(x+39,305,label,42,ink,True)
  tx(x+865,319,'#'+code.upper(),28,ink,True,'rt')
  for j,el in enumerate([6,-24]):
   raster.RGB[0]=list(bytes.fromhex(colors[0] if i==2 else code))
   k='coat'+str(i)+str(j)
   scenes[k]=assembly(1,'B0',int(i==2))[0];data[k]=data['SH-01'];info[k]=(1,'',0)
   paste(k,x+36,385+j*472,842,450,-26,el,1)
  tx(x+35,1369,desc,28,ink)
 raster.RGB[0]=list(bytes.fromhex(colors[0]))
 save('finish','冷银灰与炭黑可用原版刷子切换。色号为资源包基础色，示意渲染的反光和明暗与游戏内光照有差异。')
if __name__=='__main__':render()

