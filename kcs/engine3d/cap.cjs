// node cap.cjs <frames|stills> [t...]   serves this folder on :8765, renders '+(process.env.SCENE||'scene.html')+' with renderAt(t)
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript' };
const srv = http.createServer((q, r) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(8765);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => { if (m.type() === 'error') console.log('ERR', m.text()); }); p.on('pageerror', e => console.log('PAGEERR', e.message));
  await p.goto('http://localhost:8765/'+(process.env.SCENE||'scene.html')+''); await p.waitForFunction(() => window.ready, null, { timeout: 120000 });
  const mode = process.argv[2], out = path.join(__dirname, mode === 'frames' ? 'frames' : 'stills'); fs.mkdirSync(out, { recursive: true });
  const ts = mode === 'frames' ? Array.from({ length: 180 }, (_, i) => i / 30) : process.argv.slice(3).map(Number);
  for (const [i, t] of ts.entries()) {
    const t0 = Date.now(); await p.evaluate(t => window.renderAt(t), t);
    await p.screenshot({ path: path.join(out, mode === 'frames' ? `f_${String(i).padStart(4, '0')}.jpg` : `s_${t}.jpg`), type: 'jpeg', quality: 92 });
    if (i % 15 === 0 || mode !== 'frames') console.log('t', t, Date.now() - t0, 'ms');
  }
  await b.close(); srv.close();
})();
