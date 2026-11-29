"""Scenes for the Groww business reel ("Mint Ledger" template, restyled from FirstCry's Soft Nursery). Assembled by build.py.
All numbers: Groww (Billionbrains Garage Ventures) Q2 FY27 results 14 Oct 2026 (via Business Today / Inc42 / Finology),
NSE active clients Oct 2026 (NSE data via Analytics Insight / KnowYourBrokerage), price + mcap INDmoney 27 Nov 2026 close.
No subtitles. Groww appears as plain text only (no logo, no app screens). Icons are original inline SVG."""
import json, math
CL = json.load(open('/home/claude/reels/studio/groww/closes.json'))['closes']

INK, EM, MINT, SKY, SUN, CORAL, LAV, GREY = '#0D2B25', '#0B8A66', '#14B285', '#2F7FE8', '#F2A516', '#D93A3F', '#6F5FE6', '#9DB3AD'

def svg(body, size=120, vb=100):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {vb} {vb}" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

# original line icons, one per revenue stream
IC = {
 'fo': lambda s=120: svg(f'<path d="M14 70 L36 48 L52 60 L84 24" stroke="{EM}" stroke-width="8"/><path d="M68 24 H84 V40" stroke="{EM}" stroke-width="8"/>'
                        f'<path d="M14 30 L36 52 L52 40 L84 76" stroke="{CORAL}" stroke-width="8" opacity=".9"/><path d="M68 76 H84 V60" stroke="{CORAL}" stroke-width="8"/>', s),
 'stk': lambda s=120: svg(f'<path d="M26 18 V84 M50 26 V74 M74 12 V88" stroke="{INK}" stroke-width="5"/>'
                         f'<rect x="17" y="34" width="18" height="34" rx="4" fill="{MINT}"/><rect x="41" y="40" width="18" height="22" rx="4" fill="{CORAL}"/><rect x="65" y="26" width="18" height="44" rx="4" fill="{MINT}"/>', s),
 'mtf': lambda s=120: svg(f'<path d="M10 78 H40 L62 70 C70 68 72 60 64 58 L48 60" stroke="{INK}" stroke-width="6"/><path d="M10 64 H30 L46 60" stroke="{INK}" stroke-width="6"/>'
                         f'<circle cx="62" cy="30" r="17" fill="{SUN}" stroke="{INK}" stroke-width="5"/><text x="62" y="38" font-size="22" font-family="Poppins" font-weight="700" fill="{INK}" text-anchor="middle">₹</text>'
                         f'<path d="M84 14 V36 M76 22 L84 14 L92 22" stroke="{EM}" stroke-width="5"/>', s),
 'flt': lambda s=120: svg(f'<rect x="12" y="20" width="76" height="62" rx="10" fill="#E6F6F0" stroke="{INK}" stroke-width="6"/><circle cx="50" cy="51" r="17" stroke="{EM}" stroke-width="6"/>'
                         f'<path d="M50 34 V42 M50 60 V68 M33 51 H41 M59 51 H67" stroke="{EM}" stroke-width="5"/><path d="M22 82 V90 M78 82 V90" stroke="{INK}" stroke-width="6"/>', s),
 'cmd': lambda s=120: svg(f'<path d="M20 78 L28 58 H52 L60 78 Z" fill="{SUN}" stroke="{INK}" stroke-width="5"/><path d="M44 78 L52 58 H76 L84 78 Z" fill="#FFD36B" stroke="{INK}" stroke-width="5"/>'
                         f'<path d="M32 56 L40 36 H64 L72 56 Z" fill="#FFC23D" stroke="{INK}" stroke-width="5"/><path d="M80 18 L84 28 L94 30 L84 34 L80 44 L76 34 L66 30 L76 28 Z" fill="{SUN}"/>', s),
 'pl': lambda s=120: svg(f'<path d="M24 10 H62 L78 26 V90 H24 Z" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M62 10 V26 H78" stroke="{INK}" stroke-width="6"/>'
                        f'<text x="50" y="64" font-size="34" font-family="Poppins" font-weight="700" fill="{SKY}" text-anchor="middle">₹</text><path d="M34 76 H66" stroke="{GREY}" stroke-width="5"/>', s),
 'mf': lambda s=120: svg(f'<path d="M26 24 H74 V30 C84 36 86 46 86 56 V80 C86 86 82 90 76 90 H24 C18 90 14 86 14 80 V56 C14 46 16 36 26 30 Z" fill="#EEF4FF" stroke="{INK}" stroke-width="6"/>'
                        f'<path d="M24 12 H76 V24 H24 Z" fill="{LAV}" stroke="{INK}" stroke-width="5"/><circle cx="50" cy="62" r="17" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M50 62 V45 A17 17 0 0 1 66 66 Z" fill="{LAV}"/>', s),
 'oth': lambda s=120: svg(f'<circle cx="24" cy="50" r="10" fill="{GREY}"/><circle cx="50" cy="50" r="10" fill="{GREY}"/><circle cx="76" cy="50" r="10" fill="{GREY}"/>', s),
 'user': lambda s=120, c=GREY: svg(f'<circle cx="50" cy="32" r="18" fill="{c}"/><path d="M16 92 C16 66 32 56 50 56 C68 56 84 66 84 92 Z" fill="{c}"/>', s),
 'plane': lambda s=120: svg(f'<path d="M8 48 L92 12 L66 88 L48 58 Z" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M48 58 L92 12" stroke="{INK}" stroke-width="5"/>', s),
 'save': lambda s=120: svg(f'<path d="M24 10 H76 V92 L50 72 L24 92 Z" fill="{SUN}" stroke="{INK}" stroke-width="6"/>', s),
}

