#!/usr/bin/env python3
# KCS carousel builder: slides as HTML (1080x1350) -> PNG/JPG via Playwright. Usage: build.py <deck>
import sys, os, json, base64, pathlib
sys.path.insert(0, '/home/claude/geo'); import seoulmap
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).parent
SH = ROOT.parent / 'shared'
COATS = ROOT.parent / 'assets' / 'coats'

def b64(p): return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def coat(name, h, extra=''): return f'<img src="{b64(COATS / (name + ".png"))}" style="height:{h}px;{extra}">'

CSS = f'''
@font-face{{font-family:M;font-weight:700;src:url({b64(SH/'fonts/Montserrat-700.ttf').replace('image/png','font/ttf')})}}
@font-face{{font-family:M;font-weight:800;src:url({b64(SH/'fonts/Montserrat-800.ttf').replace('image/png','font/ttf')})}}
@font-face{{font-family:M;font-weight:900;src:url({b64(SH/'fonts/Montserrat-900.ttf').replace('image/png','font/ttf')})}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;font-family:M,'Noto Sans CJK KR',sans-serif;color:#FAF3E6;background:linear-gradient(180deg,#111830,#1E2A50);position:relative;overflow:hidden}}
.top{{position:absolute;top:44px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:46px}} .pill{{border:3px solid #66D6BE;color:#66D6BE;border-radius:40px;padding:8px 22px;font-weight:800;font-size:24px}}
.n{{position:absolute;bottom:40px;right:60px;font-weight:800;font-size:26px;color:rgba(250,243,230,.55)}}
.src{{position:absolute;bottom:40px;left:60px;right:200px;font-weight:700;font-size:19px;color:rgba(250,243,230,.5);line-height:1.3}}
.eye{{font-weight:800;font-size:30px;color:#66D6BE;letter-spacing:1px}}
h1{{font-weight:900;font-size:92px;line-height:1.02;color:#FFC94D}} h2{{font-weight:900;font-size:64px;line-height:1.05}}
.gold{{color:#FFC94D}} .coral{{color:#FF5E4D}} .mint{{color:#66D6BE}}
.card{{background:rgba(14,16,30,.85);border-radius:28px;padding:26px 32px;border:3px solid rgba(250,243,230,.12)}}
.row{{display:flex;gap:22px;align-items:center}} .big{{font-weight:900;font-size:40px}} .t{{font-weight:700;font-size:36px;line-height:1.38}}
.k{{position:absolute;width:150px;right:50px;bottom:110px}}
'''

