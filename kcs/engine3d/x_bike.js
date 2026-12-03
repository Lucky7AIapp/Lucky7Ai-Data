// ===== variant: Han River bike path + green public bikes (KCS bike2 opening) =====
// riverbank edge, red bike lane, grass, trees, lamps
add(scene, B(LEN, .5, .5), T('#cfc8bc'), 0, .05, 4.2, { th: .02 });
add(scene, B(LEN, .02, 2.4), T('#c46a55'), 0, .26, 6.3, { ink: false, cast: false });
for (let x = STREET_L; x < STREET_R; x += 1.6) add(scene, B(.8, .02, .1), T('#f6f3ea'), x, .275, 6.3, { ink: false, cast: false });
add(scene, B(LEN, .3, 3.2), T('#cfe3c4'), 0, .14, 10.2, { ink: false, cast: false });
for (let x = STREET_L + 2; x < STREET_R; x += 13) { tree(x); MOV.trees[MOV.trees.length - 1][0].position.z = 10.4; }
for (let x = STREET_L + 12.5; x < STREET_R; x += 13) { add(scene, new THREE.CylinderGeometry(.07, .09, 4.2, 10), lampM, x, 2.3, 9.2, { th: .02 }); add(scene, new THREE.SphereGeometry(.28, 14, 10), T('#fff6dc'), x, 4.5, 9.2, { th: .02 }); }
// far bank: grass strip + small trees in front of the apartments
add(scene, B(LEN, .6, 4), T('#bcd6b0'), 0, .1, -22.5, { th: .03 });
for (let x = STREET_L; x < STREET_R; x += 2.4) { const c = add(scene, new THREE.SphereGeometry(R(.7, 1.1), 12, 8), T(pick(['#7fa874', '#8fb784', '#6f9a66'])), x + R(-.5, .5), 1.1, -22 + R(-.6, .6), { th: .03 }); add(c, new THREE.SphereGeometry(.5, 10, 6), snowM, 0, .55, 0, { th: .02 }).scale.y = .35; }
// distant bridge across the river (deck + piers + arches)
{ const bg2 = new THREE.Group(); scene.add(bg2); bg2.position.set(-22, 0, -13);
  add(bg2, B(3.2, .6, 34), T('#e9e4da'), 0, 3.6, 0, { th: .03 }); add(bg2, B(3.4, .25, 34), snowM, 0, 4.0, 0, { th: .02 });
  for (let z = -15; z <= 15; z += 6) add(bg2, B(1.2, 3.4, 1.0), T('#d8d2c6'), 0, 1.6, z, { th: .03 });
  for (let z = -15; z < 15; z += 6) { const a = add(bg2, new THREE.TorusGeometry(3, .22, 8, 24, Math.PI), T('#3b7fc4'), 1.7, 3.9, z + 3, { th: .02 }); a.rotation.y = Math.PI / 2; } }
// river ripples
const ripples = []; for (let i = 0; i < 60; i++) { const r = add(scene, B(R(.6, 1.6), .01, .06), T('#e8f4fb'), R(-30, 30), -.13, R(-20, 3.4), { ink: false, cast: false }); ripples.push([r, r.position.x, R(.2, .6), R(0, 6.28)]); }
// pedestrians: keep them on the grass side of the path, thin the crowd
for (const w of walkers) { w.z = R(8.7, 9.6); if (rnd() < .82) w.p.visible = false; }
hero.position.set(999, 0, 0); hero.visible = false;
// green public bike (front = +x)
const BG = T('#2f9a62'), BK = T('#2b2233');
function bikeM(rider) { const g = new THREE.Group(); scene.add(g); const wheels = [];
  for (const x of [-.55, .55]) { const w = add(g, new THREE.TorusGeometry(.32, .035, 8, 24), BK, x, .34, 0, { th: .012 }); add(w, new THREE.CylinderGeometry(.03, .03, .06, 8), T('#c9c9cf'), 0, 0, 0, { rx: Math.PI / 2, ink: false }); wheels.push(w); }
  const tube = (a, b, r = .028) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, a.distanceTo(b), 8), BG); m.position.copy(a.clone().add(b).multiplyScalar(.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); ink(m, .01); g.add(m); };
  const V3 = (x, y) => new THREE.Vector3(x, y, 0);
  tube(V3(-.55, .34), V3(-.1, .38)); tube(V3(-.1, .38), V3(.42, .78)); tube(V3(-.18, .82), V3(-.1, .38)); tube(V3(.42, .78), V3(.55, .34)); tube(V3(-.55, .34), V3(-.18, .82)); tube(V3(.42, .78), V3(.42, 1.0));
  add(g, B(.08, .04, .5), BK, .42, 1.02, 0, { th: .01 }); add(g, B(.26, .07, .14), BK, -.2, .86, 0, { th: .01 });
  add(g, B(.3, .22, .34), T('#e9eef2'), .66, .86, 0, { th: .012 }); add(g, B(.26, .04, .3), snowM, .66, .99, 0, { ink: false });
  add(g, B(.3, .14, .06), BG, -.62, .55, 0, { th: .01 }); // mudguard
  let r = null; if (rider) { r = person(rider.coat, rider); scene.remove(r); g.add(r); r.position.set(-.18, .18, 0); r.rotation.y = Math.PI / 2; r.userData.arms.forEach(a => { a.rotation.x = -1.15; }); }
  return { g, wheels, r }; }
