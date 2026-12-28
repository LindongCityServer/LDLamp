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
 assert 'minecraft:light_emission' not in block['components']
assert states==32 and len(list((base/'BP/blocks').glob('*.json')))==4
for color in ('silver','carbon','blue'):
 path='textures/blocks/ldlamp_'+color
 im=Image.open(base/'RP'/(path+'.png'))
 assert im.mode=='P' and len(im.getcolors())==(1 if color=='blue' else 2)
 assert im.convert('RGB').getpixel((3,3))==tuple(RGB[3 if color=='blue' else int(color=='carbon')].astype(int))
 assert Image.open(base/'PBR'/(path+'_mer.png')).getpixel((3,3))[1]==0
 assert (Image.open(base/'PBR'/(path+'_mer.png')).getpixel((3,13))[1]>0)==(color!='blue')
for t,id in zip('ABC',['straight','sweep','hook']):
 b=read('BP/blocks/'+id+'.json')['minecraft:block']
 for m in (b['components'],b['permutations'][0]['components']):
  assert m['minecraft:material_instances']['silver']['texture']=='ldlamp_silver'
 g=read('RP/models/blocks/'+id+'.geo.json')['minecraft:geometry'][0]
 n=next(x for x in g['bones'] if x['name']=='controller_4g')
 assert len(n['cubes'])==8
 v=[]
 for cube in n['cubes']:
  d=np.array(cube['size'])/0.016
  c=np.array(cube['origin'])/0.016+d/2
  assert all(face['material_instance']=='silver' and face['uv']==[3,3] for face in cube['uv'].values())
  v.extend((np.array(list(product([-.5,.5],repeat=3)))*d)@ry(cube.get('rotation',[0,0,0])[1]).T+c)
 v=np.array(v);d=np.linalg.norm(v[:,[0,2]]-v[:,[0,2]].mean(0),axis=1).max()*2
 assert abs(d-86)<.001 and abs(np.ptp(v[:,1])-62.4)<.001
 print(t,len(parts[t]),'cubes, controller diameter and height',round(d,3),round(np.ptp(v[:,1]),3))
heads=0
for key,objects in mesh.items():
 count=len(info[key][1].split()) if not key.startswith('JG') else len(joint.rows_jg[int(key[-1])-1][3])
 nodes=[o for o in objects if o[0].endswith('_4g')]
 assert len(nodes)==count*8 and all(n[1]==0 for n in nodes)
 for i in range(0,len(nodes),8):
  assert np.ptp(np.array([v[2:5] for v in nodes[i:i+8]]),axis=0)[[0,2]].max()<1
 heads+=count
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
print(len(mesh),'assemblies,',heads,'heads with silver nodes,',states,'states')
