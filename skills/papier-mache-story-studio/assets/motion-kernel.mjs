// Deterministic numerical primitives. Coordinates and bend direction belong to each view.
export const clamp = (x,a=0,b=1) => Math.max(a,Math.min(b,x));
export const smooth = x => { x=clamp(x); return x*x*x*(10+x*(-15+6*x)); };
export function phase(time,start,end) {
  if (!(end>start)) throw new RangeError('Positive phase interval required');
  return smooth((time-start)/(end-start));
}
export function affine(point,source,destination,radians) {
  const x=point[0]-source[0],y=point[1]-source[1],c=Math.cos(radians),s=Math.sin(radians);
  return [destination[0]+c*x-s*y,destination[1]+s*x+c*y];
}
export function twoBone(hip,target,upper,lower,bend=1) {
  if (![...hip,...target,upper,lower,bend].every(Number.isFinite) || upper<=0 || lower<=0 || ![1,-1].includes(bend))
    throw new RangeError('Finite coordinates, positive lengths and bend +/-1 required');
  const dx=target[0]-hip[0],dy=target[1]-hip[1],raw=Math.hypot(dx,dy),theta=Math.atan2(dy,dx);
  const eps=Math.min(upper,lower)*1e-7;
  const reach=clamp(raw,Math.abs(upper-lower)+eps,upper+lower-eps);
  const offset=Math.acos(clamp((upper*upper+reach*reach-lower*lower)/(2*upper*reach),-1,1));
  const knee=[hip[0]+upper*Math.cos(theta+bend*offset),hip[1]+upper*Math.sin(theta+bend*offset)];
  const ankle=[hip[0]+reach*Math.cos(theta),hip[1]+reach*Math.sin(theta)];
  return {hip:[...hip],knee,ankle,reachable:Math.abs(raw-reach)<eps*2};
}
export function validateEdits(segments) {
  let prior=0,out=0;
  for (const {source:[a,b],output:[c,d]} of segments) {
    if (![a,b,c,d].every(Number.isInteger) || a<prior || b<=a || c!==out || d-c!==b-a)
      throw new RangeError('Half-open monotone, contiguous, native-speed edits required');
    prior=b;out=d;
  }
  return out;
}
export function mapFrame(sourceFrame,segments) {
  validateEdits(segments);
  for (const {source:[a,b],output:[c]} of segments)
    if (sourceFrame>=a && sourceFrame<b) return c+sourceFrame-a;
  return null; // Deleted events are omitted, not piled onto the next edit boundary.
}
export function sourceFrame(outputFrame,segments) {
  validateEdits(segments);
  for (const {source:[a],output:[c,d]} of segments)
    if (outputFrame>=c && outputFrame<d) return a+outputFrame-c;
  return null;
}
