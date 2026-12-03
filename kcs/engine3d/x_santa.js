// ===== variant: "You can book Santa" hook — Storybook Seoul street full of 3D toon Santas walking to doors =====
// FACING RULE: every Santa's rotation.y = atan2(vx, vz) (faces the way he walks); door-knockers face the facade.
hero.position.set(999, 0, 0); hero.visible = false;
for (const w of walkers) if (rnd() < .6 || Math.abs(w.z - 6.4) < 2.6) { w.p.visible = false; w.z = 999; }
// festive string lights across the street
{ const wire2 = new THREE.MeshBasicMaterial({ color: INK });
  for (let x = STREET_L + 2; x < STREET_R; x += 4) { const a = new THREE.Vector3(x, 6.3, ZF + .3), b = new THREE.Vector3(x + 4, 6.0, 4.6), m = a.clone().lerp(b, .5); m.y -= 1.1;
    const cv = new THREE.QuadraticBezierCurve3(a, m, b); scene.add(new THREE.Mesh(new THREE.TubeGeometry(cv, 24, .014, 4), wire2));
    for (let i = 1; i < 14; i++) { const p = cv.getPoint(i / 14); const bb = new THREE.Mesh(new THREE.SphereGeometry(.08, 8, 6), new THREE.MeshBasicMaterial({ color: pick(['#ffe7a3', '#ff9c8a', '#bfe3ff', '#fff4c9']) })); bb.position.copy(p); bb.position.y -= .06; scene.add(bb); } } }
const SRED = T('#d23f38'), SFUR = T('#f7f1e4'), SBLK = T('#2a2427'), SGOLD = T('#e7b43a'), SSKIN = T('#f4c6a3'), SPINK = T('#ef9a86');
function santa3D(kind = 'A') { const g = new THREE.Group(); scene.add(g); const legs = [], knees = [], arms = [];
  for (const s of [-1, 1]) { const l = new THREE.Group(); l.position.set(s * .17, .86, 0); g.add(l); add(l, new THREE.CylinderGeometry(.13, .12, .46, 12), SRED, 0, -.22, 0, { th: .02 });
    const k = new THREE.Group(); k.position.y = -.44; l.add(k); add(k, new THREE.CylinderGeometry(.12, .11, .34, 12), SRED, 0, -.15, 0, { th: .02 });
    add(k, new THREE.TorusGeometry(.13, .055, 8, 16), SFUR, 0, -.3, 0, { rx: Math.PI / 2, th: .012 });
    if (kind === 'A') add(k, new RoundedBoxGeometry(.25, .2, .42, 2, .07), SBLK, 0, -.42, .07, { th: .015 });
    else { add(k, new RoundedBoxGeometry(.25, .17, .42, 2, .07), T('#f4f1ea'), 0, -.43, .07, { th: .015 }); add(k, B(.26, .03, .43), T('#9aa0a8'), 0, -.49, .07, { ink: false }); }
    legs.push(l); knees.push(k); }
  const body = add(g, new THREE.SphereGeometry(.6, 24, 18), SRED, 0, 1.45, .02, { th: .03 }); body.scale.set(1, 1.05, .95);
  add(g, new THREE.TorusGeometry(.52, .11, 10, 28), SFUR, 0, .98, 0, { rx: Math.PI / 2, th: .015 });
  add(g, new THREE.TorusGeometry(.6, .065, 8, 28), SBLK, 0, 1.3, 0, { rx: Math.PI / 2, th: .012 });
  add(g, B(.2, .16, .06), SGOLD, 0, 1.3, .62, { th: .012 });
  add(g, B(.16, .62, .08), SFUR, 0, 1.67, .52, { rx: -.35, th: .012 });
  for (const s of [-1, 1]) { const a = new THREE.Group(); a.position.set(s * .6, 1.86, 0); g.add(a); add(a, new THREE.CapsuleGeometry(.11, .42, 6, 12), SRED, 0, -.28, 0, { th: .02 });
    add(a, new THREE.TorusGeometry(.12, .055, 8, 16), SFUR, 0, -.56, 0, { rx: Math.PI / 2, th: .012 }); add(a, new THREE.SphereGeometry(.12, 12, 10), SBLK, 0, -.68, 0, { th: .012 }); arms.push(a); }
  const hg = new THREE.Group(); hg.position.y = 2.28; g.add(hg);
  add(hg, new THREE.SphereGeometry(.31, 22, 16), SSKIN, 0, 0, 0, { th: .02 });
  const bd = add(hg, new THREE.SphereGeometry(.3, 20, 14), SFUR, 0, -.2, .13, { th: .018 }); bd.scale.set(1.08, kind === 'A' ? 1.25 : 1.0, .8);
  for (const s of [-1, 1]) add(hg, new THREE.SphereGeometry(.1, 12, 10), SFUR, s * .09, -.06, .27, { th: .012 });
  add(hg, new THREE.SphereGeometry(.075, 12, 10), SPINK, 0, .01, .3, { th: .012 });
  const em = new THREE.MeshBasicMaterial({ color: INK }); for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.TorusGeometry(.035, .01, 6, 12, Math.PI), em); e.position.set(s * .11, .08, .285); hg.add(e);
    if (kind === 'A') { const gl = new THREE.Mesh(new THREE.TorusGeometry(.065, .01, 6, 18), new THREE.MeshBasicMaterial({ color: '#7a6150' })); gl.position.set(s * .11, .07, .29); hg.add(gl); add(hg, B(.1, .03, .04), SFUR, s * .11, .16, .27, { th: .01 }); }
    else add(hg, B(.1, .025, .03), T('#1f1a1c'), s * .11, .16, .28, { ink: false });
    const ck = new THREE.Mesh(new THREE.CircleGeometry(.05, 12), new THREE.MeshBasicMaterial({ color: '#f29a8e', transparent: true, opacity: .5 })); ck.position.set(s * .17, -.02, .27); ck.rotation.y = s * .5; hg.add(ck); }
  if (kind === 'B') add(hg, new THREE.SphereGeometry(.31, 18, 12, 0, Math.PI * 2, 0, Math.PI * .45), T('#1f1a1c'), 0, .02, -.04, { th: .015, rx: -.5 });
  const hat = new THREE.Group(); hat.position.y = .16; hg.add(hat); add(hat, new THREE.TorusGeometry(.29, .08, 10, 24), SFUR, 0, 0, 0, { rx: Math.PI / 2 - .2, th: .015 });
  const cone = add(hat, new THREE.ConeGeometry(.29, .6, 18), SRED, 0, .24, -.12, { rx: -.75, th: .018 }); const pom = add(hat, new THREE.SphereGeometry(.1, 12, 10), SFUR, 0, .38, -.42, { th: .012 });
  const sack = add(g, new THREE.SphereGeometry(.55, 18, 14), kind === 'A' ? T('#f3ecdf') : T('#c8362f'), .1, 1.95, -.62, { th: .025 }); sack.scale.set(1, 1.1, .95);
  g.userData = { legs, knees, arms, hg, sack, pom, kind }; return g; }
