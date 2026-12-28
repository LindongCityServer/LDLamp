"""Crop orthographic views from the same source as Bedrock geometry."""
import draw as b
from draw import tx,paste,panel,save,ink,quiet,accent,rust,canvas
from parts import *
def render():
 canvas('灰色 4G 单灯控制器  /  每盏一只','同一色块    ·    同一控制器    ·    三种灯壳','07     /     CAT.1',2020)
 for j,t in enumerate('ABC'):
  x=74+j*937
  panel(x,263,913,1216,['#e3ebed','#dde7eb','#e8ecea'][j])
  tx(x+35,298,t+'    '+['南京  /  分体模组','上海  /  薄壳一体','沈阳  /  回钩长灯头'][j],38,ink,True)
  tx(x+36,367,['独立后舱、五道散热鳍片、三组透镜','低矮后舱、宽边盖板、两组透镜','加宽后舱、渐收前端、两组透镜'][j],26,quiet)
  for i in (0,1):
   whole=assembly(1,t+'0',1)[0]
   sample=[]
   for g,c,d,col,M in whole:
    if c[0]<[1280,1330,1090][j]:continue
    sample.append((g,c,d,col,M))
   k='Tshow'+t+str(i)
   data[k]=data['SH-01'];scenes[k]=sample
   p=b.view(k,855,457,(-33 if not i else 26),32 if not i else -32,ss=3)
   b.im.paste(p,(x+27,428+i*499),p)
  panel(x+36,910,844,2,'#bacacc')
  tx(x+42,441,'灯背',24,accent,True)
  tx(x+42,942,'灯底',24,accent,True)
 panel(74,1510,2786,349,'#e1e9e7')
 for i,t in enumerate('ABC'):
  x=74+i*937
  k='Tbody'+t
  data[k]=data['SH-01'];scenes[k]=assembly(1,t+'0',1)[0]
  p=b.view(k,835,312,-13,4,ss=3)
  b.im.paste(p,(x+31,1527),p)
 tx(75,1902,'实物取材    /    上海朗骏 JL-245CC     ·     标称直径 86 mm，高 62.4 mm     ·     模型以八边形近似，底座与灯壳为搭配设计。',26,quiet)
 save('controllers','圆头固定取自现有冷银灰色块。刷子只切换杆身及灯壳。Lite 仅呈现外形，不接入通信服务。')
if __name__=='__main__':render()