R, CX = 200, 260
C = 2 * math.pi * R
MIX = [('fo', 'Equity F&O', 44.8, SUN), ('stk', 'Stocks', 17.4, MINT), ('mtf', 'MTF + loans', 16.0, SKY),
       ('flt', 'Float interest', 8.4, LAV), ('cmd', 'Commodities', 6.2, '#E07B39'), ('oth', 'Other', 7.3, GREY)]

def donut(pid, size=520, show=None, sw=96):
    """revenue-mix donut; segments start hidden (dasharray 0) and are drawn by JS."""
    segs, acc = [], 0.0
    for k, (_, _, p, col) in enumerate(MIX):
        if show is not None and k not in show: acc += p; continue
        rot = -90 + 360 * acc / 100.2
        segs.append(f'<circle id="{pid}s{k}" cx="{CX}" cy="{CX}" r="{R}" stroke="{col}" stroke-width="{sw}" fill="none" '
                    f'stroke-dasharray="0 {C:.1f}" transform="rotate({rot:.2f} {CX} {CX})"/>')
        acc += p
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 520 520">'
            f'<circle cx="{CX}" cy="{CX}" r="{R}" stroke="#E4EEEA" stroke-width="{sw}" fill="none"/>' + ''.join(segs) + '</svg>')

def chart_pts(w=820, h=330):
    lo, hi = 90, 240
    pts = [(round(i * w / (len(CL) - 1), 1), round(h - (v - lo) / (hi - lo) * h, 1)) for i, v in enumerate(CL)]
    return ' '.join(f'{x},{y}' for x, y in pts), h - (100 - lo) / (hi - lo) * h, pts[-1]

BG = ['rgba(191,242,223,.30)', 'rgba(211,232,255,.30)', 'rgba(255,240,204,.35)', 'rgba(13,43,37,.06)',
      'rgba(214,245,234,.35)', 'rgba(211,232,255,.30)', 'rgba(191,242,223,.30)', 'rgba(255,240,204,.35)', 'rgba(214,245,234,.35)']

SCN = {}
# 0 HOOK: profit counter + mystery half of the donut
SCN[0] = f'''<div class="kick" style="top:175px;font-size:62px">Jul–Sep 2026 · just 3 months</div>
<div class="card" id="pc" style="left:70px;right:70px;top:240px;height:390px;text-align:center">
<div style="margin-top:34px;font-size:44px;color:var(--mut)">Groww's profit</div>
<div class="num" id="pnum" style="left:0;right:0;top:120px;font-size:190px;color:var(--em)">₹0 cr</div>
<div style="position:absolute;left:0;right:0;top:322px;font-size:28px;color:var(--mut)">Q2 FY27 net profit ₹725 cr, ▲54% YoY · results 14 Oct 2026</div></div>
<div id="hd" style="position:absolute;left:280px;top:690px;width:520px;height:520px">{donut('h', show=[0])}
<div class="num" id="hq" style="left:0;right:0;top:170px;text-align:center;font-size:190px;color:var(--ink)">?</div></div>
<div class="pill g-sun" id="hh" style="left:210px;top:1260px;font-size:58px">≈ HALF from ONE thing</div>'''

