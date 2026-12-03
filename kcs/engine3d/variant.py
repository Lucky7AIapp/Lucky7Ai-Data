#!/usr/bin/env python3
"""Make a Storybook Seoul scene variant from scene3.html.
usage: variant.py <out.html> <extras.js> [opts as key=val ...]
opts: noshops=1 nostall=1 noveh=1 noscooter=1 nopoles=1 river=1 park=1 farwalk=<zmin,zmax> words=a|b|c
extras.js is injected after the whole scene is built; it may define CAM(t) and EXTRA(t) on window."""
import sys
out, extras, *kv = sys.argv[1:]
opt = dict(a.split('=', 1) for a in kv)
s = open('/home/claude/kcs3d/scene3.html').read()
def rep(a, b, must=True):
    global s
    if a not in s:
        if must: raise SystemExit('anchor missing: ' + a[:80])
        return
    s = s.replace(a, b, 1)

if opt.get('words'):
    a = s.index("const WORDS = ["); b = s.index("];", a) + 2
    s = s[:a] + "const WORDS = " + repr(opt['words'].split('|')).replace("'", "'") + ";" + s[b:]
if opt.get('noshops'):
    rep("let bx = STREET_L; while (bx < STREET_R) { const w = R(4.2, 6.4); building(bx, w); bx += w + R(.05, .2); }", "/* shops removed */")
if opt.get('nopoles'):
    rep("const poles = [];", "const poles = []; if (false)")
if opt.get('nostall'):
    rep("const STALL_X = -3.2;\n{", "const STALL_X = -3.2;\nif (false) {")
    rep("emitter(t => new THREE.Vector3(STALL_X - .5", "if (false) emitter(t => new THREE.Vector3(STALL_X - .5")
    rep("emitter(t => new THREE.Vector3(STALL_X + .5", "if (false) emitter(t => new THREE.Vector3(STALL_X + .5")
if opt.get('noveh'):
    a = s.index("const veh = ["); b = s.index("];", a) + 2
    s = s[:a] + "const veh = [];" + s[b:]
if opt.get('farwalk'):
    z0, z1 = opt['farwalk'].split(',')
    rep("walkers.push({ p, z: R(-7.2, -4.8),", f"walkers.push({{ p, z: R({z0}, {z1}),")
if opt.get('river'):
    # road + far sidewalk become the Han River; near sidewalk becomes the riverside bike path
    rep("const road = add(scene, B(LEN, .2, 8), T('#7d8191'), 0, -.1, 0, { ink: false, cast: false });",
        "const road = add(scene, B(LEN, .2, 34), T('#6fb0dc'), 0, -.25, -13, { ink: false, cast: false });")
    rep("for (let x = STREET_L; x < STREET_R; x += 4) add(scene, B(2, .02, .18), T('#f2efe6'), x, .01, 0, { ink: false, cast: false });", "")
    rep("add(scene, B(LEN, .25, 4), T('#d9cfc4'), 0, .12, -6, { ink: false, cast: false }); // far sidewalk", "")
    rep("for (let x = STREET_L; x < STREET_R; x += 1.2) add(scene, B(.03, .01, 4), T('#b9ada3'), x, .25, -6, { ink: false, cast: false });", "")
    rep("add(scene, B(LEN, .3, .25), T('#efe9e0'), 0, .15, -3.95, { th: .02, cast: false }); // curb", "")
    rep("for (let x = STREET_L; x < STREET_R; x += .55) { const s = add(scene, new THREE.SphereGeometry(R(.25, .45), 12, 8), snowM, x + R(-.2, .2), .3, -4.2 + R(-.1, .1), { th: .02 }); s.scale.y = R(.35, .55); }", "")
    rep("for (let x = STREET_L; x < STREET_R; x += .7) { const s = add(scene, new THREE.SphereGeometry(R(.2, .4), 12, 8), snowM, x + R(-.2, .2), .26, -7.85, { th: .02 }); s.scale.y = .4; }", "")
    rep("// crosswalk\nfor (let i = 0; i < 9; i++)", "// crosswalk\nif (false) for (let i = 0; i < 9; i++)")
    rep("for (let x = STREET_L + 5.5; x < STREET_R; x += 9) tree(x);", "/* trees placed by extras */")
    a = s.index("// back row: Korean apartment blocks"); b = s.index("// ---------- street furniture", a)
    s = s[:a] + s[a:b].replace("-26, { th: .04 }", "-50, { th: .04 }").replace("-22.95, { ink: false", "-46.95, { ink: false").replace("h + .15, -26,", "h + .15, -50,").replace("h = R(14, 20)", "h = R(7, 11)").replace("x += w + R(2, 5)", "x += w + R(6, 12)") + s[b:]
    rep("for (let x = STREET_L + 3; x < STREET_R; x += 9) {", "for (let x = STREET_L + 3; x < STREET_R && false; x += 9) {")
if opt.get('park'):
    rep("const road = add(scene, B(LEN, .2, 8), T('#7d8191'), 0, -.1, 0, { ink: false, cast: false });",
        "const road = add(scene, B(LEN, .2, 8), T('#e9eef5'), 0, -.1, 0, { ink: false, cast: false });")
    rep("for (let x = STREET_L; x < STREET_R; x += 4) add(scene, B(2, .02, .18), T('#f2efe6'), x, .01, 0, { ink: false, cast: false });", "")
    rep("// crosswalk\nfor (let i = 0; i < 9; i++)", "// crosswalk\nif (false) for (let i = 0; i < 9; i++)")
if opt.get('noscooter'):
    rep("scooter.position.set(26 - 9.5 * t, 0, 1.7);", "scooter.visible = false; scooter.position.set(26 - 9.5 * t, 0, 1.7);")
# hooks
rep("// ---------- snow particles ----------", open(extras).read() + "\n// ---------- snow particles ----------")
rep("  camera.position.set(camX, 9.6, 64); camera.lookAt(camX, 7.1, -6); bgG.position.x = camX * .85;",
    "  if (window.CAM) window.CAM(t); else { camera.position.set(camX, 9.6, 64); camera.lookAt(camX, 7.1, -6); bgG.position.x = camX * .85; }")
rep("  composer.render(); return true;", "  if (window.EXTRA) window.EXTRA(t);\n  composer.render(); return true;")
open(out, 'w').write(s)
print('wrote', out)