def page(body, n, total, src='', kicker='KOREA CHEAT SHEET'):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><img src="{b64(SH/'img/logo-h.png')}"><div class="pill">{kicker}</div></div>{body}
<div class="src">{src}</div><div class="n">{n}/{total}</div></body></html>'''

def render(deck, slides):
    out = ROOT / deck; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, html in enumerate(slides, 1):
            pg.set_content(html); pg.wait_for_timeout(250)
            pg.screenshot(path=str(out / f'{deck}_{i:02d}.jpg'), type='jpeg', quality=92)
        b.close()
    print(deck, len(slides), 'slides')

# ---------------- DECK 1: coat ladder ----------------
def deck_coats():
    T = 6; S = []
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">KOREA, 2011 → TODAY</div><h1 style="margin-top:14px">The winter-coat<br>class system</h1>
<div class="t" style="margin-top:26px;max-width:900px">Korean teens ranked each other by their puffer. Swipe to see the ladder 👉</div></div>
<div style="position:absolute;bottom:120px;left:0;right:0;display:flex;justify-content:center;align-items:flex-end;gap:6px">{coat('coat_budget_navy',330)}{coat('coat_short_puffer_yellow',360)}{coat('coat_expedition_red',420)}{coat('coat_long_black',470)}{coat('coat_luxury_black',430)}</div>''', 1, T, kicker='SAVE THIS'))
    def pyr(rows, top=330):
        h = ''; n = len(rows); W = 560; rh = 150 if n == 4 else 118
        for i, (lab, sub, col, c, hi) in enumerate(rows):
            w0, w1 = W * i / n, W * (i + 1) / n; y = top + i * rh; cy = y + rh / 2
            pts = f'{300 - w0/2},{y+3} {300 + w0/2},{y+3} {300 + w1/2},{y+rh-3} {300 - w1/2},{y+rh-3}'
            h += f'<polygon points="{pts}" fill="{col if hi else "rgba(14,16,30,.9)"}" stroke="{col}" stroke-width="4"/>'
            h += f'<line x1="{300 + (w0+w1)/4 + 10}" y1="{cy}" x2="600" y2="{cy}" stroke="{col}" stroke-width="3" stroke-dasharray="6 8"/>'
            img = coat(c, int(rh * (0.62 if i == 0 else .9)), '')
            h += f'<foreignObject x="{300-120}" y="{y + (rh*.3 if i==0 else rh*.05)}" width="240" height="{rh}"><div xmlns="http://www.w3.org/1999/xhtml" style="display:flex;justify-content:center">{img}</div></foreignObject>'
            h += f'<foreignObject x="610" y="{cy-50}" width="420" height="100"><div xmlns="http://www.w3.org/1999/xhtml" style="height:100px;display:flex;flex-direction:column;justify-content:center;align-items:center;border:3px solid {col};border-radius:18px;background:{col if hi else "rgba(14,16,30,.9)"};color:{"#10131F" if hi else "#FAF3E6"};font-family:M;font-weight:900;font-size:30px;text-align:center">{lab}<div style="font-size:21px;font-weight:800;color:{"#10131F" if hi else col}">{sub}</div></div></foreignObject>'
        return f'<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{h}</svg>'
    S.append(page(f'''<div style="position:absolute;top:150px;left:60px;right:60px"><div class="eye">THE 2011 CHART</div><h2 style="margin-top:8px">Ranked by <span class="coral">model</span>,<br>not by color</h2></div>
{pyr([('HIMALAYAN 👑','≈₩700,000 · top rank','#FFC94D','coat_expedition_red',1),('…','','#8892B0','coat_long_black',0),('…','','#8892B0','coat_budget_navy',0),('NUPTSE','≈₩250,000 · "loser"','#1B998B','coat_short_puffer_yellow',0)], 360)}''', 2, T, 'Korea Times (Dec 22, 2011): an online chart ranked students by their North Face jacket. In one class, 35 of 40 students wore the brand.'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">THE NICKNAME</div><h1 style="margin-top:10px;font-size:110px">등골<br>브레이커</h1>
<h2 style="margin-top:18px">"Backbone breaker"</h2><div class="t" style="margin-top:20px;max-width:620px">The coat breaks your parents' backs, because they're the ones paying for it.</div></div>
<div style="position:absolute;right:40px;bottom:140px;transform:rotate(-12deg)">{coat('coat_short_puffer_yellow',520)}</div>''', 3, T, 'Seoul Shinmun (Dec 4, 2021).'))
    S.append(page(f'''<div style="position:absolute;top:150px;left:60px;right:60px"><div class="eye">THE NEW CHART (2020)</div><h2 style="margin-top:8px">Top tier: <span class="gold">"our family heirloom"</span></h2></div>
{pyr([('OUR FAMILY HEIRLOOM','Moncler · Nigel Cabourn · ₩1–5M','#FFC94D','coat_luxury_black',1),('HAND IT DOWN','','#C9A0E8','coat_long_black',0),('WEAR IT 10 YEARS','','#9AD3B8','coat_expedition_red',0),('SURVIVE 5 YEARS','','#8FB3E8','coat_short_puffer_yellow',0),('WARM IS ENOUGH','','#F2C46A','coat_budget_navy',0),('JUST THROW IT ON','≈₩100,000','#FF5E4D','coat_budget_navy',1)], 360)}''', 4, T, 'A price-comparison site\'s 2020 "padding hierarchy," via Seoul Shinmun (Dec 4, 2021). Tier names translated.'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">TODAY</div><h1 style="margin-top:10px">강남 교복</h1><h2 style="margin-top:10px">the "Gangnam school uniform"</h2></div>
<div style="position:absolute;top:560px;left:0;right:0;display:flex;justify-content:center;gap:0">{''.join(coat('coat_luxury_black',260,'margin:0 -14px') for _ in range(5))}</div>
<div class="card" style="position:absolute;left:60px;right:60px;top:900px"><div class="t">Moncler Korea sales</div><div class="row" style="margin-top:12px"><div class="big" style="color:rgba(250,243,230,.6)">₩101B</div><div class="t">2018</div><div class="big">→</div><div class="big gold">₩332.3B</div><div class="t">2023</div></div></div>''', 5, T, 'Seoul Shinmun (Feb 9, 2025).'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">THE CATCH</div><h1 style="margin-top:10px">Once everyone has it,<br>it ranks no one.</h1>
<div class="t" style="margin-top:30px;max-width:900px">So the top of the ladder keeps moving up. ⬆️</div><div class="card" style="margin-top:60px"><div class="big gold">What's the "uniform" where you live? 👇</div><div class="t" style="margin-top:10px">Watch the full reel on our page.</div></div></div>
<img class="k" src="{b64(SH/'img/kkachi_wink.png')}">''', 6, T, 'Coats are AI-generated generic illustrations, no real brands shown.'))
    render('coats', S)

# ---------------- DECK 2: coat trends this winter ----------------
def deck_trend():
    T = 6; S = []
    tint = lambda f: f'filter:{f};'
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">WINTER 2026 · KOREA</div><h1 style="margin-top:12px">Is the black<br>long puffer<br><span class="coral">over?</span></h1>
<div class="t" style="margin-top:24px">What Korea is actually buying this winter 👉</div></div>
<div style="position:absolute;right:80px;bottom:120px">{coat('coat_long_black',640,'filter:grayscale(1) brightness(.8)')}</div>''', 1, T, kicker='TREND CHECK'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">TREND #1</div><h2 style="margin-top:8px">The <span class="mint">lightweight</span> puffer</h2>
<div style="margin-top:40px;font-weight:900;font-size:200px;line-height:1" class="gold">+718%</div><div class="t" style="margin-top:10px">sales of lightweight padded jackets on Musinsa in August, vs a year earlier</div>
<div class="card" style="margin-top:40px"><div class="t">💸 Light down from about <b class="gold">₩60,000–130,000</b> at budget brands. Several drops sold out on day one.</div></div></div>
<div style="position:absolute;right:40px;bottom:120px">{coat('coat_budget_navy',360)}</div>''', 2, T, 'Herald Business (Oct 22, 2026) · The Star / Korea Herald (Oct 24, 2026).'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">TREND #2</div><h2 style="margin-top:8px">Goodbye black,<br>hello <span style="color:#B8F2D8">mint</span>, <span style="color:#FFF07A">lemon</span>, <span style="color:#C9A0E8">purple</span></h2></div>
<div style="position:absolute;top:560px;left:0;right:0;display:flex;justify-content:center;gap:10px">{coat('coat_budget_navy',330,tint('hue-rotate(-55deg) saturate(.45) brightness(3.4)'))}{coat('coat_budget_navy',330,tint('hue-rotate(195deg) saturate(2.2) brightness(3.4)'))}{coat('coat_budget_navy',330,tint('hue-rotate(40deg) saturate(1.5) brightness(1.8)'))}</div>
<div class="card" style="position:absolute;left:60px;right:60px;top:940px"><div class="t">🔎 Zigzag searches, Jul–Sep vs last year: <b style="color:#C9A0E8">"purple" +740%</b> · <b style="color:#FFF07A">"lemon" 8×</b> · <b style="color:#B8F2D8">"mint" 5×</b></div></div>''', 3, T, 'Korea Herald via The Star (Oct 26, 2026). Colors shown are illustrations.'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">TREND #3</div><h2 style="margin-top:8px">Sheer, thin, <span class="gold">no quilting</span></h2>
<div class="t" style="margin-top:30px">Brands now compete on fabric:</div>
<div class="card" style="margin-top:20px"><div class="t">🪶 Ultra-thin 7–10 denier shells you can see the down through</div></div>
<div class="card" style="margin-top:16px"><div class="t">🧵 Fewer visible stitches, quilt-free looks</div></div>
<div class="card" style="margin-top:16px"><div class="t">⚖️ Jackets as light as ~320 g</div></div>
<div class="card" style="margin-top:16px"><div class="t">🧥 Worn alone in fall, layered under a coat in winter</div></div></div>''', 4, T, 'Herald Business (Oct 22, 2026).'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">SO… IS THE LONG PUFFER DEAD?</div><h2 style="margin-top:8px">Not dead.<br><span class="gold">Just not the status piece.</span></h2>
<div class="t" style="margin-top:30px;max-width:640px">Light puffers have been the trend for 3 winters since the long-padding craze. The long black coat is now the practical pick for the deep cold, not the one people show off.</div></div>
<div style="position:absolute;right:60px;bottom:130px">{coat('coat_long_black',560)}</div>''', 5, T, 'Herald Business (Oct 22, 2026). Opinion based on reported sales and search trends.'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">YOUR TURN</div><h1 style="margin-top:10px">Light &amp; colorful,<br>or long &amp; black?</h1><div class="card" style="margin-top:60px"><div class="big gold">Comment 🖤 or 💜 👇</div><div class="t" style="margin-top:10px">And see how Korea's coat class system started in our reel.</div></div></div>
<img class="k" src="{b64(SH/'img/kkachi_wink.png')}">''', 6, T, 'Coats are AI-generated generic illustrations, no real brands shown.'))
    render('trend', S)

# ---------------- DECK 3: Incheon arrival checklist ----------------
def deck_incheon():
    T = 7; S = []
    S.append(page('''<div style="position:absolute;top:190px;left:60px;right:60px"><div class="eye">FLYING TO KOREA? ✈️🇰🇷</div><h1 style="margin-top:12px">Incheon arrival<br>checklist</h1>
<div class="t" style="margin-top:26px">From booking to the train into Seoul. <b class="gold">Save it for your flight.</b> 👉</div>
<div class="card" style="margin-top:70px"><div class="t">1 · Before you fly: which form?<br>2 · Landing<br>3 · Bags + customs<br>4 · You're out<br>✅ Screenshot checklist</div></div></div>''', 1, T, kicker='SAVE THIS'))
    S.append(page('''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">STEP 1 · BEFORE YOU FLY</div><h2 style="margin-top:8px">Which form do<br>you need? 🛂</h2>
<div class="card" style="margin-top:36px;border-color:#66D6BE"><div class="big mint">🇺🇸 🇨🇦 U.S. &amp; Canada</div><div class="t" style="margin-top:8px">No K-ETA needed (waiver through end of 2027). Fill the free <b>e-Arrival Card</b> at e-arrivalcard.go.kr, within 3 days before you land.</div></div>
<div class="card" style="margin-top:22px;border-color:#FFC94D"><div class="big gold">🇲🇽 🇧🇷 🇨🇱 🇨🇴 🇵🇪 🇦🇷</div><div class="t" style="margin-top:8px">Visa-free, but you need a <b>K-ETA</b> (~₩10,000, apply 3+ days before, valid 3 years). With a K-ETA you skip the arrival card.</div></div>
<div class="card" style="margin-top:22px;border-color:#FF5E4D"><div class="big coral">🛂 Not visa-free?</div><div class="t" style="margin-top:8px">(e.g. Bolivia, Cuba) You need a visa.</div></div></div>''', 2, T, 'k-eta.go.kr · e-arrivalcard.go.kr · Korea.net. Rules change: check before you fly.'))
    S.append(page('''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">STEP 2 · LANDING</div><h2 style="margin-top:8px">Follow the signs</h2>
<div class="card" style="margin-top:36px"><div class="t">👉 <b>Arrivals</b> → the <b class="gold">FOREIGNER</b> line</div></div>
<div class="card" style="margin-top:20px"><div class="t">🖐️ Passport, fingerprints and a photo</div></div>
<div class="card" style="margin-top:20px"><div class="t">🏨 Keep your hotel address handy (screenshot it)</div></div>
<div class="card" style="margin-top:20px"><div class="t">🔋 Charge your phone before you land: you'll need it for maps and your eSIM</div></div></div>''', 3, T, 'Korea.net · Incheon Airport.'))
    S.append(page('''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">STEP 3 · BAGS + CUSTOMS</div><h2 style="margin-top:8px">Green lane or red?</h2>
<div class="card" style="margin-top:36px;border-color:#66D6BE"><div class="big mint">✅ NOTHING TO DECLARE</div><div class="t" style="margin-top:8px">Under <b>$800</b> in goods and under <b>$10,000</b> in cash</div></div>
<div class="card" style="margin-top:22px;border-color:#FF5E4D"><div class="big coral">🚫🥩 NO MEAT</div><div class="t" style="margin-top:8px">Undeclared meat products can cost up to <b>₩10 million</b>. Jerky and sausages count.</div></div></div>''', 4, T, 'Korea Customs Service · Asia Business Daily (Feb 2026).'))
    S.append(page('''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">STEP 4 · YOU'RE OUT</div><h2 style="margin-top:8px">Your first 15 minutes</h2>
<div class="card" style="margin-top:36px"><div class="t">📶 <b>SIM or eSIM</b>: counters in the arrivals hall</div></div>
<div class="card" style="margin-top:20px"><div class="t">💳 <b>T-money card</b>: buy and top up at a convenience store</div></div>
<div class="card" style="margin-top:20px"><div class="t">🚆 <b>AREX train</b> or 🚌 <b>limousine bus</b> into Seoul</div></div>
<div class="card" style="margin-top:20px"><div class="t">🗺️ Use <b>Naver Map</b> or <b>KakaoMap</b> (Google Maps can't do turn-by-turn here)</div></div></div>''', 5, T, 'Korea.net · Seoul Shinmun (Nov 2026, maps).'))
    S.append(page('''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">QUICK RECAP</div><h2 style="margin-top:8px">Screenshot this ✅</h2>
<div class="card" style="margin-top:36px"><div class="t">☐ K-ETA <i>or</i> e-Arrival Card done<br>☐ Hotel address saved<br>☐ Under $800 / $10,000 cash<br>☐ No meat in the bag<br>☐ eSIM or SIM plan<br>☐ T-money card<br>☐ AREX or limousine bus<br>☐ Naver Map / KakaoMap installed</div></div></div>''', 6, T, 'Rules change: check k-eta.go.kr before you fly.'))
    S.append(page(f'''<div style="position:absolute;top:190px;left:60px;right:60px"><div class="eye">SAVE + SHARE</div><h1 style="margin-top:10px">Who's flying<br>with you?</h1><div class="card" style="margin-top:60px"><div class="big gold">Send this to them 👇</div><div class="t" style="margin-top:10px">Full walkthrough in our Incheon reel.</div></div></div>
<img class="k" src="{b64(SH/'img/kkachi_wink.png')}">''', 7, T, 'Drawn by KCS.'))
    render('incheon', S)