# 1 myth -> biggest broker (NSE active clients, Oct 2026)
brk = [('Groww', 29.43, '1.38 cr', EM), ('Angel One', 14.97, '70.0 lakh', GREY), ('Zerodha', 14.46, '67.6 lakh', GREY)]
bars1 = '\n'.join(f'<div class="br" id="b{k}" style="top:{150 + k * 150}px"><b>{n}</b><div class="bt"><div class="bf" id="bf{k}" style="width:{p / 30 * 100:.1f}%;background:{c}"></div></div>'
                  f'<span class="bp">{p:.2f}%</span><i>{u}</i></div>' for k, (n, p, u, c) in enumerate(brk))
users = ''.join(f'<div class="us" id="u{k}" style="left:{90 + k * 140}px">{IC["user"](120, EM if k == 0 else "#C7D6D1")}</div>' for k in range(3))
SCN[1] = f'''<div class="card" id="myth" style="left:110px;right:110px;top:170px;height:200px;text-align:center">
<div style="display:inline-block;margin-top:40px">{IC['mf'](110)}</div><span style="position:relative;top:-30px;margin-left:20px;font-size:56px">"a mutual fund app?"</span>
<div class="stamp" id="mst">MYTH</div></div>
<div class="ttl" id="t1" style="top:420px;font-size:74px">India's <em>biggest</em> broker</div>
<div class="card" id="bc" style="left:60px;right:60px;top:540px;height:640px;padding:30px 40px">
<div style="font-size:36px;color:var(--mut)">Share of NSE active clients, Oct 2026</div>
{bars1}</div>
<div class="card" id="oc" style="left:60px;right:60px;top:1210px;height:300px">
{users}<div class="num" id="one3" style="left:540px;top:70px;font-size:110px;color:var(--em)">1 in 3</div>
<div style="position:absolute;left:540px;top:200px;font-size:32px;color:var(--mut)">active NSE clients use Groww</div></div>'''

pts, y100, last = chart_pts()
SCN[2] = f'''<div class="ttl" style="top:160px;font-size:76px">From <em>₹100</em> IPO…</div>
<div class="card" id="cc" style="left:50px;right:50px;top:290px;height:560px;padding:30px 40px">
<div style="font-size:34px;color:var(--mut)">GROWW · NSE weekly close, Dec 2025 – Nov 2026</div>
<svg id="chs" style="position:absolute;left:60px;top:120px;overflow:visible" width="840" height="360" viewBox="0 0 840 360">
<line x1="0" y1="{y100:.1f}" x2="820" y2="{y100:.1f}" stroke="{GREY}" stroke-width="4" stroke-dasharray="14 12"/>
<text x="0" y="{y100 + 46:.1f}" font-family="Poppins" font-size="30" font-weight="700" fill="#5F7A74">IPO price ₹100 (listed 12 Nov 2025)</text>
<polyline id="chl" points="{pts}" pathLength="1" stroke="{EM}" stroke-width="9" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1"/>
<circle id="chd" cx="{last[0]}" cy="{last[1]}" r="16" fill="{EM}"/></svg>
<div class="pill g-mint" id="pnow" style="right:30px;top:490px;font-size:40px;padding:8px 28px">₹222.41 · 27 Nov 2026</div></div>
<div class="card st" id="mc" style="left:50px;top:890px;width:470px;height:290px"><div class="n" id="mcn" style="font-size:64px">₹0</div><div class="l">market value<br>(INDmoney, 27 Nov 2026)</div></div>
<div class="card st" id="rv" style="left:560px;top:890px;width:470px;height:290px"><div class="n" id="rvn" style="color:var(--em);font-size:64px">₹0</div><div class="l">revenue, Jul–Sep 2026<br>▲ 44% YoY (total income)</div></div>
<div class="pill g-ink" id="fw" style="left:300px;top:1250px;font-size:70px">From where? 🤔</div>'''

SCN[3] = f'''<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:5"></div>
<div class="kick" style="top:230px;font-size:84px;color:var(--coral)">here's the twist…</div>
<div class="card" id="mfc" style="left:130px;right:130px;top:380px;height:600px;text-align:center">
<div id="mfi" style="margin-top:60px;display:inline-block">{IC['mf'](260)}</div>
<div style="font-size:60px;margin-top:10px">Mutual funds</div>
<div style="font-size:32px;color:var(--mut)">14.8% of MF market (Q2 FY27)</div></div>
<div class="stamp big" id="nol">NO OWN LINE<br><span>in the revenue split</span></div>'''

