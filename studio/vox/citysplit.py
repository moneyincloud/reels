"""City split: same ₹1 lakh salary, 2BHK rent Bangalore ₹39k vs Chennai ₹30k vs Coimbatore ₹18k (Housewise 2026 mid-points); ₹21,000/month gap; deposits; ₹21k SIP 10 yrs @12% ≈ ₹48.8 L. Male VO, comment CITY"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'citysplit/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.5
B = STARTS[1:]
GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30); BLUE = (40, 100, 200)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def foot(c, lines, y0=1640, gap=36, size=23):
    for k, ln in enumerate(lines):
        place(c, text_img(ln, 'type', size, GREY, 1), 540, y0 + k * gap)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


GRN2 = (40, 140, 80)
# ---- data ----
# Typical semi-furnished 2BHK rent, mid-2026 ranges (Housewise India Rent Index 2026, updated Dec 2026):
#   Bengaluru ₹28,000-50,000, Chennai ₹22,000-38,000, Coimbatore ₹14,000-22,000. We use the mid-points.
#   Deposits: Bengaluru 6-10 months, Chennai 2-4 months, Coimbatore 2-3 months (same source).
# Cross-check: Numbeo rent index Mar 2026 (via Business Today): Bangalore 8.5 vs Chennai 4.4.
# SIP: ₹21,000/month for 10 years at 12%/yr (1%/month, start of month) = ₹48.8 lakh (illustration, our calculation).
SAL = 100000
CITIES = [('BANGALORE', 39000, RED, '6-10'), ('CHENNAI', 30000, ORG, '2-4'), ('COIMBATORE', 18000, GRN2, '2-3')]
GAP = CITIES[0][1] - CITIES[2][1]
SIPV = GAP * ((1.01 ** 120 - 1) / 0.01) * 1.01
def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


@functools.lru_cache(None)
def bar(w, h, col):
    im = Image.new('RGBA', (max(w, 2), h), col + (255,))
    return im


def head_tag(c, txt):
    place(c, label(txt, INK), 540, 215, 1.0, -1.5)


def s1(c, t):
    i = 0
    head_tag(c, 'SAME ₹1 LAKH SALARY')
    sc, a = slam(t, -0.15); place(c, stamp_c(f'₹{inr(GAP)}/MONTH', GRN2, 122, -3, 211), 540, 450, sc, 0, a)
    place(c, text_img('MORE IN YOUR POCKET', 'anton', 92, INK), 540, 660, 1.0, -1)
    tc = at(i, 'in Coimbatore', -0.2)
    if t > tc:
        q = pp(t, tc, 0.35, 1.3); place(c, card(920, 300, (255, 236, 120)), 540, 980, q, -1)
        if q > 0.6:
            place(c, text_img('COIMBATORE', 'anton', 100, GRN2), 540, 920, 1.0, -1)
            place(c, text_img('vs BANGALORE', 'anton', 80, RED), 540, 1040, 1.0, -1)
    tr = at(i, 'just on rent', -0.1)
    if t > tr:
        sc, a = slam(t, tr); place(c, stamp_c('JUST ON RENT', RED, 70, 6, 31), 800, 1240, sc, 0, a)
    foot(c, ['Typical 2BHK rent, mid-points of 2026 ranges (Housewise India Rent Index,',
             'updated Dec 2026). Same ₹1 lakh take-home assumed in every city.'], 1560)


def s2(c, t):
    i = 1
    head_tag(c, 'TYPICAL 2BHK RENT / MONTH')
    keys = ['thirty nine', 'thirty thousand', 'eighteen']
    for k, (name, rent, col, _) in enumerate(CITIES):
        t0 = at(i, keys[k], -0.3)
        if t < t0: continue
        y = 520 + k * 320
        q = pp(t, t0, 0.35, 1.3)
        place(c, text_img(name, 'anton', 62, INK), 540, y - 85, q, -1)
        p = eo(prog(t, t0 + 0.05, 0.6))
        w = int(640 * rent / 40000 * p)
        place(c, cutout(bar(w, 90, col), border=4, shadow=0.25), 90 + w // 2, y + 10)
        if p > 0.3:
            place(c, text_img(f'₹{inr(rent * p)}', 'anton', 70, INK), 90 + w + 150, y + 10)
    foot(c, ['Semi-furnished 2BHK, mid-2026 ranges: Bangalore ₹28-50k, Chennai ₹22-38k,',
             'Coimbatore ₹14-22k (Housewise India Rent Index 2026). Mid-points shown;',
             'your area will differ.'], 1530)


def s3(c, t):
    i = 2
    head_tag(c, 'LEFT FROM ₹1 LAKH AFTER RENT')
    keys = ['sixty one', 'seventy thousand', 'eighty two']
    for k, (name, rent, col, _) in enumerate(CITIES):
        t0 = at(i, keys[k], -0.35) if k else STARTS[i] + 0.05
        if t < t0: continue
        y = 450 + k * 310
        q = pp(t, t0, 0.35, 1.3)
        place(c, text_img(name, 'anton', 60, INK), 540, y - 90, q, -1)
        # full ₹1 lakh bar: rent part grey-red, left part coloured
        W0 = 840; x0 = 120
        wr = int(W0 * rent / SAL)
        place(c, cutout(bar(W0, 96, (232, 224, 208)), border=4, shadow=0.25), x0 + W0 // 2, y + 10)
        p = eo(prog(t, t0 + 0.05, 0.7))
        wl = int((W0 - wr) * p)
        if wl > 4: place(c, bar(wl, 84, col), x0 + wr + wl // 2, y + 10)
        place(c, text_img('RENT', 'type', 26, GREY, 1), x0 + wr // 2, y + 10)
        if p > 0.2:
            place(c, text_img(f'₹{inr((SAL - rent) * p)} LEFT', 'anton', 58, CREAM), x0 + wr + (W0 - wr) // 2, y + 12)
    tk = at(i, 'eighty two', -0.1)
    if t > tk + 0.6:
        sc, a = slam(t, tk + 0.6); place(c, stamp_c(f'+₹{inr(GAP)} A MONTH', GRN2, 64, -3, 77), 620, 1330, sc, 0, a)
    foot(c, ['₹1,00,000 take-home minus typical 2BHK rent (mid-points above).',
             'Food, transport and bills come out of what is left.'], 1560)


def s4(c, t):
    i = 3
    head_tag(c, 'THE DEPOSIT (MONTHS OF RENT)')
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 720), 540, 800, q, 0.6)
    if q > 0.6:
        rows = [('BANGALORE', '6-10 MONTHS', '₹2.3-3.9 L', RED, 'six to ten'), ('CHENNAI', '2-4 MONTHS', '₹60k-1.2 L', ORG, None),
                ('COIMBATORE', '2-3 MONTHS', '₹36-54k', GRN2, 'two to three')]
        for k, (nm, mo, amt, col, key) in enumerate(rows):
            tk = at(i, key, -0.2) if key else at(i, 'Coimbatore', -0.6)
            if t < tk: continue
            y = 560 + k * 220; qq = pp(t, tk, 0.3, 1.4)
            place(c, text_img(nm, 'anton', 58, INK), 330, y, qq, -1)
            place(c, text_img(mo, 'anton', 56, col), 760, y - 30, qq, -1)
            place(c, text_img(amt, 'mark', 46, GREY), 760, y + 40, qq, -1)
    tb = at(i, 'six to ten', -0.2)
    if t > tb + 0.3:
        sc, a = slam(t, tb + 0.3); place(c, stamp_c('UP TO ₹3.9 LAKH UPFRONT', RED, 56, 3, 51), 540, 1290, sc, 0, a)
    foot(c, ['Typical deposits (Housewise India Rent Index 2026). Amounts = months x the',
             'mid-point rents above. Always negotiate and get it in the rent agreement.'], 1560)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('THE ₹21,000 GAP, INVESTED', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 560), 540, 560, q, 0.6)
    if q > 0.6:
        place(c, text_img(f'₹{inr(GAP)} SIP × 10 YEARS', 'anton', 68, INK), 540, 380)
        place(c, text_img('at 12% a year (illustration, not guaranteed)', 'mark', 40, GREY), 540, 470)
        tv = at(i, 'forty eight', -0.6)
        if t > tv:
            v = SIPV * eo(prog(t, tv, 0.8))
            place(c, text_img(f'~₹{v / 1e5:.1f} LAKH', 'anton', 130, GRN2), 540, 620)
        place(c, text_img(f'You put in ₹{GAP * 120 / 1e5:.1f} lakh', 'type', 30, GREY, 1), 540, 760)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND MOVING BACK HOME', RED, 46, -3, 163), 540, 1000, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 150, (255, 236, 120)), 540, 1200, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "CITY" FOR THE SHEET', 'anton', 60, INK), 540, 1200)
    foot(c, ['Rents: Housewise India Rent Index 2026 (mid-points). SIP: 1% a month,',
             'start of month, our calculation. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'just on rent', -0.1), at(2, 'eighty two', 0.5), at(3, 'six to ten', 0.1),
            at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('CITY MONEY MATHS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
