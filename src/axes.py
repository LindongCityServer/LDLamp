"""Axis pack. Reuse P as an aligned lateral member."""
from parts import *
import shutil, zipfile, io, uuid
def generate():
 for base in ['BP','RP']:
  path=root/'Standalone'/base

  file=path/'manifest.json'
  m=json.loads(file.read_text('utf8'))
  m['header']['name']='LD Lamp Lite · Axis '+base
  def uid(tag):return str(uuid.uuid5(uuid.NAMESPACE_URL,'urn:ldlamp:lite:axis:'+tag))
  m['header']['uuid']=uid(base)
  for i,mod in enumerate(m['modules']):mod['uuid']=uid(base+str(i))
  if base=='BP':m['dependencies'][0]['uuid']=uid('RP')
  file.write_text(json.dumps(m,ensure_ascii=False),encoding='utf8')
 base=root/'Standalone'
 p=base/'BP/blocks/pole.json'
 obj=json.loads(p.read_text('utf8'))
 block=obj['minecraft:block']
 block['description']['states']['ldlamp:axis']=['y','x','z','y_blue']
 block['permutations'][0]['condition']+=" && q.block_state('ldlamp:axis') != 'y_blue'"
 block['permutations'].append(dict(condition="q.block_state('ldlamp:axis') == 'y_blue'",components={'minecraft:material_instances':{'*':dict(texture='ldlamp_blue',render_method='opaque')}}))
 block['components']['ldlamp:axis_place']={}
 for axis in ['x','z']:
  box=dict(origin=[-8,6.5,-1.5],size=[16,3,3])
  c={'minecraft:geometry':{'identifier':'geometry.ldlamp.beam'},'minecraft:selection_box':box,'minecraft:collision_box':[box]}
  if axis=='z':c['minecraft:transformation']={'rotation':[0,90,0]}
  block['permutations'].append(dict(condition=f"q.block_state('ldlamp:axis') == '{axis}'",components=c))
 p.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf8')
 p=base/'RP/models/blocks/pole.geo.json'
 obj=json.loads(p.read_text('utf8'))
 geo=obj['minecraft:geometry'][0]
 geo['description']['identifier']='geometry.ldlamp.beam'
 uv=geo['bones'][0]['cubes'][0]['uv']
 geo['bones'][0]['cubes']=[dict(origin=o,size=s,uv=uv) for o,s in [([-13.84,7.08,-.92],[27.68,1.84,1.84])]]
 (p.parent/'beam.geo.json').write_text(json.dumps(obj),encoding='utf8')
 # Opaque octagonal extrusion. Each prism contributes exactly two exterior walls.
 obj=json.loads(p.read_bytes())
 walls=[]
 for width,depth,angle in [(210,280,0),(210,280,90),(35*2**.5,245*2**.5,45),(35*2**.5,245*2**.5,-45)]:
  w,z=width*.016,depth*.016
  face={f:dict(uv=[3,3],uv_size=[2,2]) for f in ('north','south','up','down')}
  cube=dict(origin=[-w/2,0,-z/2],size=[w,16,z],uv=face)
  if angle:cube.update(rotation=[0,angle,0],pivot=[0,8,0])
  walls.append(cube)
 obj['minecraft:geometry'][0]['bones'][0]['cubes']=walls
 p.write_text(json.dumps(obj),'utf8')
 with (base/'BP/scripts/brush.js').open('a',encoding='utf8') as f:
  f.write("""
system.beforeEvents.startup.subscribe(({blockComponentRegistry}) => {
  blockComponentRegistry.registerCustomComponent('ldlamp:axis_place', {
    beforeOnPlayerPlace(e) {
      const side=e.face;
      const axis=(side==='North'||side==='South')?'z':(side==='East'||side==='West')?'x':'y';
      e.permutationToPlace=e.permutationToPlace.withState('ldlamp:axis',axis);
    }
  });
});
""")
 with zipfile.ZipFile(root/'LD-Lamp-Lite-Axis.mcaddon','w',8) as outer:
  for d in ('BP','RP'):
   buf=io.BytesIO()
   with zipfile.ZipFile(buf,'w',8) as z:
    for f in (base/d).rglob('*'):
     if f.is_file():z.write(f,f.relative_to(base/d))
   outer.writestr('LD-Lamp-Lite-Axis-'+d+'.mcpack',buf.getvalue())
if __name__=='__main__':generate()