# ---------------- DECK 4: Seoul puffer map (Laundrygo data, Nov 24 2026) ----------------
GU = [  # (name, korean, col, row) simplified tile map, north of the Han = rows 0-3
    ('Eunpyeong','은평',1,0),('Gangbuk','강북',3,0),('Dobong','도봉',4,0),('Nowon','노원',5,0),
    ('Seodaemun','서대문',1,1),('Jongno','종로',2,1),('Seongbuk','성북',3,1),('Dongdaemun','동대문',4,1),('Jungnang','중랑',5,1),
    ('Mapo','마포',1,2),('Jung','중구',2,2),('Seongdong','성동',3,2),('Gwangjin','광진',4,2),
    ('Yongsan','용산',2,3),
    ('Gangseo','강서',0,4),('Yeongdeungpo','영등포',1,4),('Dongjak','동작',2,4),('Seocho','서초',3,4),('Gangnam','강남',4,4),('Songpa','송파',5,4),('Gangdong','강동',6,4),
    ('Yangcheon','양천',0,5),('Guro','구로',1,5),('Gwanak','관악',2,5),
    ('Geumcheon','금천',1,6)]
MON = {'Gangnam', 'Seocho', 'Yongsan'}; G3 = {'Gangnam', 'Seocho', 'Songpa'}

