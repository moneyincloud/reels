"""Dividend Week Ahead 7-11 Dec 2026 (fallback: "Dividend payers to know"; only Patanjali Foods qualifies). Writes ../index.html.
Timing from studio/divwk_1206/timing.json (build_audio.py). NO subtitles."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, '..', '..', '..', 'studio', 'divwk_1206', 'timing.json')))
DUR = T['DUR']; V = T['VO']
SC = [(0, V[2]), (V[2], V[5]), (V[5], V[7]), (V[7], V[8]), (V[8], DUR)]
# INDmoney dividend pages (2-4 Dec 2026): sum of dividends with ex-date in the last 12 months; yield = that / 4 Dec 2026 close
ROWS = [('Castrol India', 6.06, 11.50), ('HCL Tech', 4.17, 60.00), ('Hero MotoCorp', 3.42, 185.00),
        ('GAIL', 2.86, 5.50), ('Union Bank', 2.39, 5.00), ('Hindustan Zinc', 2.04, 11.00)]
DAYS = [('MON', '7 DEC'), ('TUE', '8 DEC'), ('WED', '9 DEC'), ('THU', '10 DEC'), ('FRI', '11 DEC')]

def wm(words, cls):
    out = []
    for w in words:
        inner = f'<i>{w[1:]}</i>' if w.startswith('*') else w
        out.append(f'<span class="wm"><span class="w {cls}">{inner}</span></span>')
    return ' '.join(out)

def rows_html(prefix, small=False):
    out = []
    for k, (nm, y, d) in enumerate(ROWS):
        out.append(f'''<div class="row{' sm' if small else ''}" id="{prefix}-r{k}"><svg class="hl" viewBox="0 0 100 20" preserveAspectRatio="none"><path id="{prefix}-hl{k}" d="M1 11 C 25 9, 60 13, 99 10" /></svg>
<span class="nm">{k + 1}. {nm.upper()}</span><span class="yl">{y:.2f}%</span><span class="dv">₹{d:.2f}</span><span class="rs">₹{int(round(y * 1000)):,}</span></div>''')
    return '\n'.join(out)

days_html = '\n'.join(f'<div class="day" id="day{k}"><b>{a}</b><small>{b}</small><span class="x{' yes' if k == 4 else ''}" id="dx{k}">{'₹1.25' if k == 4 else '—'}</span></div>' for k, (a, b) in enumerate(DAYS))
coins = '\n'.join(f'<div class="coin" data-layout-ignore id="coin{k}" style="left:{60 + (k * 149) % 940}px;width:{44 + (k % 3) * 12}px;height:{44 + (k % 3) * 12}px;font-size:{26 + (k % 3) * 7}px">₹</div>' for k in range(12))
THEAD = '<div class="thead"><span>STOCK</span><span>YIELD</span><span>₹/SHARE</span><span>ON ₹1 LAKH</span></div>'

html = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>Dividend Week Ahead 7 - 11 Dec 2026</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="assets/camera.js"></script>
<style>
@font-face {{ font-family: "Anton"; src: url("assets/fonts/anton-latin-400-normal.woff") format("woff"); }}
@font-face {{ font-family: "Poppins"; src: url("assets/fonts/Poppins-Bold.ttf") format("truetype"); font-weight: 700; }}
@font-face {{ font-family: "Playfair"; src: url("assets/fonts/playfair-display-latin-700-italic.woff") format("woff"); font-style: italic; font-weight: 700; }}
@font-face {{ font-family: "Oswald"; src: url("assets/fonts/oswald-latin-500-normal.woff") format("woff"); font-weight: 500; }}
:root {{ --bg:#F4FCF6; --ink:#10221A; --green:#16965A; --mut:#4F6359; --gold:#E6AF28; --red:#D63C32; --hl:#FFE978; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--bg); }}
#root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:"Anton","Poppins",sans-serif; color:var(--ink); }}
#bg {{ position:absolute; inset:0; background: repeating-linear-gradient(45deg, rgba(200,236,214,.55) 0 18px, transparent 18px 70px); }}
.blob {{ position:absolute; border-radius:50%; filter:blur(70px); opacity:.55; }}
.scene {{ position:absolute; inset:0; }}
.cam {{ position:absolute; inset:0; }}
.inner {{ position:absolute; inset:0; }}
.title {{ position:absolute; left:0; right:0; top:200px; text-align:center; font-size:88px; line-height:1.05; }}
.title i {{ font-family:"Playfair",serif; color:var(--green); font-weight:700; }}
.wm {{ display:inline-block; overflow:hidden; vertical-align:top; padding:0 4px 12px; margin-bottom:-12px; }}
.w {{ display:inline-block; }}
#vignette {{ position:absolute; inset:0; pointer-events:none; z-index:99; background:radial-gradient(ellipse at center, transparent 58%, rgba(16,34,26,.13) 100%); }}
.kw {{ position:absolute; left:0; right:0; top:190px; text-align:center; }}
.kw span {{ display:inline-block; background:var(--ink); color:#fff; font-family:"Oswald",sans-serif; font-size:40px; letter-spacing:2px; padding:10px 30px; border-radius:999px; }}
.handle {{ position:absolute; left:40px; top:120px; font-family:"Oswald",sans-serif; font-size:30px; color:#5E7568; z-index:50; }}
.coin {{ position:absolute; top:0; border-radius:50%; background:var(--gold); border:4px solid #A87A0C; color:#7A5200; display:flex; align-items:center; justify-content:center; font-family:"Poppins",sans-serif; font-weight:700; opacity:.85; }}
#hook-zero {{ position:absolute; left:0; right:0; top:290px; text-align:center; font-size:300px; line-height:1; color:var(--red); }}
#hook-l1 {{ position:absolute; left:0; right:0; top:610px; text-align:center; font-size:76px; line-height:1.1; }}
#days {{ position:absolute; left:70px; right:70px; top:800px; display:flex; gap:16px; }}
.day {{ flex:1; background:#fff; border:3px solid #CDEBD7; border-radius:22px; box-shadow:0 8px 18px rgba(16,34,26,.08); text-align:center; padding:16px 0 12px; }}
.day b {{ display:block; font-weight:400; font-size:44px; }}
.day small {{ display:block; font-family:"Oswald",sans-serif; font-size:28px; color:var(--mut); }}
.day .x {{ display:block; font-size:64px; color:var(--red); line-height:1.1; }}
.day .x.yes {{ font-size:46px; color:var(--green); line-height:1.53; }}
#day4 {{ border-color:var(--green); }}
#patcard {{ position:absolute; left:90px; right:90px; top:1040px; background:#fff; border-radius:26px; border-left:16px solid var(--green); box-shadow:0 10px 24px rgba(16,34,26,.12); padding:22px 32px; }}
#patcard b {{ display:block; font-weight:400; font-size:64px; }}
#patcard small {{ display:block; font-family:"Oswald",sans-serif; font-size:32px; color:var(--mut); margin-top:6px; line-height:1.3; }}
#hook-l2 {{ position:absolute; left:0; right:0; top:1060px; text-align:center; font-family:"Playfair",serif; font-style:italic; font-size:96px; color:var(--green); }}
.srcline {{ position:absolute; left:50px; right:50px; text-align:center; font-family:"Oswald",sans-serif; font-size:29px; line-height:1.35; color:rgb(72,88,80); }}
.table {{ position:absolute; left:50px; right:50px; top:330px; }}
.thead {{ display:flex; font-family:"Oswald",sans-serif; font-size:28px; color:var(--mut); padding:0 26px 10px; }}
.thead span:nth-child(1) {{ flex:1; }} .thead span:nth-child(2) {{ width:190px; text-align:right; }} .thead span:nth-child(3) {{ width:180px; text-align:right; }} .thead span:nth-child(4) {{ width:200px; text-align:right; }}
.row {{ position:relative; display:flex; align-items:center; height:100px; margin-bottom:14px; padding:0 26px; background:#fff; border:2px solid #CDEBD7; border-radius:22px; box-shadow:0 8px 18px rgba(16,34,26,.08); font-size:50px; }}
.row .hl {{ position:absolute; left:10px; top:10px; width:calc(100% - 20px); height:calc(100% - 20px); }}
.row .hl path {{ fill:none; stroke:var(--hl); stroke-width:16; stroke-linecap:round; }}
.row span {{ position:relative; }}
.row .nm {{ flex:1; white-space:nowrap; }} .row .yl {{ width:190px; text-align:right; color:var(--green); }} .row .dv {{ width:180px; text-align:right; color:var(--mut); }} .row .rs {{ width:200px; text-align:right; }}
.row.sm .hl {{ display:none; }}
.row.sm {{ height:74px; font-size:40px; margin-bottom:9px; }}
#callout {{ position:absolute; left:0; right:0; top:1150px; text-align:center; }}
#callout .big {{ font-size:120px; color:var(--green); display:block; }}
#callout .sub {{ font-family:"Playfair",serif; font-style:italic; font-size:48px; color:var(--mut); display:block; margin-top:4px; }}
.card {{ position:absolute; left:80px; right:80px; background:#fff; border-radius:26px; border-left:16px solid var(--red); box-shadow:0 10px 24px rgba(16,34,26,.12); padding:24px 34px; }}
.card b {{ display:block; font-weight:400; font-size:60px; }}
.card small {{ display:block; font-family:"Oswald",sans-serif; font-size:32px; color:var(--mut); margin-top:6px; }}
#tline {{ position:absolute; left:70px; right:70px; top:380px; height:300px; }}
#zone-ok {{ position:absolute; left:0; top:70px; width:470px; height:150px; background:#DDF5E6; border:4px solid var(--green); border-radius:24px 0 0 24px; display:flex; align-items:center; justify-content:center; font-size:52px; color:var(--green); text-align:center; line-height:1.05; }}
#zone-no {{ position:absolute; left:470px; top:70px; width:470px; height:150px; background:#FBE3E1; border:4px solid var(--red); border-left:none; border-radius:0 24px 24px 0; display:flex; align-items:center; justify-content:center; font-size:52px; color:var(--red); text-align:center; line-height:1.05; }}
#exmark {{ position:absolute; left:454px; top:20px; width:32px; height:250px; }}
#exmark .pole {{ position:absolute; left:13px; top:40px; width:6px; height:210px; background:var(--ink); }}
#exlab {{ position:absolute; left:340px; top:-38px; width:260px; text-align:center; background:var(--ink); color:#fff; font-size:44px; border-radius:16px; padding:6px 0; }}
#bars {{ position:absolute; left:0; right:0; top:820px; height:360px; }}
.bar {{ position:absolute; bottom:0; width:220px; border-radius:18px 18px 0 0; }}
#bar-a {{ left:230px; height:320px; background:#9AA59F; }}
#bar-b {{ left:630px; height:304px; background:#9AA59F; }}
#bar-d {{ left:630px; bottom:304px; height:16px; background:var(--gold); }}
.bval {{ position:absolute; width:220px; text-align:center; font-size:56px; }}
.blab {{ position:absolute; top:1190px; width:220px; text-align:center; font-family:"Oswald",sans-serif; font-size:32px; color:var(--mut); }}
#cashlab {{ position:absolute; left:860px; top:850px; width:200px; font-size:40px; color:#A87A0C; line-height:1.05; }}
#stamp {{ position:absolute; left:0; right:0; top:1250px; text-align:center; }}
#stamp span {{ display:inline-block; background:var(--red); color:#fff; font-size:96px; padding:12px 44px; border-radius:22px; }}
#formula {{ position:absolute; left:0; right:0; top:1010px; text-align:center; font-size:62px; }}
.host {{ position:absolute; }}
.pill {{ position:absolute; display:inline-block; border-radius:22px; padding:14px 30px; font-size:48px; color:#fff; border:5px solid var(--ink); box-shadow:8px 8px 0 var(--ink); white-space:nowrap; }}
#cta-save {{ left:400px; top:1040px; background:var(--green); }}
#cta-send {{ left:400px; top:1150px; background:#fff; color:var(--ink); font-size:38px; }}
#cta-follow {{ left:400px; top:1260px; background:#FFD43B; color:var(--ink); }}
#disc {{ position:absolute; left:0; right:0; top:1520px; text-align:center; font-family:"Oswald",sans-serif; font-size:30px; color:rgb(72,88,80); z-index:30; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}" data-fps="30">
  <div id="bg"></div>
  <div class="blob" id="blob0" style="left:-120px;top:180px;width:520px;height:520px;background:#96E6B4"></div>
  <div class="blob" id="blob1" style="left:640px;top:760px;width:420px;height:420px;background:#FFDC82"></div>
  <div class="blob" id="blob2" style="left:560px;top:1460px;width:600px;height:600px;background:#8CDCC8"></div>
  <div class="blob" id="blob3" style="left:40px;top:1200px;width:360px;height:360px;background:#C8EBA0"></div>
  <div class="handle">@moneyincloud</div>
  <audio id="vo" src="assets/vo_mix.wav" data-start="0" data-duration="{DUR}" data-track-index="9" data-volume="1"></audio>

  <section class="scene clip" id="sc0" data-start="0" data-duration="{SC[0][1] + 0.3:.2f}" data-track-index="1"><div class="cam" id="cam0"><div class="inner" id="in0">
    {coins}
    <div class="kw"><span id="kw-s">DIVIDEND WEEK AHEAD · 7 – 11 DEC</span></div>
    <div id="hook-zero">1</div>
    <div id="hook-l1">{wm(["big","stock","goes","*ex-dividend"],"wh1")}<br>{wm(["this","week"],"wh1b")}</div>
    <div id="days">{days_html}</div>
    <div id="hook-l2">{wm(["6","that","paid","you"],"wh2")}</div>
    <div id="patcard"><b>PATANJALI FOODS · ₹1.25</b><small>2nd interim · ex &amp; record date Fri 11 Dec<br>= 0.32% of ₹393 (4 Dec close) · this payout only</small></div>
    <div class="srcline" style="top:1330px">Big = NSE mainboard, above ₹1,000 Cr market cap (INDmoney, 4 Dec 2026).<br>Ex-date lists: Anand Rathi, Upstox, Trendlyne, 6 Dec 2026</div>
  </div></div></section>

  <section class="scene clip" id="sc1" data-start="{SC[1][0]}" data-duration="{SC[1][1] - SC[1][0] + 0.3:.2f}" data-track-index="2"><div class="cam" id="cam1"><div class="inner" id="in1">
    <div class="title">{wm(["Paid","you","*last","year"],"wt1")}</div>
    <div class="table" id="tb1">{THEAD}
    {rows_html('a')}
    </div>
    <div id="callout"><span class="big" id="co-big">₹6,060</span><span class="sub" id="co-sub">on ₹1 lakh in Castrol India, last 12 months</span></div>
    <div class="srcline" style="top:1410px">₹/share paid in the last 12 months: INDmoney, 2–4 Dec 2026. Yield on 4 Dec close.<br>Past payouts, before tax. ₹ on ₹1 lakh = yield × ₹1 lakh.</div>
  </div></div></section>

  <section class="scene clip" id="sc2" data-start="{SC[2][0]}" data-duration="{SC[2][1] - SC[2][0] + 0.3:.2f}" data-track-index="3"><div class="cam" id="cam2"><div class="inner" id="in2">
    <div class="title">{wm(["The","*ex-date","rule"],"wt2")}</div>
    <div id="tline">
      <div id="zone-ok">OWN IT BEFORE<br>= YOU GET IT</div>
      <div id="zone-no">BUY ON / AFTER<br>= NO DIVIDEND</div>
      <div id="exmark"><div class="pole"></div></div>
      <div id="exlab">EX-DATE</div>
    </div>
    <div class="srcline" style="top:688px;font-size:30px">Illustration: ₹100 share, ₹2 dividend (not a real stock)</div>
    <div id="bars"><div class="bar" id="bar-a"></div><div class="bar" id="bar-b"></div><div class="bar" id="bar-d"></div>
      <div class="bval" id="val-a" style="left:230px;top:-66px">₹100</div><div class="bval" id="val-b" style="left:630px;top:-66px">≈ ₹98</div></div>
    <div id="cashlab">+ ₹2 cash<br>to you</div>
    <div class="blab" id="lab-a" style="left:230px">DAY BEFORE</div><div class="blab" id="lab-b" style="left:630px">EX-DATE</div>
    <div id="stamp"><span id="stamp-s">NOT FREE MONEY</span></div>
  </div></div></section>

  <section class="scene clip" id="sc3" data-start="{SC[3][0]}" data-duration="{SC[3][1] - SC[3][0] + 0.3:.2f}" data-track-index="4"><div class="cam" id="cam3"><div class="inner" id="in3">
    <div class="title">{wm(["The","*catch"],"wt3")}</div>
    <div class="card" id="card-tax" style="top:360px"><b>TAXED AT YOUR SLAB</b><small>+10% TDS if one company pays you over ₹10,000 a year</small></div>
    <div class="card" id="card-guar" style="top:580px"><b>NEVER GUARANTEED</b><small>past dividends are not future dividends</small></div>
    <div class="card" id="card-fell" style="top:800px"><b>HIGH YIELD CAN = PRICE FELL</b><small>check why the price dropped</small></div>
    <div id="formula">YIELD = DIVIDEND ÷ PRICE</div>
    <img class="host" id="host-shock" src="assets/img/p02.png" style="left:340px;top:1110px;width:400px" />
  </div></div></section>

  <section class="scene clip" id="sc4" data-start="{SC[4][0]}" data-duration="{DUR - SC[4][0]:.2f}" data-track-index="5"><div class="cam" id="cam4"><div class="inner" id="in4">
    <div class="title" style="top:195px;font-size:66px;color:var(--green)">{wm(["SAVE","THIS","CHEAT","SHEET"],"wt4")}</div>
    <div class="table" id="tb4" style="top:300px">{THEAD}
    {rows_html('b', small=True)}
    </div>
    <div class="srcline" style="top:850px">INDmoney 12-month payouts ÷ 4 Dec 2026 close · own it before the ex-date</div>
    <img class="host" id="host-wave" src="assets/img/p31.png" style="left:40px;top:960px;width:330px" />
    <div class="pill" id="cta-save">SAVE THIS</div>
    <div class="pill" id="cta-send">SEND TO THE DIVIDEND FRIEND</div>
    <div class="pill" id="cta-follow">FOLLOW · EVERY SUNDAY</div>
  </div></div></section>

  <div id="disc">Not a buy/sell call · Education only · I may hold some of the stocks named</div>
  <div id="vignette"></div>
  <div id="grain-overlay" style="position:absolute;inset:0;pointer-events:none;z-index:100;opacity:.55"><div class="grain-texture"></div></div>
  <style>
    @keyframes hf-grain-noise {{ 0%,100%{{transform:translate(0,0)}} 10%{{transform:translate(-5%,-5%)}} 20%{{transform:translate(-10%,5%)}} 30%{{transform:translate(5%,-10%)}} 40%{{transform:translate(-5%,15%)}} 50%{{transform:translate(-10%,5%)}} 60%{{transform:translate(15%,0)}} 70%{{transform:translate(0,10%)}} 80%{{transform:translate(-15%,0)}} 90%{{transform:translate(10%,5%)}} }}
    #grain-overlay .grain-texture {{ position:absolute; top:-50%; left:-50%; width:200%; height:200%; background:url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.65' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E"); opacity:.15; animation:hf-grain-noise .5s steps(1) infinite; }}
  </style>
</div>
<script>
const T = {json.dumps(T)};
const SC = {json.dumps(SC)};
const EIN = "expo.out", EOUT = "expo.in";
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
const cam = CAM(tl);
const words = (cls, at) => tl.fromTo("."+cls, {{yPercent:115, rotation:7}}, {{yPercent:0, rotation:0, duration:0.5, ease:EIN, stagger:0.12}}, at);
const D = T.DUR;
[[0,60,40],[1,-50,60],[2,40,-50],[3,-40,40]].forEach(([k,dx,dy]) => tl.fromTo("#blob"+k, {{x:0,y:0}}, {{x:dx,y:dy,duration:D,ease:"sine.inOut"}}, 0));
SC.forEach(([a,b],i) => {{
  if (i > 0) tl.fromTo("#in"+i, {{xPercent:22, opacity:0}}, {{xPercent:0, opacity:1, duration:0.45, ease:EIN}}, a);
  if (i < SC.length-1) tl.to("#in"+i, {{xPercent:-18, opacity:0, duration:0.4, ease:EOUT}}, b - 0.1);
}});

// HOOK: the 0 is already big and moving on frame 0; coins fall
for (let k = 0; k < 12; k++) {{
  const sp = 1.8 + (k % 4) * 0.35, ph = (k * 0.37) % 1;
  tl.fromTo("#coin"+k, {{y: -120 + ph * 1500, rotation: k*20}}, {{y: 1500, rotation: k*20 + 160, duration: sp * (1 - ph), ease:"none"}}, 0);
  let t = sp * (1 - ph);
  while (t < SC[0][1] + 0.3) {{ tl.fromTo("#coin"+k, {{y:-120}}, {{y:1500, duration: sp, ease:"none", immediateRender:false}}, t); t += sp; }}
}}
tl.fromTo("#hook-zero", {{scale:1.5, rotation:-8}}, {{scale:1, rotation:0, duration:0.5, ease:"back.out(2)"}}, 0);
cam.pushIn("#cam0", 0.5, {{from:1, to:1.06, dur:4.6, oy:"40%"}});
words("wh1", 0.1); words("wh1b", 0.55);
for (let k = 0; k < 5; k++) {{
  tl.fromTo("#day"+k, {{y:60, opacity:0}}, {{y:0, opacity:1, duration:0.35, ease:EIN}}, 0.6 + k*0.14);
  tl.fromTo("#dx"+k, {{scale:2.2, opacity:0}}, {{scale:1, opacity:1, duration:0.3, ease:"back.out(2)"}}, 1.0 + k*0.18);
}}
words("wh2", 2.9);
tl.to("#hook-l2", {{opacity:0, y:-30, duration:0.3, ease:EOUT}}, T.pat - 0.35);
tl.fromTo("#patcard", {{x:-240, opacity:0, filter:"blur(10px)"}}, {{x:0, opacity:1, filter:"blur(0px)", duration:0.5, ease:EIN}}, T.pat - 0.05);
tl.fromTo("#day4", {{scale:1}}, {{scale:1.12, duration:0.3, repeat:3, yoyo:true, ease:"sine.inOut"}}, T.fri - 0.2);
cam.crashZoom("#cam0", T.patamt - 0.1, {{to:1.12, hold:0.8, oy:"60%"}});
tl.fromTo("#kw-s", {{scale:1}}, {{scale:1.04, duration:0.6, repeat:5, yoyo:true, ease:"sine.inOut"}}, 0.2);

// TABLE
words("wt1", SC[1][0] + 0.15);
T.rows.forEach((tr, k) => {{
  tl.fromTo("#a-r"+k, {{x:220, opacity:0, filter:"blur(10px)"}}, {{x:0, opacity:1, filter:"blur(0px)", duration:0.5, ease:EIN}}, tr + 0.05);
  const p = document.getElementById("a-hl"+k); const L = p.getTotalLength();
  tl.fromTo(p, {{strokeDasharray:L, strokeDashoffset:L, opacity:1}}, {{strokeDashoffset:0, duration:0.45, ease:"power2.out"}}, tr + 0.25);
  tl.to(p, {{opacity:0, duration:0.4}}, tr + 1.9);
}});
const ctr = {{v:0}}; const cb = document.getElementById("co-big");
tl.fromTo("#co-big", {{scale:0.6, opacity:0}}, {{scale:1, opacity:1, duration:0.5, ease:"back.out(2)"}}, T.lakh - 0.3);
tl.to(ctr, {{v:6060, duration:0.9, ease:"power2.out", onUpdate:() => {{ cb.textContent = "₹" + Math.round(ctr.v).toLocaleString("en-IN"); }}}}, T.lakh - 0.3);
tl.fromTo("#co-sub", {{y:20, opacity:0}}, {{y:0, opacity:1, duration:0.4, ease:EIN}}, T.lakh);
cam.crashZoom("#cam1", T.lakh - 0.2, {{to:1.18, hold:0.7, oy:"65%"}});
tl.to("#callout", {{opacity:0, y:-30, duration:0.3, ease:EOUT}}, T.rows[1] - 0.35);
cam.track("#cam1", T.rows[3], {{x0:0, y0:0, x:0, y:-20, dur:3}});

// EX-DATE RULE
words("wt2", SC[2][0] + 0.15);
tl.fromTo("#exlab", {{y:-40, opacity:0}}, {{y:0, opacity:1, duration:0.4, ease:"back.out(2)"}}, T.rule);
tl.fromTo("#exmark .pole", {{scaleY:0, transformOrigin:"50% 0%"}}, {{scaleY:1, duration:0.4, ease:EIN}}, T.rule);
tl.fromTo("#zone-ok", {{x:-200, opacity:0}}, {{x:0, opacity:1, duration:0.45, ease:EIN}}, T.own - 0.2);
tl.fromTo("#zone-no", {{x:200, opacity:0}}, {{x:0, opacity:1, duration:0.45, ease:EIN}}, T.before);
cam.pushIn("#cam2", T.own, {{from:1, to:1.05, dur:2.5, oy:"25%"}});
["#bar-a","#bar-b","#val-a","#lab-a","#lab-b"].forEach(s => tl.fromTo(s, {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:EIN}}, SC[2][0] + (T.drops - SC[2][0]) - 1.2));
tl.fromTo("#bar-b", {{height:320}}, {{height:304, duration:0.6, ease:"power3.inOut"}}, T.drops);
tl.fromTo("#bar-d", {{opacity:0, x:0}}, {{opacity:1, x:0, duration:0.2}}, T.drops);
tl.to("#bar-d", {{x:170, y:-90, rotation:12, opacity:0, duration:0.7, ease:"power2.out"}}, T.drops + 0.3);
tl.fromTo("#val-b", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.3}}, T.drops + 0.3);
tl.fromTo("#cashlab", {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}}, T.drops + 0.8);
tl.fromTo("#stamp-s", {{scale:2.4, rotation:-14, opacity:0}}, {{scale:1, rotation:-5, opacity:1, duration:0.45, ease:"back.out(1.6)"}}, T.free - 0.2);
cam.dutch("#cam2", T.free - 0.1, {{deg:-4, dur:0.4, hold:1.0}});
cam.shake("#in2", T.free + 0.2, {{amp:10, n:6}});

// CATCH
words("wt3", SC[3][0] + 0.15);
[["#card-tax", T.taxed - 0.4], ["#card-guar", T.guar - 0.3], ["#card-fell", T.fell - 1.2]].forEach(([s, a]) =>
  tl.fromTo(s, {{x:-220, opacity:0, filter:"blur(10px)"}}, {{x:0, opacity:1, filter:"blur(0px)", duration:0.5, ease:EIN}}, a));
tl.fromTo("#formula", {{scale:0.8, opacity:0}}, {{scale:1, opacity:1, duration:0.45, ease:"back.out(1.7)"}}, T.fell - 0.6);
tl.fromTo("#host-shock", {{y:80, opacity:0}}, {{y:0, opacity:1, duration:0.5, ease:EIN}}, SC[3][0] + 0.3);
tl.fromTo("#host-shock", {{x:0}}, {{x:10, duration:0.06, repeat:7, yoyo:true, ease:"none"}}, T.guar);

// END CARD
words("wt4", SC[4][0] + 0.15);
for (let k = 0; k < 6; k++) tl.fromTo("#b-r"+k, {{x:120, opacity:0}}, {{x:0, opacity:1, duration:0.4, ease:EIN}}, SC[4][0] + 0.3 + k*0.1);
cam.pullOut("#cam4", SC[4][0], {{from:1.12, to:1, dur:1.2}});
tl.fromTo("#host-wave", {{y:120, opacity:0}}, {{y:0, opacity:1, duration:0.5, ease:EIN}}, SC[4][0] + 0.6);
tl.fromTo("#cta-save", {{scale:0.4, opacity:0}}, {{scale:1, opacity:1, duration:0.45, ease:"back.out(2)"}}, T.save);
tl.fromTo("#cta-send", {{x:300, opacity:0}}, {{x:0, opacity:1, duration:0.45, ease:EIN}}, T.send);
tl.fromTo("#cta-follow", {{scale:0.4, opacity:0}}, {{scale:1, opacity:1, duration:0.45, ease:"back.out(2)"}}, T.follow - 0.1);
tl.to("#cta-follow", {{scale:1.06, duration:0.5, repeat:3, yoyo:true, ease:"sine.inOut"}}, T.follow + 0.5);
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
open(os.path.join(HERE, '..', 'index.html'), 'w').write(html)
print('ok', DUR)
