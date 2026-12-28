// Only copied into the isolated BDS test server, never shipped in the addon.
import { BlockPermutation as Perm } from '@minecraft/server';
const MODE='__MODE__';
const log=(s)=>console.warn('AXQA '+s);
const target=[0,10000,100000,300000,500000];
const V=MODE==='stone';
let dim,idx=0,k=0,started,levels,plans;
function setup(){
 dim=world.getDimension('overworld');
 const area=dim.runCommand('tickingarea add 0 0 0 159 0 159 axisload true');
 log("AREA "+area.successCount);
 let states=0;
 for(const id of ['pole','straight','sweep','hook'])for(const b of [false,true])for(const d of id==='pole'?['x','y','z','y_blue']:['north','south','east','west']){
  let key=id==='pole'?'ldlamp:axis':'minecraft:cardinal_direction';
  const p=Perm.resolve('ldlamp:'+id,{'ldlamp:black':b,[key]:d});
  if(p.getState(key)!==d||p.withState('ldlamp:black',!b).getState(key)!==d||p.withState('ldlamp:black',!b).getState('ldlamp:black')===b)throw Error('bad axis');
  const vertical=d==='y'||d==='y_blue';
  let state=p, tone=d==='y_blue'?2:Number(b);
  for(let n=0;n<(vertical?3:2);n++){
   state=nextFinish(state,'ldlamp:'+id);
   tone=(tone+1)%(vertical?3:2);
   if(state.getState(key)!==(vertical?(tone===2?'y_blue':'y'):d)||state.getState('ldlamp:black')!==(tone===1))throw Error('paint '+id+d);
  }
  states++;
 }
 log("STATES "+states);
 const q=(id,s)=>Perm.resolve('ldlamp:'+id,s);
 plans=Array.from({length:6},(_,i)=>{
  const b={'ldlamp:black':i>2};
  return [q('pole',b),q('pole',{...b,'ldlamp:axis':'x'}),q(['straight','sweep','hook'][i%3],{...b,'minecraft:cardinal_direction':'east'})];
 });
 const stone=Perm.resolve('minecraft:stone');
 if(V)plans=plans.map(()=>[stone,stone,stone]);
 system.runTimeout(wait,45);
}
let attempts=0;
function wait(){
 if(++attempts>50)throw Error("area load");
 for(let a=0;a<160;a+=16)for(let z=0;z<160;z+=16){
  try{if(!dim.getBlock({x:a,y:60,z}))return system.runTimeout(wait,10)}catch{return system.runTimeout(wait,10)}
 }
 if(MODE==='mix'){
  dim.runCommand('time set midnight');
  for(let i=0;i<3;i++)dim.getBlock({x:30+i*40,y:120,z:30}).setPermutation(Perm.resolve('ldlamp:'+['straight','sweep','hook'][i]));
  const ids=['ldlamp:pole','ldlamp:hook','lds:arm_x','lds:round','ldsy:custom_n','ldlamp:sweep','ldlamp:straight'];
  const points=[[10,100,10],[11,100,10],[9,100,10],[9,100,11],[10,99,11],[10,100,9],[10,100,11]];
  for(let i=0;i<ids.length;i++){
   const p=points[i];dim.getBlock({x:p[0],y:p[1],z:p[2]}).setPermutation(Perm.resolve(ids[i]));
  }
  system.runTimeout(()=>{const back=points.map(p=>dim.getBlock({x:p[0],y:p[1],z:p[2]}).typeId);
   for(let i=0;i<3;i++){
    const levels=[0,1,5,10,15].map(d=>dim.getBlock({x:30+i*40,y:120-d,z:30}).getLightLevel());
    log('LIGHT '+i+' '+levels);
    if(levels[1]<14||levels[3]<5)throw Error('low light');
   }
   log("MIX " +JSON.stringify(back));if(back.join(',')===ids.join(','))log('DONE');},35);
  return;
 }
 rest()
}
function blockAt(index){
 const id=Math.floor(index/10), i=index%10;
 const x=1+4*(id%40)+(i===9||i===8?1:0),z=1+4*(Math.floor(id/40)%40);
 const y=-54+Math.floor(id/1600)*10+(i===9?7:i===8?4:i);
 return [dim.getBlock({x,y,z}),plans[id%6][i<8?0:i-7]]
}
function fill(){
 const end=Math.min(target[k],idx+1800);
 for(;idx<end;idx++){
  const [b,p]=blockAt(idx);b.setPermutation(p);
 }
 if(idx<target[k])return system.run(fill);
 log("BUILT "+idx+" "+(Date.now()-started));
 system.runTimeout(rest,35)
}
function rest(){
 let bad=0;
 if(idx>0)for(let i=0;i<1000;i++){
  const [b,p]=blockAt((i*4211+37)%idx); if(!b.permutation.matches(p.type.id,p.getAllStates()))bad++;
 }
 log("START "+idx+" "+bad);
 const start=Date.now(),t=system.currentTick;
 system.runTimeout(()=>{
  log("END "+idx+" "+(Date.now()-start)+" "+(system.currentTick-t));
  if(++k===target.length){log("DONE");return}
  started=Date.now();system.run(fill)
 },140)
}
system.runTimeout(setup,10);