sl = [('flt', 'Interest on client money', 8.4, LAV), ('cmd', 'Commodity trading', 6.2, '#C45F22'), ('pl', 'Personal loans + loans against shares', 5.9, SKY)]
SCN[4] = '<div class="ttl" style="top:160px;font-size:78px">The <em>small</em> slices</div>\n' + '\n'.join(
    f'<div class="card sl" id="sl{k}" style="top:{320 + k * 330}px"><div class="ic">{IC[i](170)}</div><b>{n}</b>'
    f'<div class="num" id="sn{k}" style="right:40px;top:90px;font-size:110px;color:{c}">0%</div><span class="tag">{k + 1}/3</span></div>' for k, (i, n, p, c) in enumerate(sl)) + \
    '<div style="position:absolute;left:60px;right:60px;top:1330px;text-align:center;font-size:28px;color:var(--mut)">share of total income, Q2 FY27 (Jul–Sep 2026)</div>'

SCN[5] = f'''<div class="ttl" style="top:160px;font-size:78px">Margin trading <em>(MTF)</em></div>
<div class="card" id="fl" style="left:60px;right:60px;top:290px;height:450px">
<div class="fn" id="f0" style="left:10px">{IC['user'](150, SKY)}<b>You</b><span>buy shares</span></div>
<div class="arw" id="a0" style="left:262px">→</div>
<div class="fn" id="f1" style="left:340px">{IC['mtf'](150)}<b>Groww lends</b><span>part of the money</span></div>
<div class="arw" id="a1" style="left:600px">→</div>
<div class="fn" id="f2" style="left:680px">{IC['flt'](150)}<b>interest</b><span>comes back</span></div></div>
<div class="card" id="m10" style="left:60px;top:760px;width:400px;height:380px;text-align:center">
<div class="num" id="m10n" style="left:0;right:0;top:70px;font-size:150px;color:var(--sky)">0%</div>
<div style="position:absolute;left:0;right:0;top:250px;font-size:34px;color:var(--mut)">of total income</div></div>
<div class="card" id="mb" style="left:490px;top:760px;width:530px;height:380px;padding:24px 30px">
<div style="font-size:32px;color:var(--mut)">MTF loan book</div>
<div style="position:absolute;left:50px;right:50px;top:90px;height:200px">
<div class="bar" id="mb0" style="left:20px;width:150px;height:77px;background:#C7D6D1"></div>
<div class="bar" id="mb1" style="right:20px;width:150px;height:200px;background:linear-gradient(180deg,#5B9DF0,#2F7FE8)"></div></div>
<div style="position:absolute;left:40px;top:300px;width:220px;text-align:center;font-size:28px;color:var(--mut)">₹1,668 cr<br>Sep 2025</div>
<div style="position:absolute;right:40px;top:300px;width:220px;text-align:center;font-size:28px">₹4,351 cr<br>Sep 2026</div>
<div class="pill g-sky" id="mbp" style="right:24px;top:16px;font-size:40px;padding:6px 22px">▲ 161%</div></div>'''

SCN[6] = f'''<div class="card" id="sk" style="left:60px;right:60px;top:180px;height:300px"><div class="ic" style="position:absolute;left:40px;top:60px">{IC['stk'](180)}</div>
<b style="position:absolute;left:260px;top:70px;font-size:54px">Share trading</b>
<div class="num" id="skn" style="left:260px;top:150px;font-size:110px;color:var(--mint)">0%</div></div>
<div class="card" id="cmp" style="left:60px;right:60px;top:520px;height:820px;padding:30px 40px">
<div style="font-size:34px;color:var(--mut)">share of total income, Q2 FY27</div>
<div style="position:absolute;left:80px;right:80px;top:110px;height:560px">
<div class="bar" id="cb0" style="left:20px;width:300px;height:{33.4 / 44.8 * 560:.0f}px;display:flex;flex-direction:column;overflow:hidden">
<div style="flex:{5.9};background:#9CC4F7"></div><div style="flex:{10.1};background:{SKY}"></div><div style="flex:{17.4};background:{MINT}"></div></div>
<div class="bar" id="cb1" style="right:20px;width:300px;height:560px;background:repeating-linear-gradient(135deg,#FFE6A8 0 26px,#FFD36B 26px 52px)">
<div id="cbq" style="position:absolute;left:0;right:0;top:170px;text-align:center;font-size:200px;line-height:1">?</div></div></div>
<div style="position:absolute;left:100px;top:690px;width:300px;text-align:center;font-size:34px">stocks + MTF<br>+ loans = 33.4%</div>
<div style="position:absolute;right:100px;top:690px;width:300px;text-align:center;font-size:34px">one stream</div></div>'''

