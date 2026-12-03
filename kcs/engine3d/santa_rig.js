// Code-drawn, fully animated Santa (picture-book ink + flat colour). Built facing RIGHT (+x forward) and mirrored for 'L'.
// drawSanta(g, {x, y, h, face:'L'|'R', kind:'A'(classic)|'B'(young neighbour), pose:'walk'|'stand'|'knock'|'give'|'crouch'|'wave', ph, t, knock})
// walk: drive ph from distance travelled, ph = 2π·dist/(SANTA_STRIDE·h), so the planted foot never slides. Lowest foot is pinned to y=0 each frame.
(function () {
  const INK = '#3a2618', RED = '#d4403a', RED2 = '#b0302c', FUR = '#f8f1e4', FUR2 = '#dccfba', SKIN = '#f6c9a6', BOOT = '#2c2420', MIT = '#29292d', GOLD = '#e7b43a';
  const L1 = .18, L2 = .17, LEGR = .066, ARMR = .05, AMP = .44;
  window.SANTA_STRIDE = 2 * 2 * (L1 + L2) * Math.sin(AMP) * .9;
  const P = (x, y) => ({ x, y }), add = (a, b) => P(a.x + b.x, a.y + b.y), dir = (a, l) => P(Math.sin(a) * l, Math.cos(a) * l);
  let g, LW;
  function ink(fill, w = 1) { g.fillStyle = fill; g.fill(); g.lineWidth = LW * w; g.strokeStyle = INK; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }
  function limb(pts, r, col) { // seamless limb: ink pass then colour pass (no joint circles)
    for (const [w, c] of [[r * 2 + LW * 2, INK], [r * 2, col]]) { g.beginPath(); g.moveTo(pts[0].x, pts[0].y); for (const p of pts.slice(1)) g.lineTo(p.x, p.y); g.lineWidth = w; g.strokeStyle = c; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(); } }
  function fur(cx, cy, w, h, rot = 0, n = 7) { g.save(); g.translate(cx, cy); g.rotate(rot); g.beginPath(); g.moveTo(-w / 2, -h / 2);
    for (let i = 1; i <= n; i++) { const x = -w / 2 + w * i / n; g.quadraticCurveTo(x - w / n / 2, -h / 2 - h * .4, x, -h / 2); }
    g.quadraticCurveTo(w / 2 + h * .45, 0, w / 2, h / 2);
    for (let i = n - 1; i >= 0; i--) { const x = -w / 2 + w * i / n; g.quadraticCurveTo(x + w / n / 2, h / 2 + h * .4, x, h / 2); }
    g.quadraticCurveTo(-w / 2 - h * .45, 0, -w / 2, -h / 2); ink(FUR); g.restore(); }
  function puff(c, r, n = 7) { g.beginPath(); for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, px = c.x + Math.cos(a) * r, py = c.y + Math.sin(a) * r;
      i ? g.quadraticCurveTo(c.x + Math.cos(a - Math.PI / n) * r * 1.3, c.y + Math.sin(a - Math.PI / n) * r * 1.3, px, py) : g.moveTo(px, py); } g.closePath(); ink(FUR); }
  function legJ(hip, a, b) { const knee = add(hip, dir(a, L1)); return { knee, ank: add(knee, dir(a - b, L2)) }; }
  function foot(ank, sh, ft, kind, near) { // sh = shin angle
    g.save(); g.translate(ank.x, ank.y); g.rotate(ft); g.beginPath();
    if (kind === 'A') { g.moveTo(-.06, -.045); g.lineTo(.04, -.05); g.quadraticCurveTo(.135, -.04, .14, .02); g.lineTo(.14, .05); g.lineTo(-.065, .05); g.quadraticCurveTo(-.075, 0, -.06, -.045); ink(near ? BOOT : '#1f1916');
      g.beginPath(); g.moveTo(-.065, .05); g.lineTo(.14, .05); g.lineWidth = LW * 2.2; g.strokeStyle = '#141010'; g.stroke(); g.restore(); fur(ank.x, ank.y - .045, .15, .05, -sh, 6); }
    else { g.moveTo(-.06, -.035); g.lineTo(.03, -.04); g.quadraticCurveTo(.135, -.03, .145, .02); g.lineTo(.145, .05); g.lineTo(-.07, .05); g.quadraticCurveTo(-.08, 0, -.06, -.035); ink(near ? '#f5f2ea' : '#d9d5cc');
      g.lineWidth = LW * .9; g.strokeStyle = '#9aa0a8'; g.beginPath(); g.moveTo(-.07, .033); g.lineTo(.145, .033); g.moveTo(-.01, -.03); g.lineTo(.035, .015); g.moveTo(.025, -.035); g.lineTo(.07, .012); g.stroke(); g.restore(); }
  }
  function gift(c, s, rot = 0) { g.save(); g.translate(c.x, c.y); g.rotate(rot); g.beginPath(); g.roundRect(-.085 * s, -.075 * s, .17 * s, .15 * s, .012); ink('#2f7d4e');
    g.fillStyle = GOLD; g.fillRect(-.013 * s, -.075 * s, .026 * s, .15 * s); g.fillRect(-.085 * s, -.013 * s, .17 * s, .026 * s);
    g.beginPath(); g.ellipse(-.032 * s, -.09 * s, .036 * s, .02 * s, -.4, 0, 7); g.ellipse(.032 * s, -.09 * s, .036 * s, .02 * s, .4, 0, 7); ink(RED); g.restore(); }
  function sack(hand, kind, sw) { const [c1, c2] = kind === 'A' ? ['#f3ecdf', '#d6c9b2'] : ['#c8362f', '#9e2924'];
    const c = add(hand, P(-.2 - sw * .02, .1 + Math.abs(sw) * .01));
    g.save(); g.translate(c.x, c.y); g.rotate(-.5 + sw * .08); g.beginPath(); g.moveTo(-.2, .02); g.bezierCurveTo(-.22, -.16, .1, -.2, .16, -.08); g.bezierCurveTo(.22, .04, .12, .17, -.04, .17); g.bezierCurveTo(-.16, .17, -.2, .1, -.2, .02); ink(c1);
    g.beginPath(); g.moveTo(-.08, -.08); g.quadraticCurveTo(-.02, 0, -.1, .09); g.moveTo(.05, -.1); g.quadraticCurveTo(.09, -.02, .03, .07); g.lineWidth = LW * .8; g.strokeStyle = c2; g.stroke(); g.restore();
    g.beginPath(); g.moveTo(c.x + .1, c.y - .14); g.quadraticCurveTo(hand.x - .03, hand.y + .02, hand.x + .01, hand.y - .01); g.quadraticCurveTo(hand.x + .03, hand.y + .05, c.x + .16, c.y - .05); g.closePath(); ink(c1); }
  function head(hc, kind, t, sw) {
    if (kind === 'B') { g.beginPath(); g.moveTo(hc.x - .1, hc.y - .06); g.quadraticCurveTo(hc.x - .13, hc.y + .06, hc.x - .05, hc.y + .07); g.lineTo(hc.x - .03, hc.y - .07); g.closePath(); ink('#1f1a1c'); }
    g.beginPath(); g.ellipse(hc.x + .01, hc.y, .105, .108, 0, 0, 7); ink(SKIN);
    g.beginPath(); g.ellipse(hc.x - .04, hc.y + .015, .024, .032, 0, 0, 7); ink(SKIN);
    const bl = kind === 'A' ? .25 : .2, by = Math.sin(sw) * .008; g.beginPath(); g.moveTo(hc.x - .03, hc.y + .02);
    g.bezierCurveTo(hc.x - .07, hc.y + .13, hc.x - .02, hc.y + bl, hc.x + .055, hc.y + bl + by); g.bezierCurveTo(hc.x + .11, hc.y + bl - .03, hc.x + .15, hc.y + .14, hc.x + .125, hc.y + .05);
    g.bezierCurveTo(hc.x + .09, hc.y + .075, hc.x + .02, hc.y + .07, hc.x - .03, hc.y + .02); ink(FUR);
    g.beginPath(); for (let i = 0; i < 4; i++) { const yy = hc.y + .09 + i * .035; g.moveTo(hc.x + .005 + i * .01, yy); g.quadraticCurveTo(hc.x + .04 + i * .01, yy + .015, hc.x + .07, yy - .005); } g.lineWidth = LW * .7; g.strokeStyle = FUR2; g.stroke();
    if (kind === 'B') { g.beginPath(); g.moveTo(hc.x - .03, hc.y + .03); g.lineTo(hc.x - .055, hc.y - .035); g.lineWidth = LW * .8; g.strokeStyle = '#cfc8bb'; g.stroke(); }
    puff(P(hc.x + .1, hc.y + .065), .033, 6); puff(P(hc.x + .055, hc.y + .07), .028, 6);
    g.beginPath(); g.arc(hc.x + .113, hc.y + .02, .025, 0, 7); ink('#f09a86');
    g.beginPath(); g.ellipse(hc.x + .055, hc.y + .045, .028, .017, 0, 0, 7); g.fillStyle = 'rgba(235,120,110,.45)'; g.fill();
    const bk = (t % 3.3) < .11; g.beginPath(); g.moveTo(hc.x + .045, hc.y - .015); g.quadraticCurveTo(hc.x + .065, hc.y - (bk ? .013 : .034), hc.x + .085, hc.y - .015); g.lineWidth = LW * 1.2; g.strokeStyle = INK; g.stroke();
    if (kind === 'A') { g.beginPath(); g.arc(hc.x + .066, hc.y - .017, .03, 0, 7); g.lineWidth = LW * .9; g.strokeStyle = '#7a6150'; g.stroke(); g.beginPath(); g.moveTo(hc.x + .036, hc.y - .022); g.lineTo(hc.x - .025, hc.y - .02); g.stroke();
      g.beginPath(); g.ellipse(hc.x + .062, hc.y - .058, .034, .013, -.12, 0, 7); ink(FUR, .7); }
    else { g.beginPath(); g.moveTo(hc.x + .04, hc.y - .05); g.quadraticCurveTo(hc.x + .065, hc.y - .062, hc.x + .09, hc.y - .05); g.lineWidth = LW * 1.4; g.strokeStyle = '#1f1a1c'; g.stroke(); }
    const s2 = Math.sin(sw - .8) * .03, tip = P(hc.x - .2 + s2, hc.y - .1 + Math.abs(s2) * .4);
    g.beginPath(); g.moveTo(hc.x + .11, hc.y - .085); g.quadraticCurveTo(hc.x + .09, hc.y - .27, hc.x - .05, hc.y - .27); g.quadraticCurveTo(tip.x + .02, tip.y - .13, tip.x, tip.y);
    g.quadraticCurveTo(tip.x + .07, tip.y - .06, hc.x - .07, hc.y - .17); g.quadraticCurveTo(hc.x - .1, hc.y - .12, hc.x - .115, hc.y - .055); g.closePath(); ink(RED);
    g.save(); g.clip(); g.fillStyle = 'rgba(90,10,10,.22)'; g.beginPath(); g.ellipse(hc.x - .12, hc.y - .2, .08, .05, -.5, 0, 7); g.fill(); g.restore();
    fur(hc.x, hc.y - .07, .235, .055, -.13, 8); puff(tip, .038, 7); }
  function torso(hip, lean) { g.save(); g.translate(hip.x, hip.y); g.rotate(lean);
    const bp = () => { g.beginPath(); g.moveTo(-.09, -.35); g.bezierCurveTo(.08, -.39, .22, -.28, .21, -.13); g.bezierCurveTo(.21, -.05, .19, -.01, .17, .02); g.lineTo(-.14, .02); g.bezierCurveTo(-.17, -.08, -.17, -.28, -.09, -.35); g.closePath(); }; bp(); ink(RED);
    g.beginPath(); g.moveTo(.08, -.34); g.quadraticCurveTo(.19, -.26, .2, -.14); g.lineWidth = LW * .7; g.strokeStyle = RED2; g.stroke();
    g.save(); bp(); g.clip(); const sh = g.createLinearGradient(-.17, 0, .21, 0); sh.addColorStop(0, 'rgba(90,10,10,.28)'); sh.addColorStop(.45, 'rgba(90,10,10,0)'); sh.addColorStop(.8, 'rgba(255,220,200,.10)'); g.fillStyle = sh; g.fillRect(-.2, -.4, .45, .5);
    for (let i = 0; i < 70; i++) { const sx = -.16 + ((i * 53) % 37) / 37 * .36, sy = -.35 + ((i * 29) % 41) / 41 * .38; g.fillStyle = i % 2 ? 'rgba(255,230,220,.10)' : 'rgba(80,10,10,.10)'; g.fillRect(sx, sy, .006, .006); } g.restore();
    fur(.015, .025, .33, .06, 0, 9);
    g.beginPath(); g.moveTo(-.165, -.13); g.lineTo(.205, -.135); g.lineTo(.2, -.085); g.lineTo(-.16, -.08); g.closePath(); ink('#232023');
    g.beginPath(); g.roundRect(.13, -.145, .07, .07, .01); g.fillStyle = GOLD; g.fill(); g.lineWidth = LW * .8; g.strokeStyle = INK; g.stroke(); g.fillStyle = '#232023'; g.fillRect(.147, -.128, .036, .036);
    fur(.18, -.255, .19, .05, Math.PI / 2 - .3, 6); g.restore(); }
  const mitt = (p, rot) => { g.beginPath(); g.ellipse(p.x, p.y, .046, .041, rot, 0, 7); ink(MIT); };
  function armDraw(sh, a1, a2, col) { const el = add(sh, dir(a1, .14)), wr = add(el, dir(a1 + a2, .13)); limb([sh, el, wr], ARMR, col);
    fur(wr.x, wr.y, .1, .045, -(a1 + a2) + Math.PI / 2, 5); const hp = add(wr, dir(a1 + a2, .045)); return hp; }

  window.drawSanta = function (ctx, o) {
    g = ctx; const h = o.h, t = o.t || 0, kind = o.kind || 'A', pose = o.pose || 'walk', ph = o.ph || 0;
    g.save(); g.translate(o.x, o.y); g.scale(h * (o.face === 'L' ? -1 : 1), h); LW = 2.3 / h * Math.max(1, h / 420);
    let aN, bN, aF, bF, ftN = 0, ftF = 0, lean = .05, freeArm = [.1, .35], carry = true, giftHands = false, sw = t * 1.5;
    if (pose === 'walk') { aN = AMP * Math.sin(ph); aF = -aN; const flex = p => .1 + .8 * Math.max(0, Math.sin(p + 1.15)) ** 1.6; bN = flex(ph); bF = flex(ph + Math.PI);
      const fa = p => -.3 * Math.max(0, Math.cos(p + .35)) ** 2 + .35 * Math.max(0, -Math.sin(p - .2)) ** 3; ftN = fa(ph); ftF = fa(ph + Math.PI);
      freeArm = [.5 * Math.sin(ph) + .05, .3 + .3 * Math.max(0, Math.sin(ph))]; lean = .08; sw = ph; }
    else if (pose === 'crouch') { aN = 0; bN = Math.PI / 2; aF = 1.45; bF = 1.45; ftN = .6; ftF = 0; lean = .1; carry = false; giftHands = true; }
    else if (pose === 'give') { aN = .22; bN = .4; aF = -.06; bF = .22; lean = .22; carry = false; giftHands = true; }
    else if (pose === 'knock') { aN = .05; bN = .07; aF = -.05; bF = .07; lean = .05; carry = false; }
    else if (pose === 'wave') { aN = .05; bN = .07; aF = -.05; bF = .07; carry = false; }
    else { aN = .05; bN = .07; aF = -.05; bF = .07; freeArm = [.08 + Math.sin(t * 1.3) * .03, .3]; }
    const ankY = (a, b) => L1 * Math.cos(a) + L2 * Math.cos(a - b), drop = Math.max(ankY(aN, bN), ankY(aF, bF)) + .05, hip = P(0, -drop);
    const hipF = add(hip, P(-.035, 0)), hipN = add(hip, P(.035, 0)), shF = add(hip, P(-.01 - Math.sin(lean) * .3, -.3)), shN = add(hip, P(.04 - Math.sin(lean) * .3, -.3));
    const hc = add(hip, P(-Math.sin(lean) * .45 + .05, -.47));
    // far side: free (swinging) arm behind body when not giving; far leg
    if (!giftHands && pose !== 'wave') { const hp = armDraw(shF, freeArm[0], freeArm[1], RED2); mitt(hp, 0); }
    else if (pose === 'wave') { const hp = armDraw(shF, .05, .25, RED2); mitt(hp, 0); }
    else { const hp = armDraw(shF, (pose === 'crouch' ? .9 : 1.2) - lean, .2, RED2); mitt(hp, 0); }
    const jF = legJ(hipF, aF, bF); limb([hipF, jF.knee, add(jF.ank, dir(aF - bF, -.035))], LEGR, RED2); foot(jF.ank, aF - bF, ftF, kind, false);
    // sack behind the back, held over the near shoulder
    const carryHand = add(hip, P(-.07 - Math.sin(lean) * .3, -.36));
    if (carry) sack(carryHand, kind, Math.sin(sw));
    const jN = legJ(hipN, aN, bN); limb([hipN, jN.knee, add(jN.ank, dir(aN - bN, -.035))], LEGR, RED); foot(jN.ank, aN - bN, ftN, kind, true);
    torso(hip, lean); head(hc, kind, t, sw);
    // near arm: carry (elbow forward-down, hand on shoulder) / knock / wave / give
    if (carry && pose !== 'knock') { const el = add(hip, P(.1 - Math.sin(lean) * .3, -.19)); limb([shN, el, add(carryHand, P(.02, .03))], ARMR, RED); fur(carryHand.x + .025, carryHand.y + .045, .1, .045, .5, 5); mitt(carryHand, .4); }
    else if (pose === 'knock') { const k = o.knock || 0, hp = armDraw(shN, 1.85 - k * .12, -.35 - k * .25, RED); mitt(hp, 0); }
    else if (pose === 'wave') { const hp = armDraw(shN, 2.75, .25 + Math.sin(t * 9) * .35, RED); mitt(hp, 0); }
    else { const hp = armDraw(shN, (pose === 'crouch' ? .95 : 1.25) - lean, .15, RED); mitt(add(hp, P(-.03, .0)), 0); gift(add(hp, P(.05, -.07)), 1.15, -lean * .3); }
    g.restore(); };
})();