def tilemap(x0, y0, s, hi=None, g3=False, labels=True):
    hi = MON if hi is None else hi; gap = 8; h = ''
    # Han River: stepped band between north rows (0-3) and south rows (4-6)
    yr = y0 + 4 * s - gap / 2; ry = y0 + 3 * s - gap / 2
    h += f'<path d="M{x0-30},{ry+s*0.5} C{x0+s*1.2},{ry+s*0.3} {x0+s*1.6},{ry+s*1.05} {x0+s*2.5},{yr-6} S{x0+s*5},{ry+s*0.55} {x0+s*7+30},{ry+s*0.35}" stroke="#3E7CC9" stroke-width="{s*0.32}" fill="none" stroke-linecap="round" opacity=".55"/>'
    for name, ko, c, r in GU:
        x = x0 + c * s; y = y0 + r * s + (s * .35 if r >= 4 else 0)
        m = name in hi
        fill = '#FFC94D' if m else '#1B998B'; tc = '#10131F' if m else '#FAF3E6'
        stroke = '#FF5E4D' if (g3 and name in G3) else 'rgba(14,16,30,.0)'
        h += f'<rect x="{x}" y="{y}" width="{s-gap}" height="{s-gap}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="{7 if g3 and name in G3 else 0}"/>'
        if labels:
            fs = s * .2 if len(ko) < 3 else s * .17
            h += f'<text x="{x+(s-gap)/2}" y="{y+(s-gap)*.48}" text-anchor="middle" font-family="Noto Sans CJK KR,sans-serif" font-weight="900" font-size="{fs}" fill="{tc}">{ko}</text>'
            h += f'<text x="{x+(s-gap)/2}" y="{y+(s-gap)*.75}" text-anchor="middle" font-family="M" font-weight="800" font-size="{s*.105 if len(name)<10 else s*.088}" fill="{tc}" opacity=".85">{name}</text>'
    return f'<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{h}</svg>'


