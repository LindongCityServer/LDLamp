from raster import *
from PIL import ImageFont
cubes=json.loads((root/'Standalone/RP/models/blocks/pole.geo.json').read_bytes())['minecraft:geometry'][0]['bones'][0]['cubes']
im=Image.new('RGB',(2280,1170),'#edf1f3');dr=ImageDraw.Draw(im)
def label(x,y,s,size):
 dr.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',size),fill='#182f41',anchor='mt')
label(1140,48,'LD Lamp    /    280 mm 方杆     ·     35 mm 实体切角',48)
for i,paint in enumerate([1,0,3]):
 k=str(i);scenes[k]=[];data[k]=dict(angle=-34,el=28,target=np.array([0,770,0]))
 vertices=[]
 for c in cubes:
  dim=np.array(c['size'])*62.5
  R=ry(c.get('rotation',[0,0,0])[1])
  scenes[k].append(('shaft',np.array([0,500,0]),dim,paint,R))
  for sign in [1,-1]:
   assert set(c['uv'])=={'north','south','up','down'}
   for u in [1,-1]:vertices.append(tuple(np.round((R@(dim*[u,0,sign]/2))[[0,2]],4)))
 from collections import Counter
 assert len(set(vertices))==8 and set(Counter(vertices).values())=={2}
 print(k,sorted(set(vertices)))
 tile=Image.new('RGB',(720,895),'#b1bfca' if i!=1 else '#617486')
 layer=view(k,720,895,scale=1.52,ss=2)
 tile.paste(layer,mask=layer.getchannel('A'))
 x=34+746*i
 im.paste(tile,(x,145));label(x+360,1080,['炭黑','冷银灰','深蓝'][i],34)
(root/'tmp').mkdir(exist_ok=True);im.save(root/'previews/section.png');im.thumbnail((930,500));im.save(root/'tmp/section.png')
