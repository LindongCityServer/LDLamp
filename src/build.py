from parts import *
import uuid,zipfile,io,csv
version=[0,4,12]
def uid(tag):return str(uuid.uuid5(uuid.NAMESPACE_URL,'urn:ldlamp:lite:'+tag))
def dump(base,path,obj):
 p=root/"Standalone"/base/path;p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')) if not isinstance(obj,str) else obj,encoding='utf8')
for pack in ('BP','RP','PBR'):
 m=dict(format_version=2,header=dict(name='LD Lamp Lite · '+pack,description='市政照明 0.4.12  /  Silver + Carbon + Blue poles',uuid=uid(pack),version=version,min_engine_version=[1,26,60]),modules=[dict(uuid=uid(pack+'-module'),type='data' if pack=='BP' else 'resources',version=version)])
 if pack=='BP':
  m['modules'].append(dict(uuid=uid('brush'),type='script',language='javascript',entry='scripts/brush.js',version=version))
  m['dependencies']=[dict(uuid=uid('RP'),version=version),dict(module_name='@minecraft/server',version='2.11.0')]
 if pack!='BP':m['capabilities']=['pbr']
 dump(pack,'manifest.json',m)
dump('BP','scripts/brush.js',"""import { world, system, BlockPermutation } from "@minecraft/server";
const lamp = new Set(["ldlamp:pole","ldlamp:straight","ldlamp:sweep","ldlamp:hook"]);
function nextFinish(p,id) {
  const black=p.getState('ldlamp:black');
  if (id==='ldlamp:pole') {
    const axis=p.getState('ldlamp:axis');
    if (axis==='y_blue') return p.withState('ldlamp:axis','y').withState('ldlamp:black',false);
    if (axis==='y' && black) return p.withState('ldlamp:axis','y_blue').withState('ldlamp:black',false);
  }
  return p.withState('ldlamp:black',!black);
}
world.beforeEvents.playerInteractWithBlock.subscribe(e => {
  if (e.itemStack?.typeId !== "minecraft:brush" || !lamp.has(e.block.typeId)) return;
  e.cancel = true;
  if (e.isFirstEvent === false) return;
  const swap = e.player.isSneaking;
  const b = e.block;
  system.run(() => {
    if (!b.isValid || !lamp.has(b.typeId)) return;
    const p = b.permutation;
    if (swap && (b.typeId==='ldlamp:straight'||b.typeId==='ldlamp:sweep')) {
      const target=b.typeId==='ldlamp:straight'?'ldlamp:sweep':'ldlamp:straight';
      b.setPermutation(BlockPermutation.resolve(target,p.getAllStates()));
      return;
    }
    b.setPermutation(nextFinish(p,b.typeId));
  });
});
""")
atlas=dict(resource_pack_name='ldlamp_lite',texture_name='atlas.terrain',texture_data={})
# A shared 4 x 4 optic array. Full warm-white emission with relief retained in the normal map.
for j,tex in enumerate(['ldlamp_silver','ldlamp_carbon','ldlamp_blue','ldlamp_lens']):
 path='textures/blocks/'+tex
 atlas['texture_data'][tex]={'textures':path}
 lens=j==3
 size=(32,32) if lens else (16,16)
 im=Image.new('P',size)
 im.putpalette(bytes.fromhex((colors[2]*2) if lens else colors[[0,1,3][j]]*2))
 mer=Image.new('RGB',size,(0,0,[152,170,145,140][j]))
 spec=dict(color=tex,metalness_emissive_roughness=tex+'_mer')
 if lens:
  mer.paste((0,255,75),(0,0,32,32))
  normal=Image.new('RGB',size,(128,128,255))
  spec['normal']=tex+'_normal'
  for y in range(32):
   for x in range(32):
    u,v=x%8-3.5,y%8-3.5
    radius=math.hypot(u,v)
    if radius>3.95:continue
    im.putpixel((x,y),1)
    mer.putpixel((x,y),(0,255,48 if radius<3 else 75))
    normal.putpixel((x,y),(round(128+u*16),round(128-v*16),round(128+math.sqrt(127**2-256*radius**2))))
 for folder in ('RP','PBR'):
  p=root/'Standalone'/folder/(path+'.png');p.parent.mkdir(parents=True,exist_ok=True)
  if folder=='RP':im.save(p,bits=1)
  else:im.convert('RGBA').save(p)
  mer.save(p.with_name(tex+'_mer.png'))
  if lens:normal.save(p.with_name(tex+'_normal.png'))
  dump(folder,path+'.texture_set.json',{'format_version':'1.16.100','minecraft:texture_set':spec})
for folder in ('RP','PBR'):dump(folder,'textures/terrain_texture.json',atlas)
langs=['zh_CN','en_US'];lang={l:'' for l in langs}
def vals(a):return np.round(a,6).tolist()
def mat(j):
 def m(idx):return dict(texture=['ldlamp_silver','ldlamp_carbon'][idx],render_method='opaque')
 return {'*':m(j),'silver':m(0),'led':dict(m(0),texture='ldlamp_lens',face_dimming=False,ambient_occlusion=0.0)} if t!='P' else {'*':m(j)}
