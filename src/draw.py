from raster import *
from functools import lru_cache
ink='#152c39';quiet='#4e6470';accent='#027c70';rust='#a34723';paper='#f8f8f5'
@lru_cache(None)
def font(s,b):return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if b else 'msyh.ttc'),s)
def tx(x,y,t,s=30,c=ink,b=False,anchor='lt'):
 dr.text((x,y),t,font=font(s,b),anchor=anchor,fill=c)
def panel(x,y,w,h,c):dr.rectangle((x,y,x+w,y+h),fill=c)
def canvas(title,sub,code,h=1890):
 global im,dr
 im=Image.new('RGB',(2940,h),paper);dr=ImageDraw.Draw(im)
 panel(0,0,2940,12,accent)
 tx(74,53,'LD  LAMP     /     LITE     +     BEDROCK',32,accent,True)
 tx(2860,53,code,30,accent,True,'rt')
 tx(70,115,title,65,ink,True);tx(2860,149,sub,31,quiet,False,'rt')
 panel(73,220,2790,3,ink)
def save(name,foot):
 tx(74,im.height-73,foot,26,quiet)
 im.save(root/'previews'/(name+'.png'))
 im.resize((1280,round(im.height*1280/im.width)),Image.Resampling.LANCZOS).save(root/'tmp'/(name+'.png'))
def paste(k,x,y,w,h,az=None,el=None,crop=0):
 sk='T'+k
 if crop:
  H=info[k][0]
  scenes[sk]=[u for u in scenes[k] if u[1][1]>=(H-crop)*1000]
  data[sk]=data[k]
 else:sk=k
 p=view(sk,w,h,az,el,ss=2)
 im.paste(p,(x,y),p)
def plan(k,cx,cy,r=61):
 H,s,col=info[k]
 for i in range(4):
  a=i*pi/2
  dr.line((cx,cy,cx+r*cos(a),cy-r*sin(a)),fill='#c1cdcc',width=3)
 for q in s.split():
  a=int(q[1])*pi/2
  x=cx+r*cos(a);y=cy-r*sin(a);t=rust if '-' in q else accent
  dr.line((cx,cy,x,y),fill=t,width=8)
  dr.ellipse((x-10,y-10,x+10,y+10),fill=t)
 dr.rectangle((cx-12,cy-12,cx+12,cy+12),fill=ink)
def formula(k):
 H,s,col=info[k]
 return f'P × {H}     +     '+'   '.join(q[0]+'·'+'东北西南'[int(q[1])]+str(H-int(q[3:] or 0)) for q in s.split())
def cross():
 canvas('路口照明  /  六种拼法','上海  ·  南京  ·  沈阳      /      仅展示灯杆上部','01     /     JUNCTIONS',1810)
 for i,k in enumerate(['SH-05','NJ-05','SY-05','SH-06','NJ-06','SY-06']):
  x=73+i%3*938;y=255+i//3*716
  panel(x,y,913,692,['#e4edeb','#869fae','#eee9e1'][i%3])
  tx(x+32,y+31,k,28,accent,True);tx(x+177,y+24,['上海','南京','沈阳'][i%3]+'   '+data[k]['name'],38,ink,True)
  plan(k,x+826,y+85,48)
  paste(k,x+36,y+119,841,470,42 if i in (0,2) else -31,29 if i not in (2,5) else 18,2 if i==2 else 1)
  panel(x+32,y+607,842,2,'#bdccca')
  tx(x+32,y+633,formula(k),28,quiet,True)
 save('junctions','P 为杆段，A 斜直挑，B 浅弯挑，C 回钩挑。方位后的数字从地面第 1 格起算，俯视图上北下南，橙色表示低位臂。')
def kit():
 canvas('一根标准杆  /  三种一体灯','同一组几何    ·    银灰与炭黑    ·    灯头含在挑臂内','02     /     PARTS',1660)
 for i,t in enumerate('ABC'):
  x=73+i*938
  panel(x,265,913,1255,['#93abbc','#9cb3bd','#a8b6be'][i])
  tx(x+37,311,t+'   '+names[t],45,ink,True);tx(x+870,323,str(len(parts[t]))+' 个长方体',26,quiet,False,'rt')
  for col in [0,1]:
   k='part'+t+str(col)
   scenes[k]=assembly(1,t+'0',col)[0];data[k]=data['SH-01'];info[k]=(1,'',col)
   paste(k,x+40,408+501*col,829,470,-25 if not col else 23,23 if not col else -19,1)
  tx(x+40,1438,['南京方向  /  鳍片与三组透镜','上海方向  /  薄壳与弯臂','沈阳方向  /  回钩与渐收长灯壳'][i],29,quiet)
 save('parts','P 标准杆截面 250 × 250 mm，每节 1 m。每盏标配灰色 4G 控制器，复用银灰贴图。每套只需 P 和一个一体灯。')
def city(code,label):
 canvas(label+'  /  六种搭法','每面独立取景     ·     右上为挂载方向     ·     1 格 = 1 m',code+'     /     ASSEMBLIES',2520)
 for i in range(6):
  k=code+'-0'+str(i+1);x=73+i%3*938;y=254+i//3*1085
  H,s,col=info[k]
  panel(x,y,913,1061,'#e8eeeb' if col else '#839bad')
  tx(x+32,y+32,k,28,accent,True);tx(x+171,y+26,data[k]['name'],37,ink,True)
  plan(k,x+816,y+98)
  paste(k,x+37,y+121,527,782)
  paste(k,x+523,y+313,351,343,-31 if len(s.split())!=2 or i!=4 else 43,-20 if len(s.split())<3 else 42,1+max(int(q[3:] or '0') for q in s.split()))
  tx(x+700,y+706,'局部放大',22,quiet,False,'mt')
  panel(x+31,y+926,848,2,'#b8c9c6')
  tx(x+34,y+953,formula(k),27,ink,True)
  tx(x+34,y+1005,data[k]['source'],24,quiet)
 save(code,'A 斜直挑，B 浅弯挑，C 回钩挑。方位后的数字为安装层。城市名称说明造型取材和应用思路，尺寸按通用零件搭建。')
def viewer():
 doc=(root/'src/template.html').read_text('utf8')
 (root/'viewer.html').write_text(doc.replace('__PACK__',json.dumps(dict(M=mesh,D={k:data[k] for k in mesh},C=colors),ensure_ascii=False,separators=(',',':'))),encoding='utf8')
if __name__=='__main__':
 cross();kit()
 for code,label in zip(['SH','NJ','SY','MX'],['上海','南京','沈阳','杭州与跨城组合']):city(code,label)
 import joint
 joint.render();viewer()
