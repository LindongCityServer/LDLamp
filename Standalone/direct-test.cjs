const events=new Proxy({},{get:()=>({subscribe(){}})}),queue=[],world={beforeEvents:events,afterEvents:events},system={beforeEvents:events,afterEvents:events,run:f=>queue.push(f),currentTick:0}
class CustomForm{label(){} dropdown(){} button(){} show(){return Promise.resolve()}}
class ObservableNumber{constructor(n){this.getData=()=>n}}
const fs=require('fs'),assert=require('assert')
const src=['catalog','shows','control'].map(n=>fs.readFileSync('BP/scripts/'+n+'.js','utf8').replace(/^import .*$/gm,'').replace(/^export /gm,'')).join('\n')
eval(src+'\n('+test.toString()+')()')
function test(){
 const props=new Map(),grid=new Map(),dim={id:'overworld',getBlock:({x,y,z})=>grid.get([x,y,z].join())}
 world.getDynamicProperty=k=>props.get(k);world.setDynamicProperty=(k,v)=>props.set(k,v)
 const p={location:{z:3},id:'me',dimension:dim,isValid:true,sendMessage:console.log}
 function make(x,type,owner=p.id){
 const perm=n=>({type:{id:type},getState:k=>k===H?n>>4:n%16,withState:(k,v)=>perm(k===H?v*16+n%16:(n>>4)*16+v)})
 const b={x,y:0,z:0,dimension:dim,isValid:true,typeId:type,permutation:perm(0),setPermutation(q){this.permutation=q}}
 grid.set(String(pos(b)),b);recordOwner(b,owner);return b
 }
 const b=make(-1,CT);save(key(b),create(p.id))
 const lamps=Array.from({length:512},(_,i)=>make(i,'ldlamp:facade'))
 const other=make(512,'ldlamp:facade','other'),normal=make(513,'ldlamp:fixture')
 const s={dim:dim.id,a:pos(b)}
 pick10(p,lamps[0],s);pick10(p,normal,s)
 Date.now=()=>system.currentTick*50
 function advance(){system.currentTick++;const a=queue.splice(0);a.forEach(fn=>fn());assert(used<=512);assert(ledger08()<=1024);assert(window07.reduce((n,r)=>n+(r[2]===1?r[1]:0),0)<=192)}
 for(let i=0;i<4;i++)advance()
 const v=config10(b,auth(p,b));assert.equal(v.points.length,512)
 const r=[0,0,0,1,10,11,12]
 start10(p,b,v,[r],true)
 for(let i=0;i<120;i++){if(i%10===0)quota(100);advance()}
 assert(lamps.some(b=>info(b).color))
 paint(lamps[0],info(lamps[0]),96)
 for(let i=0;i<300;i++)advance()
 assert(!job10);assert.equal(info(lamps[0]).color,8);assert(lamps.slice(1).every(b=>!info(b).color));assert(!info(other).color&&!info(normal).color)
 for(let f=0;f<9;f++){
 start10(p,b,v,[[f,f%6,f%6,1,10,6,8]],false)
 for(let i=0;i<90;i++)advance()
 job10.stop=true
 for(let i=0;i<100;i++)advance()
 assert(!job10);assert.equal(queue.length,0)
 }
 const v2=config10(b,auth(p,b))
 v2.points=v2.points.slice(0,32)
 for(let k=1;k<4;k++){
  const box=make(-1-k,CT)
  save(key(box),create(p.id))
  const conf=config10(box,auth(p,box))
  conf.points=v.points.slice(32*k,32*k+32)
  store10(p,box,conf);v2.links.push(pos(box))
 }
 store10(p,b,v2)
 for(let mode=0;mode<4;mode++){
  v2.mode=mode
  start10(p,b,v2,[r,[2,3,0,1,5,1,2]],false)
  for(let i=0;i<240;i++)advance()
  job10.pause=true
  const time=job10.time
  for(let i=0;i<20;i++)advance()
  assert.equal(job10.time,time)
  job10.stop=true
  for(let i=0;i<80;i++)advance()
  assert(!job10)
 }
 const screen=[]
 for(let y=1;y<=12;y++)for(let x=0;x<24;x++){
 const t=make(1000+screen.length,'ldlamp:facade')
 t.x=x;t.y=y;grid.set(String(pos(t)),t);recordOwner(t,p.id);screen.push(pos(t))
 }
 const layout=layout101(screen,{z:3},false)
 assert.equal(layout.pixels.get('0,12,0'),0)
 assert.equal(layout101(screen,{z:-3},false).pixels.get('0,12,0'),23)
 assert.throws(()=>layout101(screen.slice(1),{z:3},false))
 assert.throws(()=>caption101(layout,'临东临',8,0,0,1))
 for(let mode=0;mode<3;mode++){
 const caption=caption101(layout,'临东',8,0,mode,1)
 const expected=lettersMX('临东',24,12,8,0,mode===2,0,1)
 assert(expected.some(Boolean))
 assert.deepEqual(Array.from(expected,(_,i)=>caption.color(i)),Array.from(expected))
 const cfg=config10(b,auth(p,b));cfg.points=screen;cfg.links=[]
 store10(p,b,cfg);start10(p,b,cfg,[['text','临东',8,0,10,mode,0,0]],true)
 for(const row of job10.rows)row.pixel=layout.pixels.get(row.a.join())
 for(let i=0;i<80;i++)advance()
 assert(screen.some(a=>info(block(dim,a)).color))
 for(let i=0;i<240;i++)advance()
 assert(!job10&&screen.every(a=>!info(block(dim,a)).color))
 }
 const cfg=config10(b,auth(p,b))
 const code=encodeMX(24,12,[new Uint8Array(288).fill(2),new Uint8Array(288).fill(3)])
 archive07(b,code,'测试')
 const item=read(bank07(b))[0]
 const mix=[[2,1,0,1,5,6,8],['text','临东',8,0,5,1,0,0],['shape',0,6,0,5],['studio',item.id,item.title,0,5],['rest',0,0,0,5]]
 cfg.steps=mix;cfg.others=[{name:'旧节目',steps:[r]}];store10(p,b,cfg)
 assert.deepEqual(config10(b,auth(p,b)).steps,mix)
 start10(p,b,cfg,mix,false,true)
 const seen=new Set()
 for(let i=0;i<900;i++){
  if(i%12===0)quota(64)
  advance()
  if(job10)seen.add(job10.index)
 }
 assert.deepEqual([...seen],[0,1,2,3,4])
 assert(!job10&&screen.every(a=>!info(block(dim,a)).color))
 assert.throws(()=>start10(p,b,cfg,[],false))
 const door=make(-11,MD),bed=make(-12,MD)
 const click=(t,brush=true,sneak=false)=>{
  const e=brush?{itemStack:{typeId:BR}}:{}
  assert(interact12(e,p,t,selected.get(p.id),brush,sneak)&&e.cancel)
  advance()
 }
 click(door)
 click(normal);click(normal)
 assert(!read(binding12(door)))
 click(lamps[0],true,true);click(lamps[127],true,true)
 advance()
 assert.equal(read(binding12(door)).rows.length,128)
 click(door)
 assert(!selected.has(p.id))
 click(bed);click(lamps[0]);click(other)
 assert.equal(read(binding12(bed)).rows.length,1)
 click(bed)
 for(let i=0;i<30;i++)advance()
 click(door,false)
 assert(!info(lamps[0]).color)
 click(bed,false)
 assert.equal(info(lamps[0]).color,8)
 click(door,false)
 assert(!info(lamps[0]).color)
 retire12(lamps[0],lamps[0].typeId)
 click(bed,false)
 assert(!info(lamps[0]).color&&!read(binding12(bed)))
 retire12(door,MD)
 assert(!read(binding12(door)))
 save(binding12(bed),{cab:key(b),a:pos(b),g:0})
 assert.throws(()=>begin12(p,bed))
 assert.equal(read(binding12(bed)).cab,key(b))
 console.log('DIRECT PASS')
}