def realmap(w, x0, y0, mode='mon', labels=True):
    def style(ne):
        if mode == 'g3':
            if ne in G3: return ('#FFC94D', '#10131F', 3, 'filter="url(#glow)"')
            return ('#2A3558', '#10131F', 2.5, '')
        if ne in MON: return ('#FFC94D', '#10131F', 3, 'filter="url(#glow)"')
        return ('#1E5C63' if mode == 'mon' else '#2A3558', '#10131F', 2.5, '')
    L = None
    if labels:
        g = lambda t, fs=30: (t, fs)
        L = {'Gangnam': (-34, 0, g('GANGNAM', 26), '#10131F'), 'Seocho': (0, 10, g('SEOCHO', 30), '#10131F'), 'Yongsan': (0, 8, g('YONGSAN', 26), '#10131F'),
             'Songpa': (22, 14, g('SONGPA', 30), '#10131F' if mode == 'g3' else '#FAF3E6'), 'Jongno': (0, 0, g('Jongno', 24), '#FAF3E6'), 'Mapo': (0, 0, g('Mapo', 24), '#FAF3E6'),
             'Nowon': (0, 0, g('Nowon', 24), '#FAF3E6'), 'Gangseo': (0, 0, g('Gangseo', 24), '#FAF3E6'), 'Gwanak': (0, 0, g('Gwanak', 24), '#FAF3E6'), 'Eunpyeong': (0, 0, g('Eunpyeong', 24), '#FAF3E6')}
        if mode == 'g3': L = {k: v for k, v in L.items() if k in G3}
    return seoulmap.svg(w, x0, y0, style, L)[0]