leg = '\n'.join(f'<div class="lg" id="lg{k}" style="top:{k * 70}px"><i style="background:{c}"></i><b>{n}</b><span>{p:.1f}%</span></div>' for k, (_, n, p, c) in enumerate(MIX))
SCN[7] = f'''<div class="ttl" id="fot" style="top:150px;font-size:86px">Futures &amp; <em style="color:#A26A00">options</em></div>
<div id="dn" style="position:absolute;left:40px;top:290px;width:520px;height:520px">{donut('d')}
<div class="num" id="dnn" style="left:0;right:0;top:200px;text-align:center;font-size:96px;color:var(--ink)">0%</div>
<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font-size:30px;color:var(--mut)">F&amp;O share</div></div>
<div id="lgw" style="position:absolute;left:600px;top:360px;width:440px;height:440px">{leg}</div>
<div class="card" id="yr" style="left:60px;right:60px;top:850px;height:300px;padding:24px 40px">
<div style="font-size:34px;color:var(--mut)">F&amp;O share of income · a year ago → now</div>
<div class="num" style="left:40px;top:90px;font-size:96px;color:var(--mut)">56.9%</div><div class="num" style="left:370px;top:90px;font-size:90px">→</div>
<div class="num" style="left:500px;top:90px;font-size:96px;color:#A26A00">44.8%</div>
<div class="pill g-coral" id="qq" style="left:40px;top:206px;font-size:36px;padding:6px 24px">−14.3% in 1 quarter*</div></div>
<div style="position:absolute;left:60px;right:60px;top:1165px;font-size:28px;color:var(--mut);text-align:center">*equity derivatives revenue, Q2 vs Q1 FY27; management linked it to SEBI's new closing-auction rule</div>
<div class="kick" style="top:1250px;font-size:66px;color:var(--coral)">the risk</div>
<div class="pill g-coral rk" id="rk0" style="left:60px;top:1330px;font-size:40px">⚖️ SEBI F&amp;O rules</div>
<div class="pill g-ink rk" id="rk1" style="left:520px;top:1330px;font-size:40px">🥊 Rivals</div>
<div class="pill g-sun rk" id="rk2" style="left:60px;top:1450px;font-size:40px">📉 Slow markets</div>
<div class="pill g-mint" id="sv" style="left:540px;top:1450px;font-size:40px">🔖 SAVE THIS</div>'''

SCN[8] = f'''<div class="card" id="snd" style="left:60px;right:60px;top:170px;height:330px;padding:36px 44px">
<div id="pln" style="position:absolute;right:50px;top:40px">{IC['plane'](170)}</div>
<div style="font-size:40px;color:var(--mut)">Send this to…</div>
<div style="font-size:62px;line-height:1.15;margin-top:14px;max-width:680px">your friend who<br>trades options daily</div></div>
<div class="pill g-sun" id="svp" style="left:60px;top:560px;font-size:44px"><span style="display:inline-block;vertical-align:middle;margin-right:10px">{IC['save'](56)}</span>Save it</div>
<div class="pill g-mint" id="flp" style="left:380px;top:560px;font-size:44px">➕ Follow @moneyincloud</div>
<div class="card" id="nk" style="left:60px;right:60px;top:720px;height:470px">
<div style="position:absolute;left:40px;top:40px;width:390px;height:390px">{donut('e', size=390, sw=90)}</div>
<div style="position:absolute;left:470px;top:90px;font-size:44px;color:var(--mut)">now you know</div>
<div style="position:absolute;left:470px;top:160px;font-size:76px;line-height:1.05">≈ half of<br>Groww's money<br>= <span style="color:#A26A00">F&amp;O</span></div></div>
<div class="card" id="dsc" style="left:60px;right:60px;top:1230px;height:330px;text-align:center;padding-top:40px">
<div style="font-size:48px;color:var(--coral)">Not a buy/sell call. Education only.</div>
<div style="font-size:34px;color:var(--mut);margin-top:16px">I may hold some of the stocks named.<br>Not affiliated with Groww. No prediction of returns.</div></div>'''

