"""2026 in 35 seconds: Rs 1 lakh on 1 Jan 2026 in Nifty / gold ETF / dollars, plus repo. Real NSE closes via INDmoney; rupee PTI; repo RBI. Male VO, send ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'year2026/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.1, 0.15
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.1
B = STARTS[1:]
GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30); BLUE = (40, 100, 200)
GRN2 = (40, 140, 80); PURP = (120, 70, 170)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def foot(c, lines, y0=1640, gap=34, size=23):
    for k, ln in enumerate(lines):
        place(c, text_img(ln, 'type', size, GREY, 1), 540, y0 + k * gap)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


# ---- data (sourced) ----
# NIFTY 50 + GOLDBEES daily closes, INDmoney (NSE), retrieved 31 Dec 2026 11:42 IST: Nifty 26,129.60 (31 Dec 2025) -> 25,078.65 (30 Dec 2026);
# GOLDBEES 110.11 -> 101.05, peak close 146.53 (29 Jan 2026). USD/INR 89.88 (31 Dec 2025, PTI via Siasat) -> 93.68 (30 Dec 2026 provisional, PTI via Shillong Times).
# Repo 5.25% (Dec 2025) -> 5.50% (Oct 2026, +25 bp) -> 6.00% (4 Dec 2026, +50 bp), RBI MPC minutes release 18 Dec 2026.
# EMI: Rs 50 lakh, 20 yrs, example 7.50% -> 8.25%: Rs 40,280 -> Rs 42,603 (+Rs 2,324). Our calculation, illustration.
DATA = json.load(open(SH + 'data.json'))
NIF = [v for _, v in DATA['nifty']]; GLD = [v for _, v in DATA['gold']]
NAVY = (30, 40, 70)


def chart(c, t, t0, vals, col, x0=110, x1=970, y0=560, y1=1180, d=1.6, marks=()):
    lo, hi = min(vals), max(vals); n = len(vals)
    pts = [(x0 + (x1 - x0) * k / (n - 1), y1 - (y1 - y0) * (v - lo) / (hi - lo)) for k, v in enumerate(vals)]
    place(c, card(x1 - x0 + 100, y1 - y0 + 160), (x0 + x1) // 2, (y0 + y1) // 2, 1.0, 0.5)
    yb = y1 - (y1 - y0) * (vals[0] - lo) / (hi - lo)
    for xx in range(x0, x1, 28): ImageDraw.Draw(c).line((xx, yb, xx + 14, yb), fill=GREY, width=3)
    for k, m in enumerate(('JAN', 'APR', 'JUL', 'OCT', 'DEC')):
        place(c, text_img(m, 'type', 24, GREY, 1), x0 + (x1 - x0) * k / 4.0, y1 + 50)
    p = clamp((t - t0) / d)
    marker_line(c, pts, p, col, 9)
    for (k, txt, dy, mc) in marks:
        if p * (n - 1) >= k:
            q = pp(t, t0 + d * k / (n - 1), 0.3, 1.6); x, y = pts[k]
            ImageDraw.Draw(c).ellipse((x - 14, y - 14, x + 14, y + 14), fill=mc)
            place(c, TEA.label(txt, mc), min(max(x, 240), 840), y + dy, q, -1.5)
    return pts


def s_hook(c, t):
    sc, a = slam(t, -0.3); place(c, stamp_c('₹95,978', RED, 190, -4, 151), 540, 470, sc, 0, a)
    place(c, text_img('is what ₹1 lakh put in', 'mark', 70, INK), 540, 700, 1.0, -2)
    place(c, text_img('the Nifty 50 on 1 Jan 2026', 'mark', 70, INK), 540, 790, 1.0, -2)
    place(c, text_img('is worth today', 'mark', 70, INK), 540, 880, 1.0, -2)
    q = pp(t, 0.6, 0.4, 1.4)
    place(c, card(820, 150, (255, 236, 120)), 540, 1080, q, 1.0)
    if q > 0.6: place(c, text_img('₹1,00,000  TO  ₹95,978', 'anton', 72, INK), 540, 1076, 1.0, 1.0)
    tf = at(0, 'today', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('2026 IN 35 SECONDS', INK, 80, 3, 41), 540, 1300, sc, 0, a)
    foot(c, ['NIFTY 50 close 26,129.60 (31 Dec 2025) to 25,078.65 (30 Dec 2026), NSE via', 'INDmoney. Price index, dividends not included.'], 1640, size=24)


def s_nifty(c, t):
    T0 = STARTS[1]
    place(c, TEA.label('NIFTY 50 · 2026', INK), 540, 230, pp(t, T0, 0.35, 1.4), -1.5)
    place(c, text_img('26,130  TO  25,079', 'anton', 84, INK), 540, 360, pp(t, T0 + 0.1, 0.35, 1.4))
    kt = max(range(len(NIF)), key=lambda k: NIF[k]); kb = min(range(len(NIF)), key=lambda k: NIF[k])
    chart(c, t, T0 + 0.2, NIF, NAVY, d=1.8, marks=((kt, 'TOP 26,329 · 2 JAN', -80, GRN2), (kb, 'LOW 22,232 · 8 OCT', 90, RED)))
    ts = T0 + 2.1
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('−4.0% IN 2026', RED, 120, -4, 23), 540, 1470, sc, 0, a)
    foot(c, ['NSE daily closes via INDmoney, 31 Dec 2025 to 30 Dec 2026.'], 1640, size=24)


def s_gold(c, t):
    T0 = STARTS[2]
    place(c, TEA.label('GOLD ETF (GOLDBEES) · 2026', GOLD), 540, 230, pp(t, T0, 0.35, 1.4), -1.5)
    place(c, text_img('₹110.11  TO  ₹101.05', 'anton', 80, INK), 540, 360, pp(t, T0 + 0.1, 0.35, 1.4))
    kt = max(range(len(GLD)), key=lambda k: GLD[k])
    chart(c, t, T0 + 0.2, GLD, GOLD, d=2.0, marks=((kt, '+33% BY 29 JAN', -80, GRN2), (len(GLD) - 1, '−8.2% FOR THE YEAR', 90, RED)))
    tr = at(2, 'One lakh', -0.2)
    if t > tr:
        q = pp(t, tr, 0.35, 1.3); place(c, card(860, 140, (255, 236, 120)), 540, 1420, q, 1.0)
        if q > 0.6: place(c, text_img('₹1 LAKH  TO  ₹91,772', 'anton', 72, INK), 540, 1416, 1.0, 1.0)
    foot(c, ['GOLDBEES closes on NSE via INDmoney. Peak close ₹146.53 on 29 Jan 2026.', 'ETF price includes its expense ratio.'], 1640, size=24)


def s_dollar(c, t):
    T0 = STARTS[3]
    place(c, TEA.label('US DOLLAR vs RUPEE', GRN2), 540, 230, pp(t, T0, 0.35, 1.4), -1.5)
    for k, (dt, v, col) in enumerate((('31 DEC 2025', '$1 = ₹89.88', INK), ('30 DEC 2026', '$1 = ₹93.68', RED))):
        q = pp(t, T0 + 0.2 + k * 0.5, 0.35, 1.4); y = 470 + k * 300
        place(c, card(800, 230), 540, y, q, (-1) ** k * 1.5)
        if q > 0.6:
            place(c, text_img(dt, 'type', 34, GREY, 2), 540, y - 60, 1.0, (-1) ** k * 1.5)
            place(c, text_img(v, 'anton', 100, col), 540, y + 25, 1.0, (-1) ** k * 1.5)
    ts = at(3, 'The dollar', -0.15)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('2026 WINNER', GRN2, 120, -5, 31), 540, 1360, sc, 0, a)
    tr = at(3, 'One lakh', -0.2)
    if t > tr:
        q = pp(t, tr, 0.35, 1.3); place(c, card(900, 160, (220, 240, 226)), 540, 1150, q, 1.0)
        if q > 0.6: place(c, text_img('₹1 LAKH IN $  TO  ₹1,04,228', 'anton', 70, GRN2), 540, 1146, 1.0, 1.0)
    foot(c, ['Rupee closes per US dollar: 89.88 on 31 Dec 2025 (PTI); 93.68 provisional', 'on 30 Dec 2026 (PTI). Record low ₹96.83 in May (Free Press Journal).'], 1640, size=24)


def s_repo(c, t):
    T0 = STARTS[4]
    place(c, TEA.label('RBI REPO RATE', BLUE), 540, 230, pp(t, T0, 0.35, 1.4), -1.5)
    steps = (('JAN', '5.25%'), ('OCT', '5.50%'), ('DEC', '6.00%'))
    for k, (m, v) in enumerate(steps):
        q = pp(t, T0 + 0.4 + k * 0.45, 0.35, 1.5); h = 160 + k * 110; x = 270 + k * 270
        if q <= 0: continue
        place(c, cutout(bar(190, h, (BLUE, PURP, RED)[k]), border=4, shadow=0.25), x, 900 - h // 2, q)
        place(c, text_img(v, 'anton', 64, INK), x, 900 - h - 55, q)
        place(c, text_img(m, 'type', 34, GREY, 2), x, 950, q)
    tr = at(4, 'About', -0.2)
    if t > tr:
        q = pp(t, tr, 0.35, 1.3); place(c, card(940, 260, (255, 236, 120)), 540, 1200, q, -1.0)
        if q > 0.6:
            place(c, text_img('₹50 L HOME LOAN EMI', 'type', 34, INK, 2), 540, 1110, 1.0, -1.0)
            place(c, text_img('₹40,280  TO  ₹42,603', 'anton', 80, INK), 540, 1195, 1.0, -1.0)
            place(c, text_img('+₹2,324 a month', 'mark', 52, RED), 540, 1280, 1.0, -1.0)
    foot(c, ['RBI: repo 5.25% to 5.50% (Oct 2026) to 6.00% (4 Dec 2026). EMI: 20 years,', 'example 7.50% to 8.25% if fully passed on. Illustration, our calculation.'], 1640, size=24)


ROWS = (('US DOLLAR', '₹1,04,228', '+4.2%', GRN2), ('NIFTY 50', '₹95,978', '−4.0%', RED), ('GOLD ETF', '₹91,772', '−8.2%', RED))


def s_end(c, t):
    T0 = STARTS[5]
    place(c, TEA.label('₹1 LAKH ON 1 JAN 2026: TODAY', INK), 540, 220, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 520), 540, 560, q, 0.6)
    if q > 0.6:
        for k, (nm, v, ch, col) in enumerate(ROWS):
            yy = 400 + k * 150
            place(c, text_img('#%d' % (k + 1), 'anton', 60, col), 150, yy)
            place(c, text_img(nm, 'anton', 52, INK), 360, yy)
            place(c, text_img(v, 'anton', 60, INK), 690, yy)
            place(c, text_img(ch, 'mark', 44, col), 900, yy)
    place(c, card(860, 120, (255, 236, 120)), 540, 960, 1.0, -1.0)
    place(c, text_img('REPO 6.00% · LOANS COSTLIER', 'anton', 58, INK), 540, 958, 1.0, -1.0)
    tn = at(5, 'normal', -0.1)
    if t > tn:
        place(c, text_img('One bad year is normal for stocks.', 'mark', 52, INK), 540, 1110, pp(t, tn - 0.3, 0.35, 1.3), -1.5)
    ts = at(5, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND THIS TO THE FRIEND WHO', RED, 56, -3, 163), 540, 1270, sc, 0, a)
        place(c, stamp_c('CHECKED THEIR PORTFOLIO DAILY', RED, 56, -3, 164), 540, 1380, sc, 0, a)
    foot(c, ['Past returns. Nifty: price index. Gold: GOLDBEES ETF.', 'Not financial advice. Education only.'], 1600, size=24)


SCENES = [s_hook, s_nifty, s_gold, s_dollar, s_repo, s_end]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'today', -0.2), STARTS[1] + 2.1, at(3, 'The dollar', -0.15), at(5, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('2026 YEAR REVIEW', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(GOLD, INK), (YEL, INK), (GRN, CREAM), (YEL, RED), (INK, YEL), (RED, YEL)]
    for bi, b in enumerate(B):
        d = 0.62
        if abs(t - b) > d / 2 + 0.12: continue
        for layer, delay in ((0, -0.07), (1, 0.0)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SWd, skew = 2050, 320
            xl = (W + 60) + p * (-(SWd + skew) - (W + 60) - 40)
            r = random.Random(bi * 10 + layer + 999)
            left = [(xl + r.uniform(-14, 14) - skew * (y / H), y) for y in range(0, H + 1, 40)]
            right = [(xl + SWd + r.uniform(-14, 14) - skew * (y / H), y) for y in range(H, -1, -40)]
            if layer == 0: left = [(x - 70, y) for x, y in left]; right = [(x + 70, y) for x, y in right]
            poly_fill(c, left + right, cols[bi % len(cols)][layer], 255, S=1)


def render(t):
    LOOP = 0.6
    if t > DUR - LOOP:
        a = _render(t); b = _render(1.4, loop=True); q = eio((t - (DUR - LOOP)) / LOOP)
        return (a * (1 - q) + b * q).astype(np.uint8)
    return _render(t)


def _render(t, loop=False):
    pbg, dbg = bgs()
    i = scene_at(t); dark = i in DARK_SCENES
    c = (dbg if dark else pbg).copy()
    st = STARTS[i]; en = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
    SCENES[i](c, t)
    z = 1.0 + 0.03 * clamp((t - st) / (en - st))
    sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < 0.35:
            k = math.exp(-(t - ts) * 14) * 9
            sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    cw, ch = W / z, H / z
    cx, cy = W / 2 + sx, max(H * 0.47 + sy, ch / 2)
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