// leg length ~ .9; amplitude .45 rad -> ground per cycle ≈ 4·.9·sin(.45) ≈ 1.57
const S_STRIDE = 1.5;
function walkS(s, ph, moving = true) { const u = s.userData, a = moving ? Math.sin(ph) : 0;
  u.legs[0].rotation.x = -a * .45; u.legs[1].rotation.x = a * .45;   // same gait as the hotel Santa: knees bend BACKWARD (+x)
  u.knees[0].rotation.x = moving ? .95 * Math.max(0, Math.sin(ph + 1.25)) ** 1.5 : 0; u.knees[1].rotation.x = moving ? .95 * Math.max(0, Math.sin(ph + Math.PI + 1.25)) ** 1.5 : 0;
  u.arms[0].rotation.x = a * .55; u.arms[1].rotation.x = -2.5; u.arms[1].rotation.z = -.25;  // right arm holds the sack over the shoulder
  s.children.forEach(c => { if (c !== u.legs[0] && c !== u.legs[1]) c.userData.y0 ??= c.position.y; });
  const bob = moving ? Math.abs(Math.cos(ph)) * .05 : 0; s.children.forEach(c => { if (c.userData.y0 !== undefined) c.position.y = c.userData.y0 + bob; });
  u.sack.rotation.z = Math.sin(ph) * .06; u.pom.position.x = Math.sin(ph - .6) * .05; u.hg.rotation.z = Math.sin(ph) * .03; }
// the hero Santa (tracked by the camera) + a crowd of Santas heading to doors
const heroS = santa3D('A'); heroS.scale.setScalar(.82);
const crowd = [];
for (let i = 0; i < 26; i++) { const s = santa3D(i % 3 === 0 ? 'B' : 'A'); s.scale.setScalar(.82);
  const lane = i % 3; let x0 = R(-26, 26); if (lane === 0 && Math.abs(x0 + 3) < 7) x0 += x0 < -3 ? -8 : 8; const z0 = lane === 0 ? R(7.4, 8.4) : lane === 1 ? R(-7.2, -4.9) : R(-2.5, 2.5);
  const tx = x0 + R(-5, 5), tz = lane === 2 ? (rnd() < .5 ? -7.6 : 5.4) : (lane === 1 ? ZF + .4 : z0);
  const v = new THREE.Vector3(lane === 2 ? tx - x0 : (rnd() < .5 ? -1 : 1) * 6, 0, lane === 2 ? tz - z0 : 0).normalize().multiplyScalar(R(.9, 1.2));
  crowd.push({ s, x0, z0, v, ph: R(0, 6.28) }); }
window.EXTRA = (t) => {
  const hx = -6 + 1.15 * t; heroS.position.set(hx, .25, 6.4); heroS.rotation.y = Math.PI / 2; walkS(heroS, 2 * Math.PI * (1.15 * t) / (S_STRIDE * .82));
  for (const c of crowd) { const x = c.x0 + c.v.x * t, z = c.z0 + c.v.z * t; c.s.position.set(x, .25, z); c.s.rotation.y = Math.atan2(c.v.x, c.v.z);
    walkS(c.s, c.ph + 2 * Math.PI * (c.v.length() * t) / (S_STRIDE * .82)); }
};
window.CAM = (t) => { const hx = -6 + 1.15 * t, u = ease(Math.min(1, Math.max(0, (t - 1.7) / 2.3)));
  const near = new THREE.Vector3(hx + 4.2, 1.8, 20.5), nearL = new THREE.Vector3(hx + .5, 1.35, 6.4);
  const far = new THREE.Vector3(hx * .5, 11.5, 66), farL = new THREE.Vector3(hx * .5, 4.2, -2);
  camera.position.copy(near.lerp(far, u)); camera.lookAt(nearL.lerp(farL, u)); bgG.position.x = camera.position.x * .85; };