const bikes = [];
const riders = [{ coat: '#2b2a33', beanie: '#d23b3b', scarf: '#ffd23f' }, { coat: '#e9dcc4', mask: '#ffffff' }, { coat: '#24324d', beanie: '#ffd23f' }, { coat: '#2b2a33', scarf: '#3aa17e' }, { coat: '#4b5a3c', beanie: '#f2efe6' }, { coat: '#8a8f9a', mask: '#2b2233' }];
for (let i = 0; i < 6; i++) { const b = bikeM(riders[i]); const dir = i % 2 ? -1 : 1; b.g.rotation.y = dir > 0 ? 0 : Math.PI; bikes.push({ ...b, dir, z: dir > 0 ? 5.7 : 6.9, x0: R(-14, 14), v: dir * R(3.2, 4.4), ph: R(0, 6.28) }); }
// docking station: kiosk + row of parked bikes (facing the river)
const DOCK_X = 8.4;
const parked = []; for (let i = 0; i < 6; i++) { const b = bikeM(null); b.g.rotation.y = -Math.PI / 2; b.g.position.set(DOCK_X + 1.0 + i * .62, .26, 4.85); add(scene, B(.14, .7, .14), T('#5d6b85'), DOCK_X + 1.0 + i * .62, .6, 4.45, { th: .012 }); parked.push(b); }
{ add(scene, B(.7, 2.0, .45), T('#2f9a62'), DOCK_X + .2, 1.25, 4.6, { th: .025 });
  add(scene, B(.56, .5, .05), new THREE.MeshBasicMaterial({ map: ctex(256, 230, (g2, w, h) => { g2.fillStyle = '#ffffff'; g2.fillRect(0, 0, w, h); g2.fillStyle = '#2f9a62'; g2.font = '900 46px "Noto Sans CJK KR"'; g2.textAlign = 'center'; g2.fillText('공공자전거', w / 2, 70); g2.fillStyle = '#2b2233'; g2.font = '900 62px "Noto Sans CJK KR"'; g2.fillText('1시간', w / 2, 140); g2.fillStyle = '#d23b3b'; g2.fillText('1,000원', w / 2, 205); }) }), DOCK_X + .2, 1.75, 4.83, { ink: false, cast: false });
  add(scene, B(.74, .12, .5), snowM, DOCK_X + .2, 2.3, 4.6, { th: .015 }); }
// hero rider arrives and slows at the dock
const heroB = bikeM({ coat: '#3d4a66', beanie: '#ffd23f', scarf: '#d23b3b' });
window.CAM = (t) => { const c1 = ease(Math.min(1, t / 3.5)), camX = THREE.MathUtils.lerp(-2, DOCK_X - .4, c1), sw = ease(Math.min(1, Math.max(0, (t - .8) / 2.7)));
  const P0 = new THREE.Vector3(camX, 11, 64), P1 = new THREE.Vector3(DOCK_X + .5, 4.4, 18.5), L0 = new THREE.Vector3(camX, 5.0, -10), L1 = new THREE.Vector3(DOCK_X - .3, 1.0, 5.4);
  camera.position.lerpVectors(P0, P1, sw); camera.lookAt(new THREE.Vector3().lerpVectors(L0, L1, sw)); camera.fov = THREE.MathUtils.lerp(17, 27, sw); camera.updateProjectionMatrix(); bgG.position.x = camX * .85; };
window.EXTRA = (t) => {
  for (const s2 of stars) s2.sp.visible = false;
  for (const b of bikes) { const x = b.x0 + b.v * t; b.g.position.set(x, .26, b.z); const ang = Math.abs(b.v) * t / .32; b.wheels.forEach(w => w.rotation.z = -ang);
    const ph = ang * .5 + b.ph; b.r.userData.legs[0].rotation.x = -1.0 + Math.sin(ph) * .5; b.r.userData.legs[1].rotation.x = -1.0 - Math.sin(ph) * .5; }
  const arrive = 3.3, d = Math.min(1, t / arrive), hx = DOCK_X - 9 + 8.0 * (1 - Math.pow(1 - d, 2.2));
  heroB.g.position.set(hx, .26, 6.0); const sp = 8.2 * 2.2 * Math.pow(1 - d, 1.2) / arrive; const ang = (hx - (DOCK_X - 9)) / .32; heroB.wheels.forEach(w => w.rotation.z = -ang);
  heroB.r.userData.legs[0].rotation.x = -1.0 + Math.sin(ang * .5) * .5 * Math.min(1, sp); heroB.r.userData.legs[1].rotation.x = -1.0 - Math.sin(ang * .5) * .5 * Math.min(1, sp);
  for (const [r, x0, v, ph] of ripples) { r.position.x = x0 + Math.sin(t * v + ph) * .6; r.scale.x = .8 + .3 * Math.sin(t * 1.5 + ph); }
};
