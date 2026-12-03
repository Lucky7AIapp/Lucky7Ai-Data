# Real Seoul district map -> SVG fragment. KOSTAT 2013 boundaries (southkorea/seoul-maps).
import json, math
from collections import Counter
D = json.load(open('/home/claude/geo/seoul_municipalities_geo.json'))
NORTH = {'Jongno-gu','Jung-gu','Yongsan-gu','Seongdong-gu','Gwangjin-gu','Dongdaemun-gu','Jungnang-gu','Seongbuk-gu','Gangbuk-gu','Dobong-gu','Nowon-gu','Eunpyeong-gu','Seodaemun-gu','Mapo-gu'}
def rings(f):
    g = f['geometry']; cs = g['coordinates']
    return [p[0] for p in cs] if g['type'] == 'MultiPolygon' else [cs[0]]
lon0, lat0 = 126.975, 37.565; kx = math.cos(math.radians(lat0))
allp = [pt for f in D['features'] for r in rings(f) for pt in r]
xs = [(p[0]-lon0)*kx for p in allp]; ys = [-(p[1]-lat0) for p in allp]
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
def proj(w, x0, y0):
    s = w / (maxx - minx)
    return (lambda p: (x0 + ((p[0]-lon0)*kx - minx)*s, y0 + (-(p[1]-lat0) - miny)*s)), s, (maxy-miny)*s
def river_edges():
    side = {}
    cnt = Counter()
    for f in D['features']:
        n = f['properties']['name_eng'] in NORTH
        for r in rings(f):
            for a, b in zip(r, r[1:]):
                k = tuple(sorted([(round(a[0],6),round(a[1],6)),(round(b[0],6),round(b[1],6))]))
                side.setdefault(k, set()).add(n)
    return [k for k, v in side.items() if v == {True, False}]
RIV = river_edges()
def svg(w, x0, y0, style, labels=None, extra=''):
    P, s, H = proj(w, x0, y0); out = []
    # districts
    for f in D['features']:
        ne = f['properties']['name_eng'].replace('-gu', '')
        fill, stroke, sw, filt = style(ne)
        d = ' '.join('M' + ' L'.join(f'{P(p)[0]:.1f},{P(p)[1]:.1f}' for p in r) + 'Z' for r in rings(f))
        out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {filt}/>')
    # river along north/south shared boundary
    rd = ' '.join(f'M{P(a)[0]:.1f},{P(a)[1]:.1f} L{P(b)[0]:.1f},{P(b)[1]:.1f}' for a, b in RIV)
    rw = 0.9 / 111 * s  # ~0.9 km wide
    out.insert(len(out), f'<path d="{rd}" stroke="#4F8FD9" stroke-width="{rw:.1f}" stroke-linecap="round" fill="none" opacity=".9"/>')
    # labels at centroids
    if labels:
        for f in D['features']:
            ne = f['properties']['name_eng'].replace('-gu', '')
            if ne not in labels: continue
            r = max(rings(f), key=len); pts = [P(p) for p in r]
            A = cx = cy = 0
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                c = x1*y2 - x2*y1; A += c; cx += (x1+x2)*c; cy += (y1+y2)*c
            cx /= 3*A; cy /= 3*A
            dx, dy, txt, col = labels[ne]
            out.append(f'<text x="{cx+dx:.0f}" y="{cy+dy:.0f}" text-anchor="middle" font-family="M" font-weight="900" font-size="{txt[1]}" fill="{col}" style="paint-order:stroke" stroke="{'#FFC94D' if col=='#10131F' else 'rgba(10,14,28,.85)'}" stroke-width="{0 if col=='#10131F' else 7}">{txt[0]}</text>')
    return f'<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><defs><filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>{"".join(out)}{extra}</svg>', H
if __name__ == '__main__':
    print(len(RIV), 'river segs')
