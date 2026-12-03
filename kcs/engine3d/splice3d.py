#!/usr/bin/env python3
# usage: splice3d.py EP A3 NFRAMES  -> appends a Storybook-3D opening (EP/ai/a_NNN.jpg, 30 fps) over SEG[0] until A3 seconds, then flash-cuts to the original scene
import sys
ep, a3, nf = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
p = f'/home/claude/kcs/{ep}/_seg.js'; s = open(p).read()
mark = '// ---- STORYBOOK-3D OPENING ----'
if mark in s: s = s[:s.index(mark)]
s += f"""
{mark}
const A3 = {a3}, A3img = {{ img: null, key: '' }};
const _ld3 = src => new Promise(r => {{ const im = new Image(); im.onload = () => r(im); im.onerror = () => r(null); im.src = src; }});
{{ const _pp = window.pre; window.pre = async t => {{ if (_pp) await _pp(t); if (t < A3 + .05) {{ const key = 'a_' + String(Math.min({nf - 1}, Math.max(0, Math.round(t * 30)))).padStart(3, '0'); if (key !== A3img.key) {{ const im = await _ld3('{ep}/ai/' + key + '.jpg'); if (im) {{ A3img.img = im; A3img.key = key; }} }} }} else {{ A3img.img = null; A3img.key = ''; }} }}; }}
function open3d(g, t) {{ if (A3img.img) g.drawImage(A3img.img, 0, 0, W, H); const gr = g.createLinearGradient(0, 0, 0, 760); gr.addColorStop(0, 'rgba(10,12,24,.55)'); gr.addColorStop(1, 'rgba(10,12,24,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 760);
  if (t > A3 - .18) {{ g.fillStyle = `rgba(255,255,255,${{Math.min(1, Math.max(0, (t - (A3 - .18)) / .18)) * .8}})`; g.fillRect(0, 0, W, H); }} }}
{{ const d0 = SEG[0].draw; SEG[0].draw = (g, t, s0) => t < A3 ? open3d(g, t) : d0(g, t, s0); }}
"""
open(p, 'w').write(s); print('spliced', ep, a3, nf)