EXTRA_CSS = '''
.st { text-align:center; padding-top:46px; } .st .n { font-size:86px; line-height:1.1; letter-spacing:-2px; } .st .l { font-size:30px; color:var(--mut); line-height:1.3; }
.stamp { position:absolute; right:-20px; top:-30px; padding:6px 26px; border:8px solid var(--coral); color:var(--coral); border-radius:16px; font-size:60px; font-family:"Oswald",sans-serif; transform:rotate(-12deg); background:rgba(255,255,255,.9); }
.stamp.big { left:120px; right:120px; top:1040px; text-align:center; font-size:110px; line-height:1.05; transform:rotate(-6deg); }
.stamp.big span { font-size:46px; }
.br { position:absolute; left:40px; right:40px; height:130px; } .br b { position:absolute; left:0; top:0; font-size:44px; }
.br .bt { position:absolute; left:0; right:200px; top:62px; height:56px; border-radius:28px; background:#EEF4F1; overflow:hidden; }
.br .bf { position:absolute; left:0; top:0; bottom:0; border-radius:28px; transform-origin:0 50%; }
.br .bp { position:absolute; right:0; top:52px; font-size:56px; } .br i { position:absolute; right:0; top:0; font-style:normal; font-size:32px; color:var(--mut); }
.us { position:absolute; top:80px; }
.sl { left:60px; right:60px; height:300px; } .sl .ic { position:absolute; left:40px; top:64px; }
.sl b { position:absolute; left:240px; top:70px; width:360px; font-size:40px; line-height:1.15; }
.sl .tag { position:absolute; left:240px; bottom:30px; font-family:"Oswald",sans-serif; font-size:30px; color:var(--mut); }
.fn { position:absolute; top:60px; width:250px; text-align:center; } .fn b { display:block; font-size:40px; margin-top:6px; } .fn span { display:block; font-size:30px; color:var(--mut); }
.arw { position:absolute; top:110px; font-size:90px; color:var(--em); }
.lg { position:absolute; left:0; right:0; height:62px; } .lg i { position:absolute; left:0; top:12px; width:38px; height:38px; border-radius:10px; }
.lg b { position:absolute; left:56px; top:4px; font-size:38px; } .lg span { position:absolute; right:0; top:4px; font-size:38px; }
'''

