import json,itertools,sys,numpy as np
from pathlib import Path
from parts import ry,rx,rz,radians
def check(root):
 bad=[]
 for f in root.glob('*.geo.json'):
  for geo in json.loads(f.read_bytes())['minecraft:geometry']:
   for bone in geo['bones']:
    for i,c in enumerate(bone['cubes']):
     pts=np.array(c['origin'])+np.array(list(itertools.product([0,1],repeat=3)))*c['size']
     pivot=np.array(c.get('pivot',[0,0,0]))
     x,y,z=c.get('rotation',[0,0,0])
     for sign in [-1,1]:
      v=(pts-pivot)@(rz(z)@ry(y*sign)@rx(radians(x*sign))).T+pivot
      if any(((v@ry(a).T+[8,0,8])<-14).any() or ((v@ry(a).T+[8,0,8])>30).any() for a in range(0,360,90)):
       bad.append((f.name,i));break
 return bad
if __name__=='__main__':
 for arg in sys.argv[1:]:
  bad=check(Path(arg)/'Standalone/RP/models/blocks')
  print(arg,bad)
 assert not bad