ids=('pole','straight','sweep','hook')
group=dict(group_identifier=dict(icon='ldlamp:pole',name='ldlamp:lights'),items=['ldlamp:'+i for i in ids])
dump('BP','item_catalog/crafting_item_catalog.json',{'format_version':'1.21.60','minecraft:crafting_items_catalog':dict(categories=[dict(category_name='construction',groups=[group])])})
lang['zh_CN']='ldlamp:lights=LD Lamp · 市政路灯\n'
lang['en_US']='ldlamp:lights=LD Lamp · Street Lighting\n'
for t,id0 in zip('PABC',ids):
 ident='ldlamp:'+id0;geo='geometry.ldlamp.'+id0
 cubes=[];nodes=[];verts=[]
 for c,d,a,led in parts[t]:
  # local geometry faces north. Blockbench Bedrock rotations reverse the X axis.
  q=np.array([0,c[1],(1000-c[0]) if t!='P' else 0])*.016
  size=d[[2,1,0]]*.016
  uv={f:{'uv':[3,3],'uv_size':[2,2]} for f in ['north','south','west','east','up','down']}
  cube=dict(origin=vals(q-size/2),size=vals(size),uv=uv)
  if a:cube.update(rotation=[round(-a,6),0,0],pivot=vals(q))
  if t=='P' and a:
   if a:cube['rotation']=[0,-a,0]
   for f in ('east','west'):uv.pop(f)
  if led is True:
   uv['down']=dict(uv=[0,0],uv_size=[16,8 if t=='A' else 12 if t=='B' else 16],material_instance='led')
  elif led:
   for face in uv.values():face['material_instance']='silver' if isinstance(led,str) else 'led'
  if isinstance(led,str):
   # The broad faces are on +/-Z after the radial mapping, local X is the short side.
   for f in ('east','west','down'):uv.pop(f)
   if a:cube['rotation']=[0,-a,0]
   nodes.append(cube)
   ext=abs(ry(a))@size/2
   verts.extend([q-ext,q+ext])
   continue
  cubes.append(cube)
  ext=abs(ry(a) if t=='P' else rx(radians(a)))@size/2
  verts.extend([q-ext,q+ext])
 v=np.array(verts)
 assert np.ptp(v,axis=0).max()<=30 and (v >= [-22,-14,-22]).all() and (v <= [22,30,22]).all()
 assert np.min(np.minimum([8,16,8],v.max(0))-np.maximum([-8,0,-8],v.min(0)))>=1
 print(t,len(cubes)+len(nodes),v.min(0).round(3),v.max(0).round(3))
 dump('RP','models/blocks/'+id0+'.geo.json',{'format_version':'1.21.0','minecraft:geometry':[dict(description=dict(identifier=geo,texture_width=16,texture_height=16,visible_bounds_width=4 if t=="B" else 3,visible_bounds_height=3,visible_bounds_offset=[0,.5,0]),bones=[dict(name='body',pivot=[0,0,0],cubes=cubes)]+([dict(name='controller_4g',pivot=[0,0,0],cubes=nodes)] if nodes else []))]})
 desc=dict(identifier=ident,menu_category=dict(category='construction',group='ldlamp:lights'),states={'ldlamp:black':[False,True]})
 pole=t=='P'
 if not pole:desc['traits']={'minecraft:placement_direction':{'enabled_states':['minecraft:cardinal_direction'],'y_rotation_offset':180}}
 box=dict(origin=[-2.24,0,-2.24],size=[4.48,16,4.48]) if pole else dict(origin=[-2,{'A':7,'B':7,'C':4}[t],-8],size=[4,{'A':9,'B':9,'C':12}[t],16])
 components={'minecraft:selection_box':box,'minecraft:collision_box':[box] if pole else False,'minecraft:light_dampening':0,'minecraft:geometry':dict(identifier=geo),'minecraft:material_instances':mat(0)}
 perms=[dict(condition="q.block_state('ldlamp:black') == true",components={'minecraft:material_instances':mat(1)})]
 if not pole:
  components["minecraft:light_emission"]=15
  for face,angle in [('east',-90),('west',90),('south',180)]:
   perms.append(dict(condition="q.block_state('minecraft:cardinal_direction') == '"+face+"'",components={'minecraft:transformation':dict(rotation=[0,angle,0])}))
 dump('BP','blocks/'+id0+'.json',{'format_version':'1.26.60','minecraft:block':dict(description=desc,components=components,permutations=perms)})
 for l in langs:lang[l]+=f'tile.{ident}.name=LD Lamp · {t} '+(names[t] if l=='zh_CN' else id0.title())+'\n'
dump('RP','texts/languages.json',langs)
for l in langs:dump('RP','texts/'+l+'.lang',lang[l])
def pack(folder):
 stream=io.BytesIO()
 with zipfile.ZipFile(stream,'w',8) as z:
  for f in (root/'Standalone'/folder).rglob('*'):
   if f.is_file():z.write(f,f.relative_to(root/"Standalone"/folder))
 return stream.getvalue()
import axes
axes.generate()
(root/'LD-Lamp-Lite-PBR.mcpack').write_bytes(pack('PBR'))
from client_bounds import check
assert not check(root/'Standalone/RP/models/blocks')
