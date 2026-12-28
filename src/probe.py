"""Test fixture for a private, disposable BDS 1.26.60.6 staging area only."""
from pathlib import Path
import json,time,uuid,psutil,sys,subprocess,shutil,os,re,statistics
root=Path(__file__).resolve().parents[1]
mode=sys.argv[1]
assert mode in ('mix','stone','lamp')
test=root/'tmp'/('probe-76649f' if mode=='lamp' else 'probe-d81b1f' if mode=='stone' else 'probe-2c52c0')
assert test.parent==root/'tmp' and (test/'worlds/LDLampTest').exists()
src=root.parent/'junction-test/server'
if not (test/'bedrock_server.exe').exists():os.link(src/'bedrock_server.exe',test/'bedrock_server.exe')
name='LDTest'+uuid.uuid4().hex[:6]
world=test/'worlds'/name
world.mkdir()
packs=[('LDLamp',root/'Standalone')]
if mode=='mix':
 for lib in (src/'behavior_packs').glob('server*library'):
  shutil.copytree(lib,test/'behavior_packs'/lib.name,dirs_exist_ok=True)
 packs+=[('LDSignal',root.parents[1]/'LDSignal'),('LDSignDDUI',root.parent/'LDSign/CityTest')]
for typ,f in [('BP','behavior_packs'),('RP','resource_packs')]:
 heads=[]
 for label,r in packs:
  base=r/typ if label!='LDSignDDUI' else r/f/label
  dest=test/f/label
  shutil.copytree(base,dest,dirs_exist_ok=True)
  header=json.loads((dest/'manifest.json').read_bytes())['header']
  print(header['name'],header['version'],flush=True)
  heads.append(dict(pack_id=header['uuid'],version=header['version']))
 (world/('world_'+f+'.json')).write_text(json.dumps(heads))
if mode=='mix':
 # Only the test world requests beta scripting for existing traffic packs.
 import struct,nbtlib,io
 tmp=(test/'worlds/LDLampTest/level.dat').read_bytes()
 t=nbtlib.File.parse(io.BytesIO(tmp[8:]),byteorder='little')
 t['LevelName']=nbtlib.String(name)
 for key in ['gametest','experiments_ever_used','saved_with_toggled_experiments']:t['experiments'][key]=nbtlib.Byte(1)
 b=io.BytesIO();t.write(b,byteorder='little')
 (world/'level.dat').write_bytes(tmp[:4]+struct.pack('<I',b.tell())+b.getvalue())
 (test/'config/default/permissions.json').write_text(json.dumps(dict(allowed_modules=['@minecraft/server','@minecraft/server-ui','@minecraft/debug-utilities'])))
with (test/'behavior_packs/LDLamp/scripts/brush.js').open('a',encoding='utf8') as f:
 f.write('\n'+(root/'src/probe.js').read_text('utf8').replace('__MODE__',mode))
port={'lamp':49840,'stone':49842,'mix':49844}[mode]
(test/'server.properties').write_text(f'server-name=LDLampTest\nlevel-name={name}\nlevel-seed=451083\nlevel-type=FLAT\nlan-visibility=false\nallow-list=true\nonline-mode=true\nserver-port={port}\nserver-portv6={port+1}\nview-distance=4\ntick-distance=4\nallow-cheats=true\npause-when-empty-seconds=0\ncontent-log-console-output-enabled=true\n')
out=root/'tmp'/(mode+'-qa.log')
report=[]
with out.open('w') as f:
 p=subprocess.Popen([str(test/'bedrock_server.exe')],cwd=test,creationflags=subprocess.CREATE_NO_WINDOW,stdout=f,stderr=subprocess.STDOUT,stdin=subprocess.PIPE)
 proc=psutil.Process(p.pid)
 def sample():
  ct=proc.cpu_times()
  return (time.perf_counter(),ct.user+ct.system,proc.memory_info().rss/1048576)
 try:
  start=time.time();lines=0;active=False
  while time.time()-start<200 and p.poll() is None:
   time.sleep(.12);s=out.read_text('utf8',errors='ignore')
   status=re.findall('AXQA ([^\r\n]+)',s)
   if active:mem.append(sample()[2])
   for msg in status[lines:]:
    print(msg,flush=True)
    if msg.startswith('START'):
     a,c,m=sample();active=True;mem=[m];bad=int(msg.split()[2])
    if msg.startswith('END'):
     active=False
     b,d,m=sample()
     _,count,dt,ticks=msg.split()
     report.append(dict(blocks=int(count),wrong=bad,rss_MiB=round(statistics.median(mem),2),cpu_core_pct=round((d-c)/(b-a)*100,3),ticks=int(ticks),ms=int(dt)))
     print(report[-1],flush=True)
     (root/'tmp'/(mode+'-qa.json')).write_text(json.dumps(report))
   lines=len(status)
   if 'DONE' in status or ('ERROR] [Scripting]' in s and time.time()-start>12):break
  p.communicate(input=b'stop\n',timeout=18)
 finally:
  if p.poll() is None:p.kill();p.wait()
print([x[:350] for x in s.splitlines() if 'ERROR]' in x][:6])