def bars(rows, top, maxv, unit='%', w=460):
    h = ''
    for i, (lab, v, col) in enumerate(rows):
        y = top + i * 104
        h += f'''<div style="position:absolute;left:60px;top:{y}px;width:340px;font-weight:900;font-size:34px;line-height:84px;text-align:right">{lab}</div>
<div style="position:absolute;left:420px;top:{y+8}px;height:68px;width:{max(8, w*v/maxv):.0f}px;background:{col};border-radius:12px"></div>
<div style="position:absolute;left:{432 + w*v/maxv:.0f}px;top:{y}px;font-weight:900;font-size:40px;line-height:84px;color:{'#FAF3E6' if col=='#5A6275' else col}">{v}{unit}</div>'''
    return h

def deck_map():
    T = 8; S = []; SRC = 'Laundrygo laundry-app data (1.22M padded jackets), via ZDNet Korea / Venturesquare (Nov 24, 2026).'
    S.append(page(f'''<div style="position:absolute;top:160px;left:60px;right:60px"><div class="eye">SEOUL · WINTER 2026</div><h1 style="margin-top:12px">Seoul's<br>puffer map 🗺️</h1>
<div class="t" style="margin-top:20px;max-width:900px">Which puffer wins in your district? Data from <b class="gold">1.22 million</b> jackets sent to the laundry 👉</div></div>
{realmap(760, 160, 590, labels=False)}''', 1, T, SRC, kicker='SAVE THIS'))
    S.append(page(f'''<div style="position:absolute;top:150px;left:60px;right:60px"><div class="eye">#1 PUFFER BRAND, BY DISTRICT</div><h2 style="margin-top:8px">North Face… <span class="gold">except here</span></h2></div>
{realmap(960, 60, 360)}
<div style="position:absolute;left:60px;right:60px;top:1200px;display:flex;gap:30px;font-weight:800;font-size:28px"><div><span style="display:inline-block;width:30px;height:30px;border-radius:8px;background:#FFC94D;vertical-align:-5px"></span> Moncler #1</div><div><span style="display:inline-block;width:30px;height:30px;border-radius:8px;background:#1E5C63;vertical-align:-5px"></span> North Face #1 in most other districts</div></div>''', 2, T, 'Laundrygo (Oct 19–Nov 19, 2026), via ZDNet Korea. Map: KOSTAT district boundaries. Only Gangnam, Seocho and Yongsan were named as Moncler-first.'))
    S.append(page(f'''<div style="position:absolute;top:160px;left:60px;right:60px"><div class="eye">GANGNAM · SEOCHO · SONGPA</div><h1 style="margin-top:10px">1 in 7</h1><h2 style="margin-top:8px">puffers is a <span class="gold">luxury</span> brand</h2></div>
<div style="position:absolute;top:620px;left:0;right:0;display:flex;justify-content:center;align-items:flex-end">{''.join(coat('coat_budget_navy',250,'margin:0 -22px;opacity:.55;filter:grayscale(.6)') for _ in range(3))}{coat('coat_luxury_black',330,'margin:0 -10px;filter:drop-shadow(0 0 30px #FFC94D)')}{''.join(coat('coat_budget_navy',250,'margin:0 -22px;opacity:.55;filter:grayscale(.6)') for _ in range(3))}</div>
<div class="card" style="position:absolute;left:60px;right:60px;top:1000px"><div class="t"><b class="gold">15.1%</b> of padded jackets in the "Gangnam 3" districts are luxury or premium brands.</div></div>''', 3, T, SRC + ' Coats are generic AI illustrations.'))
    S.append(page(f'''<div style="position:absolute;top:160px;left:60px;right:60px"><div class="eye">ALL OF KOREA · TOP 5</div><h2 style="margin-top:8px">The brands people<br>actually wash</h2></div>
{bars([('The North Face',9.5,'#1B998B'),('Moncler',5.1,'#FFC94D'),('Discovery',4.8,'#8FB3E8'),('New Balance',3.0,'#C9A0E8'),('Nat Geo',2.9,'#FF8A65')], 520, 9.5)}
<div class="t" style="position:absolute;left:60px;right:60px;top:1080px;font-size:30px;color:rgba(250,243,230,.7)">Share of 20,384 branded puffers, Oct 19–Nov 19, 2026</div>''', 4, T, 'Laundrygo, via ZDNet Korea (Nov 24, 2026). Brand names as text only.'))
    tribe = lambda col, who, also, em: f'<div class="card" style="margin-top:22px;border-color:{col}"><div class="big" style="color:{col}">{em} {who}</div><div class="t" style="margin-top:6px">also washes: <b>{also}</b></div></div>'
    S.append(page(f'''<div style="position:absolute;top:160px;left:60px;right:60px"><div class="eye">WHAT ELSE IS IN THE LAUNDRY BAG</div><h2 style="margin-top:8px">The 3 puffer tribes</h2>
{tribe('#FFC94D','Moncler owners','Fendi (5.1×), Brunello Cucinelli (4.6×), golf wear: G/FORE (5.0×), PXG (4.3×)','👑')}
{tribe('#66D6BE','North Face owners','Arc\'teryx, Jordan, Carhartt','🏔️')}
{tribe('#8FB3E8','Uniqlo owners','Muji, GU','🧺')}
<div class="t" style="margin-top:26px;font-size:30px;color:rgba(250,243,230,.7)">× = how much more likely than the average customer</div></div>''', 5, T, SRC))
    S.append(page(f'''<div style="position:absolute;top:160px;left:60px;right:60px"><div class="eye">REALITY CHECK</div><h2 style="margin-top:8px">Purple is trending.<br><span class="gold">Black still wins.</span></h2></div>
{bars([('Black',35.3,'#5A6275'),('Ivory',11.6,'#F3E9D2'),('All neutrals',54,'#9AA3B5')], 560, 54)}
<div class="card" style="position:absolute;left:60px;right:60px;top:940px"><div class="t">Black is about <b class="gold">3×</b> the next color. Searches for purple are up 740%, but the street is still mostly black. 🖤</div></div>''', 6, T, 'Laundrygo (135,000 puffers, Dec 2025–Apr 2026) via ZDNet Korea · Zigzag via Korea Herald (Oct 2026).'))
    yrs = [('2023', 26.5, 7.8), ('2024', 25.6, None), ('2025', 20.4, None), ('2026', 18.7, 14.6)]
    cols = ''
    for i, (y, L, Lt) in enumerate(yrs):
        x = 120 + i * 230
        cols += f'<div style="position:absolute;left:{x}px;bottom:{360}px;width:90px;height:{L*20}px;background:#5A6275;border-radius:12px 12px 0 0"></div><div style="position:absolute;left:{x-10}px;bottom:{370+L*20}px;width:110px;text-align:center;font-weight:900;font-size:32px">{L}%</div>'
        if Lt: cols += f'<div style="position:absolute;left:{x+100}px;bottom:360px;width:90px;height:{Lt*20}px;background:#66D6BE;border-radius:12px 12px 0 0"></div><div style="position:absolute;left:{x+90}px;bottom:{370+Lt*20}px;width:110px;text-align:center;font-weight:900;font-size:32px" class="mint">{Lt}%</div>'
        cols += f'<div style="position:absolute;left:{x}px;bottom:300px;width:190px;font-weight:900;font-size:34px">{y}</div>'
    S.append(page(f'''<div style="position:absolute;top:160px;left:60px;right:60px"><div class="eye">THE BIG SHIFT</div><h2 style="margin-top:8px"><span style="color:#9AA3B5">Long</span> is shrinking,<br><span class="mint">light</span> is growing</h2></div>
{cols}<div style="position:absolute;left:60px;right:60px;bottom:200px;display:flex;gap:30px;font-weight:800;font-size:28px"><div><span style="display:inline-block;width:30px;height:30px;border-radius:8px;background:#5A6275;vertical-align:-5px"></span> Long puffers</div><div><span style="display:inline-block;width:30px;height:30px;border-radius:8px;background:#66D6BE;vertical-align:-5px"></span> Lightweight puffers</div></div>''', 7, T, 'Share of padded jackets sent to Laundrygo in Oct–Nov. Lightweight shown where reported. Via ZDNet Korea (Nov 24, 2026).'))
    S.append(page(f'''<div style="position:absolute;top:170px;left:60px;right:60px"><div class="eye">YOUR TURN</div><h1 style="margin-top:10px">Which district<br>are you? 📍</h1><div class="card" style="margin-top:60px"><div class="big gold">Comment your district + your puffer 👇</div><div class="t" style="margin-top:10px">And see the coat class system in our reel.</div></div></div>
<img class="k" src="{b64(SH/'img/kkachi_wink.png')}">''', 8, T, 'Map and charts drawn by KCS from public data. No brand logos used.'))
    render('map', S)

if __name__ == '__main__':
    {'coats': deck_coats, 'trend': deck_trend, 'incheon': deck_incheon, 'map': deck_map}[sys.argv[1]]()
