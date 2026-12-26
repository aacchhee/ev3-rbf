// Correct the gap in droidbot2.lxf using the assembly shown on pages 106–110.
const assert = require('node:assert/strict');
const {add,diff,rot} = require('../renderer.cjs');

module.exports = function attachCaster(pieces) {
  const pick = id => pieces.find(p => p[4]===id);
  const bar = pick(91), pin = pick(92), ball = pick(215), socket = pick(216);
  assert.deepEqual([bar[0],pin[0],ball[0],socket[0]],['32278','2780','99948','92911']);
  assert.ok(Math.hypot(...diff(ball[2],socket[2]))<.05);
  const mountingHole = add(socket[2],rot(socket[3],[0,0,40]));
  const target = add(bar[2],[0,20,0]);
  const offset = diff(target,mountingHole);
  assert.ok(Math.hypot(...diff(offset,[-20,0,0]))<.05);
  const installed = pieces.map(p => [215,216].includes(p[4])
    ? [p[0],p[1],add(p[2],offset),p[3],p[4]] : p);
  // An extra black pin visible on page 107. Copy the orientation of the
  // parallel pin in the same beam, without borrowing its reference number.
  const centre = add(bar[2],[0,10,0]);
  assert.deepEqual(centre.map(Math.round),[-210,-80,-100]);
  assert.ok(Math.abs(rot(pin[3],[1,0,0])[1])>.999);
  installed.push(['2780',0,centre,pin[3]]);
  return installed;
};