JS_SCENES = '''
const cam = CAM(tl);
const C = %.1f;
const cnt = (id, from, to, at, dur, fmt) => { const o = {v:from}; tl.to(o, {v:to, duration:dur, ease:"power2.out", onUpdate:() => { document.getElementById(id).textContent = fmt(o.v); }}, at); };
const inr = (v, d) => v.toLocaleString("en-IN", {minimumFractionDigits:d, maximumFractionDigits:d});
const seg = (id, pct, at, dur) => tl.fromTo(id, {attr:{"stroke-dasharray":"0 " + C}}, {attr:{"stroke-dasharray":(C * pct / 100.2).toFixed(1) + " " + C}, duration:dur || 0.6, ease:"power2.out"}, at);
const MIX = %s;
// 0 hook: frame 0 already moving (counter + push)
tl.set(["#hd", "#hh"], {opacity:0}, 0);
tl.fromTo("#pc", {scale:1.25, opacity:0.0}, {scale:1, opacity:1, duration:0.35, ease:"power3.out"}, 0);
cnt("pnum", 0, 725, 0.05, 1.6, v => "₹" + inr(Math.round(v), 0) + " cr");
tl.fromTo("#pnum", {scale:1.0}, {scale:1.12, duration:0.25, yoyo:true, repeat:1, ease:"power2.out"}, 1.7);
pop("#hd", T.guess - 0.2); seg("#hs0", 44.8, T.guess + 0.1, 0.9);
tl.to("#hq", {rotation:12, duration:0.25, yoyo:true, repeat:5, ease:"sine.inOut"}, T.guess + 0.3);
pop("#hh", T.half - 0.1, -2); shake("#hh", T.half + 0.4, 10);
cam.pushIn("#cam0", 0, {from:1.12, to:1, dur:1.2, ease:"power2.out"});
cam.crashZoom("#cam0", T.half, {to:1.14, oy:"60%%", hold:0.7});
// 1 myth -> biggest broker
tl.set(["#myth", "#mst", "#t1", "#bc", "#oc", ".us", "#one3"], {opacity:0}, SC[1][0]); tl.set([".bf"], {scaleX:0}, SC[1][0]);
up("#myth", T.myth); tl.fromTo("#mst", {scale:2.4, opacity:0}, {scale:1, opacity:1, duration:0.3, ease:"power4.in"}, T.brk - 0.3);
pop("#t1", T.brk + 0.2); up("#bc", T.cl - 0.3);
[0, 1, 2].forEach(k => tl.to("#bf" + k, {scaleX:1, duration:0.8, ease:"power2.out"}, T.cl + k * 0.35));
up("#oc", T.one3 - 0.4); document.querySelectorAll("#sc1 .us").forEach((el, k) => pop(el, T.one3 - 0.2 + k * 0.15)); pop("#one3", T.one3 + 0.3);
cam.track("#cam1", SC[1][0], {x0:0, y0:-30, x:0, y:20, dur:SC[1][1]-SC[1][0], ease:"sine.inOut"});
// 2 IPO -> now chart
tl.set(["#cc", "#pnow", "#mc", "#rv", "#fw", "#chd"], {opacity:0}, SC[2][0]);
up("#cc", T.ipo - 0.2); tl.to("#chl", {attr:{"stroke-dashoffset":0}, duration:2.6, ease:"power1.inOut"}, T.ipo + 0.6);
pop("#chd", T.now + 0.6); pop("#pnow", T.now + 0.7, -2);
pop("#mc", T.now + 1.4); cnt("mcn", 0, 1.40, T.now + 1.4, 1.0, v => "₹" + v.toFixed(2) + " lakh cr");
pop("#rv", T.rev - 0.1); cnt("rvn", 0, 1541, T.rev, 1.2, v => "₹" + inr(Math.round(v), 0) + " cr");
pop("#fw", T.frm - 0.1, -3); shake("#fw", T.frm + 0.5, 12);
cam.orbit("#cam2", SC[2][0], {from:-8, to:6, dur:SC[2][1]-SC[2][0]});
// 3 rehook: flash, dutch, stamp
tl.fromTo("#flash", {opacity:0.9}, {opacity:0, duration:0.45}, SC[3][0]);
tl.set(["#mfc", "#nol"], {opacity:0}, SC[3][0]);
pop("#mfc", T.mf - 0.2); tl.to("#mfi", {y:-16, duration:0.4, yoyo:true, repeat:5, ease:"sine.inOut"}, T.mf + 0.3);
tl.fromTo("#nol", {scale:2.6, opacity:0, rotation:-14}, {scale:1, opacity:1, rotation:-6, duration:0.32, ease:"power4.in"}, T.nol + 0.05);
shake("#mfc", T.nol + 0.4, 16);
cam.dutch("#cam3", SC[3][0] + 0.2, {deg:-5, dur:0.5, hold:2.4});
cam.crashZoom("#cam3", T.nol + 0.4, {to:1.12, oy:"60%%", hold:0.8});
// 4 small slices
tl.set(".sl", {opacity:0}, SC[4][0]);
[[0, T.fl, 8.4], [1, T.cm, 6.2], [2, T.pl, 5.9]].forEach(([k, t, p]) => { tl.fromTo("#sl" + k, {opacity:0, x:(k %% 2 ? 300 : -300), rotation:(k %% 2 ? 4 : -4)}, {opacity:1, x:0, rotation:0, duration:0.5, ease:"back.out(1.6)"}, t - 0.3);
  cnt("sn" + k, 0, p, t, 0.9, v => v.toFixed(1) + "%%"); });
cam.pushIn("#cam4", SC[4][0], {from:1, to:1.07, dur:SC[4][1]-SC[4][0]-0.4, ease:"none", oy:"55%%"});
// 5 MTF flow + loan book
tl.set(["#fl", "#f0", "#f1", "#f2", "#a0", "#a1", "#m10", "#mb", "#mbp"], {opacity:0}, SC[5][0]); tl.set(["#mb0", "#mb1"], {scaleY:0}, SC[5][0]);
up("#fl", T.mtf); pop("#f0", T.lend - 0.4); pop("#a0", T.lend); pop("#f1", T.lend + 0.4); pop("#a1", T.lend + 1.4); pop("#f2", T.lend + 1.8);
up("#m10", T.mt10 - 0.2); cnt("m10n", 0, 10.1, T.mt10, 0.8, v => v.toFixed(1) + "%%");
up("#mb", T.book - 0.3); tl.to("#mb0", {scaleY:1, duration:0.5}, T.book); tl.to("#mb1", {scaleY:1, duration:0.9, ease:"back.out(1.6)"}, T.book + 0.5); pop("#mbp", T.book + 1.3, -3);
cam.track("#cam5", SC[5][0], {x0:30, y0:0, x:-30, y:0, dur:SC[5][1]-SC[5][0], ease:"sine.inOut"});
// 6 stocks + mystery bar
tl.set(["#sk", "#cmp"], {opacity:0}, SC[6][0]); tl.set(["#cb0", "#cb1"], {scaleY:0}, SC[6][0]);
pop("#sk", T.stk - 0.1); cnt("skn", 0, 17.4, T.stk + 0.2, 0.8, v => v.toFixed(1) + "%%");
up("#cmp", T.beat - 0.4); tl.to("#cb0", {scaleY:1, duration:0.6, ease:"power2.out"}, T.beat); tl.to("#cb1", {scaleY:1, duration:1.0, ease:"back.out(1.4)"}, T.beat + 0.8);
tl.to("#cbq", {scale:1.25, duration:0.3, yoyo:true, repeat:5, ease:"sine.inOut"}, T.beat + 1.6);
cam.dollyZoom("#cam6", "#cb1", T.beat + 1.5, {dur:1.4});
// 7 ANSWER: donut reveal + risks + save
tl.set(["#fot", "#dn", ".lg", "#yr", "#qq", ".rk", "#sv"], {opacity:0}, SC[7][0]);
tl.fromTo("#fot", {scale:2.2, opacity:0}, {scale:1, opacity:1, duration:0.35, ease:"power4.in"}, T.fo - 0.2);
pop("#dn", T.fo + 0.2); seg("#ds0", 44.8, T.fo45 - 0.1, 0.9); cnt("dnn", 0, 44.8, T.fo45 - 0.1, 0.9, v => v.toFixed(1) + "%%");
let acc = 0.9; MIX.forEach((p, k) => { if (k > 0) seg("#ds" + k, p, T.fo45 + acc + k * 0.18, 0.4); });
document.querySelectorAll("#sc7 .lg").forEach((el, k) => up(el, T.fo45 + 0.2 + k * 0.2));
up("#yr", T.ago - 0.2); pop("#qq", T.fell + 0.2, -3); shake("#qq", T.fell + 0.8, 10);
document.querySelectorAll("#sc7 .rk").forEach((el, k) => pop(el, T.risk + 0.8 + k * 0.5, k %% 2 ? 3 : -3));
pop("#sv", T.risk + 2.4, 2); tl.to("#sv", {y:-14, duration:0.3, yoyo:true, repeat:5, ease:"sine.inOut"}, T.risk + 2.9);
cam.crashZoom("#cam7", T.fo45 + 0.1, {to:1.18, ox:"28%%", oy:"28%%", hold:1.0});
cam.tilt("#cam7", T.ago - 0.3, {from:10, to:0, dur:1.0});
// 8 CTA + loop echo
tl.set(["#snd", "#svp", "#flp", "#nk", "#dsc"], {opacity:0}, SC[8][0]);
up("#snd", T.send - 0.1); tl.fromTo("#pln", {x:-500, y:200, rotation:-20}, {x:0, y:0, rotation:0, duration:0.8, ease:"power3.out"}, T.send + 0.1);
tl.to("#pln", {x:400, y:-300, rotation:20, opacity:0, duration:0.8, ease:"power2.in"}, T.save - 0.6);
pop("#svp", T.save, -3); pop("#flp", T.fol, 2); up("#dsc", T.edu - 0.2);
up("#nk", T.loop - 0.3); MIX.forEach((p, k) => seg("#es" + k, p, T.loop + k * 0.12, 0.4));
cam.pullOut("#cam8", SC[8][0], {from:1.1, to:1, dur:1.4});
''' % (C, json.dumps([p for _, _, p, _ in MIX]))
