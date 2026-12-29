import { world, system, BlockPermutation } from "@minecraft/server";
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

system.beforeEvents.startup.subscribe(({blockComponentRegistry}) => {
  blockComponentRegistry.registerCustomComponent('ldlamp:axis_place', {
    beforeOnPlayerPlace(e) {
      const side=e.face;
      const axis=(side==='North'||side==='South')?'z':(side==='East'||side==='West')?'x':'y';
      e.permutationToPlace=e.permutationToPlace.withState('ldlamp:axis',axis);
    }
  });
});

import "./control.js";
