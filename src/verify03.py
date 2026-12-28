"""Offline checks for exported Axis geometry, permutations, textures and assembly counts."""
from parts import *
import joint,zipfile,io
from itertools import product
joint.build()
base=root/'Standalone'
def read(f):return json.loads((base/f).read_bytes())
cat=read('BP/item_catalog/crafting_item_catalog.json')['minecraft:crafting_items_catalog']['categories'][0]
group=cat['groups'][0]
gid=group['group_identifier']['name']
assert cat['category_name']=='construction' and group['group_identifier']['icon']==group['items'][0]=='ldlamp:pole'
assert len(set(group['items']))==len(group['items'])==4
for locale in ('zh_CN','en_US'):
 assert gid+'=LD Lamp' in (base/f'RP/texts/{locale}.lang').read_text('utf8')
states=0
for g in sorted((base/'BP/blocks').glob('*.json')):
 block=json.loads(g.read_bytes())['minecraft:block']
 desc=block['description']
 assert desc['identifier'] in group['items'] and desc['menu_category']==dict(category='construction',group=gid)
 states+=math.prod(len(v) for v in desc['states'].values())*(4 if desc.get('traits') else 1)
 assert block['components'].get('minecraft:light_emission',0)==(0 if desc['identifier']=='ldlamp:pole' else 15)
assert states==32 and len(list((base/'BP/blocks').glob('*.json')))==4
for color in ('silver','carbon','blue'):
 path='textures/blocks/ldlamp_'+color
 im=Image.open(base/'RP'/(path+'.png'))
 assert im.mode=='P' and len(im.getcolors())==1
 assert im.convert('RGB').getpixel((3,3))==tuple(RGB[3 if color=='blue' else int(color=='carbon')].astype(int))
 assert Image.open(base/'PBR'/(path+'_mer.png')).getpixel((3,3))[1]==0
 assert Image.open(base/'RP'/(path+'_mer.png')).getchannel('G').getextrema()==(0,0)
for folder in ['RP','PBR']:
 lens=base/folder/'textures/blocks/ldlamp_lens_mer.png'
 assert Image.open(lens).getchannel('G').getextrema()==(255,255)
 assert Image.open(lens.with_name('ldlamp_lens.png')).convert('RGB').getextrema()==((255,255),(240,240),(191,191))
 assert lens.with_name('ldlamp_lens_normal.png').exists()
for t,id in zip('ABC',['straight','sweep','hook']):
 b=read('BP/blocks/'+id+'.json')['minecraft:block']
 for m in (b['components'],b['permutations'][0]['components']):
  assert m['minecraft:material_instances']['silver']['texture']=='ldlamp_silver'
 g=read('RP/models/blocks/'+id+'.geo.json')['minecraft:geometry'][0]
 led=[f for c in g['bones'][0]['cubes'] for f,u in c['uv'].items() if u.get('material_instance')=='led']
 assert led==['down']*(2 if t=='C' else 1)
 n=next(x for x in g['bones'] if x['name']=='controller_4g')
 assert len(n['cubes'])==(8 if t=='C' else 4)
 v=[]
 for cube in n['cubes']:
  d=np.array(cube['size'])/0.016
  c=np.array(cube['origin'])/0.016+d/2
  assert all(face['material_instance']=='silver' and face['uv']==[3,3] for face in cube['uv'].values())
  v.extend((np.array(list(product([-.5,.5],repeat=3)))*d)@ry(cube.get('rotation',[0,0,0])[1]).T+c)
 v=np.array(v);d=np.linalg.norm(v[:,[0,2]]-v[:,[0,2]].mean(0),axis=1).max()*2
 assert abs(d-86)<.001 and abs(np.ptp(v[:,1])-62.4)<.001
 print(t,len(parts[t]),'cubes, controller diameter and height',round(d,3),round(np.ptp(v[:,1]),3))
from client_bounds import check
assert not check(base/'RP/models/blocks')
shaft=read('RP/models/blocks/pole.geo.json')['minecraft:geometry'][0]['bones'][0]['cubes']
assert len(shaft)==4
from collections import Counter
corners=Counter()
for cube in shaft:
 w,h,d=np.array(cube['size'])/.016
 assert set(cube['uv'])=={'north','south','up','down'}
 for x,z in product([-w/2,w/2],[-d/2,d/2]):
  v=ry(cube.get('rotation',[0,0,0])[1])@[x,0,z]
  corners[tuple(np.round(v[[0,2]],4))]+=1
assert len(corners)==8 and all(n==2 and sorted(map(abs,c))==[105,140] for c,n in corners.items())
for p in ['LD-Lamp-Lite-Axis.mcaddon','LD-Lamp-Lite-PBR.mcpack']:
 with zipfile.ZipFile(root/p) as z:
  assert not z.testzip()
  for a in z.namelist():
   if a.endswith('.mcpack'):
    with zipfile.ZipFile(io.BytesIO(z.read(a))) as sub:
     assert not sub.testzip()
     for name in sub.namelist():
      if name.endswith('.json'):json.loads(sub.read(name))
      if name.endswith('.js'):
       s=sub.read(name)
       assert all(b not in s for b in (b'AXQA',b'runInterval',b'getBlock(',b'runTimeout'))
print('4 blocks,',states,'states, 8 shaft edges, bounds OK')
