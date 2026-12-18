import assert from 'node:assert/strict';
import {smooth,phase,affine,twoBone,mapFrame,sourceFrame,validateEdits} from '../assets/motion-kernel.mjs';
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-6,`${a} != ${b}`);
for (let i=0;i<=100;i++) { const t=i/100; close(smooth(t),1-smooth(1-t)); if(i)assert.ok(smooth(t)>=smooth(t-.01)); }
assert.equal(phase(-1,0,1),0);assert.equal(phase(2,0,1),1);assert.throws(()=>phase(0,1,1));
const p=affine([2,0],[0,0],[3,4],Math.PI/2);close(p[0],3);close(p[1],6);
for (const bend of [-1,1]) for(const target of [[0,8],[3,4],[0,20],[0,0]]) {
 const r=twoBone([0,0],target,5,4,bend);
 close(Math.hypot(...r.knee),5);close(Math.hypot(r.ankle[0]-r.knee[0],r.ankle[1]-r.knee[1]),4);
 assert.ok([...r.knee,...r.ankle].every(Number.isFinite));
}
assert.equal(twoBone([0,0],[0,20],5,4).reachable,false);
assert.throws(()=>twoBone([0,0],[0,8],0,4));
const edl=[{source:[0,10],output:[0,10]},{source:[15,25],output:[10,20]}];
assert.equal(validateEdits(edl),20);assert.equal(mapFrame(12,edl),null);assert.equal(mapFrame(10,edl),null);
for(let i=0;i<20;i++)assert.equal(mapFrame(sourceFrame(i,edl),edl),i);
assert.throws(()=>validateEdits([{source:[0,10],output:[0,9]}]));
console.log('PASS: easing, affine, IK reach/bones and strict native-speed edit clocks');
