"""FD vs debt fund vs RBI bond after 30% tax: ₹10 lakh for 7 years -> RBI FRSB ₹3.94 L, debt fund ₹3.74 L, SBI FD ₹3.46 L (collage, male VO, comment BOND)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'fdvsdebt/'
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


# ---- data ----
# SBI FD 5-10 yrs 6.05% general (ratescan.in, verified 12 Dec 2026; quarterly compounding, tax on accrual every year)
# RBI Floating Rate Savings Bond 8.05% (Jul-Dec 2026, NSC 7.7% + 0.35%; Business Standard 2 Jul 2026), paid half-yearly, taxable
# Debt fund 6.3% = average 5-yr return of the 15 biggest corporate bond funds (INDmoney, NAV 11 Dec 2026); slab tax on sale
P = 10e5; SLAB = 0.30; YRS = 7
FD_R = 6.05; RB_R = 8.05; DF_R = 6.3
FD_EFF = (1 + FD_R / 400) ** 4 - 1
FD = P * (1 + FD_EFF * (1 - SLAB)) ** YRS - P
RB = P * RB_R / 100 * (1 - SLAB) * YRS
DF = (P * (1 + DF_R / 100) ** YRS - P) * (1 - SLAB)


def lakh(v, nd=2): return f'₹{v / 1e5:.{nd}f} L'


def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


OPTS = [('SBI FD', f'{FD_R}%', FD, BLUE), ('DEBT FUND', f'~{DF_R}%', DF, ORG), ('RBI BOND', f'{RB_R}%', RB, GRN)]


@functools.lru_cache(None)
def doc_img(kind, w=360):
    """Paper prop: 0 FD receipt, 1 fund statement, 2 bond certificate."""
    name, rate, _, col = OPTS[kind]
    h = int(w * 1.25)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240), outline=INK, width=6)
    if kind == 2:
        d.rounded_rectangle((14, 14, w - 15, h - 15), 12, outline=GOLD, width=5)
    d.rectangle((6, 6, w - 7, 96), fill=col)
    d.line((6, 96, w - 7, 96), fill=INK, width=5)
    tx = text_img(name, 'anton', 56 if len(name) < 9 else 50, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 51 - tx.size[1] // 2))
    tx = text_img(rate, 'anton', min(104, int(92 * w / 360)) if w < 360 else 104, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 180 - tx.size[1] // 2))
    tx = text_img('a year', 'osw5', 34, GREY); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 262 - tx.size[1] // 2))
    for k in range(3):
        y = 320 + k * 34
        d.line((40, y, w - 40 - (k * 50), y), fill=(200, 192, 178), width=6)
    if kind == 2:
        d.ellipse((w - 120, h - 120, w - 30, h - 30), fill=RED, outline=INK, width=4)
        d.ellipse((w - 104, h - 104, w - 46, h - 46), outline=CREAM, width=3)
    return cutout(im, border=5, shadow=0.3)


def head_tag(c):
    place(c, label('₹10 LAKH · 7 YEARS · 30% TAX SLAB', INK), 540, 215, 1.0, -2)


def s1(c, t):
    head_tag(c)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹3.94 LAKH', GRN, 150, -3, 211), 540, 430, sc, 0, a)
    place(c, text_img('EARNED, AFTER TAX', 'anton', 64, INK), 540, 620, 1.0, -1)
    q = eo(prog(t, 0.2, 0.8)); place(c, doc_img(2, 440), 540 + int((1 - q) * 700), 1010, 1.0, 2)
    tr = at(0, 'RBI', -0.1)
    if t > tr:
        place_text(c, 'RBI Floating Rate Savings Bond', 'mark', 48, INK, 540, 1390, t, 'rb', tr, 'slide', rot=-1.5)
    foot(c, ['Interest earned on ₹10 lakh over 7 years, after 30% tax (cess not included).',
             'RBI bond 8.05% for Jul-Dec 2026, paid every 6 months, taxed at slab.',
             'Illustration, not guaranteed.'], 1560)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    head_tag(c)
    q = pp(t, T0 + 0.05, 0.4, 1.4); place(c, doc_img(0, 360), 260, 620, q, -2)
    to = at(i, 'Only', -0.2)
    if t > to:
        sc, a = slam(t, to); place(c, stamp_c(lakh(FD), BLUE, 92, 3, 41), 730, 560, sc, 0, a)
        place_text(c, 'after tax', 'mark', 48, INK, 730, 690, t, 'at2', to + 0.15, 'slide', rot=2)
    # 7 yearly tax stamps
    place(c, text_img('TAX ON THE INTEREST, EVERY YEAR', 'anton', 54, INK), 540, 1000, 1.0, -1)
    for k in range(7):
        tk = T0 + 0.5 + k * 0.35
        if t > tk:
            sc, a = slam(t, tk, 0.15)
            x = 150 + (k % 4) * 260; y = 1150 + (k // 4) * 190
            place(c, stamp_c('YR %d' % (k + 1), RED, 60, (-4, 3, -2, 4, -3, 2, -1)[k], 300 + k), x + (130 if k >= 4 else 0), y, sc, 0, a)
    foot(c, ['SBI FD 5-10 years 6.05% (general, below ₹3 cr; ratescan.in, checked 12 Dec 2026).',
             'Compounded quarterly; FD interest is taxed each year as it accrues.'], 1600)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    head_tag(c)
    q = pp(t, T0 + 0.05, 0.4, 1.4); place(c, doc_img(1, 380), 300, 620, q, 2)
    ts = at(i, 'slab', -0.2)
    if t > ts:
        place_text(c, 'taxed at your slab', 'mark', 50, INK, 760, 470, t, 'sl', ts, 'slide', rot=-2)
    tw = at(i, 'only when', -0.2)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('ONLY WHEN YOU SELL', RED, 54, -3, 51), 760, 600, sc, 0, a)
    ta = at(i, 'about', -0.2)
    if t > ta:
        sc, a = slam(t, ta); place(c, stamp_c(lakh(DF), ORG, 110, 2, 52), 540, 1060, sc, 0, a)
        place_text(c, 'after tax, in one go at the end', 'mark', 46, INK, 540, 1210, t, 'ae', ta + 0.15, 'slide', rot=-1)
    tn = at(i, 'Not guaranteed', -0.2)
    if t > tn:
        q2 = pp(t, tn, 0.35, 1.3); place(c, card(780, 120, (255, 236, 120)), 540, 1360, q2, -1)
        if q2 > 0.6: place(c, text_img('NOT GUARANTEED: NAV MOVES', 'anton', 58, INK), 540, 1360, 1.0, -1)
    foot(c, ['6.3% = average 5-yr return of the 15 biggest corporate',
             'bond funds (INDmoney, 11 Dec 2026). Their 1-yr return: 3.6%-6.0%.',
             'Debt fund units bought after 1 Apr 2023: gains taxed at slab.'], 1560)


def bar(c, x, base, v, vmax, col, t, tk, maxh=440):
    q = eo(prog(t, tk, 0.7)) if t > tk else 0.0
    hg = int(v / vmax * maxh * q)
    d = ImageDraw.Draw(c)
    if hg > 0:
        d.rounded_rectangle((x - 120, base - hg, x + 120, base), 16, fill=col, outline=INK, width=6)
        place(c, text_img(f'₹{v * q / 1e5:.2f} L', 'anton', 62, col), x, base - hg - 46)


BX = [230, 540, 850]


def s4(c, t):
    i = 3; T0 = STARTS[i]
    head_tag(c)
    base = 1000
    for k, (n, r, v, col) in enumerate(OPTS):
        bar(c, BX[k], base, v, RB * 1.02, col, t, T0 + 0.05 + 0.2 * k)
        place(c, text_img(n, 'anton', 50, INK), BX[k], base + 50)
        place(c, text_img(r, 'osw5', 40, GREY), BX[k], base + 105)
    ImageDraw.Draw(c).line((90, base, 990, base), fill=INK, width=6)
    tw = at(i, 'wins', -0.3)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('WINS', GRN, 70, -6, 61), BX[2], 360, sc, 0, a)
    tc = at(i, 'catch', -0.2)
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('THE CATCH', RED, 80, -3, 62), 540, 1230, sc, 0, a)
    tl = at(i, 'locked', -0.2)
    if t > tl:
        q = pp(t, tl, 0.35, 1.3); place(c, card(900, 100), 540, 1360, q, 1)
        if q > 0.6: place(c, text_img('LOCKED FOR 7 YEARS (60+ can exit early)', 'anton', 46, INK), 540, 1360, 1.0, 1)
    tr = at(i, 'resets', -0.2)
    if t > tr:
        q = pp(t, tr, 0.35, 1.3); place(c, card(900, 100), 540, 1480, q, -1)
        if q > 0.6: place(c, text_img('RATE RESETS 1 JAN & 1 JULY', 'anton', 46, INK), 540, 1480, 1.0, -1)
    foot(c, ['RBI bond rate = NSC rate (7.7%) + 0.35%; interest paid out, not compounded.',
             'FD: DICGC cover up to ₹5 lakh, can break early with a penalty.'], 1610)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('AFTER 30% TAX, ₹10 LAKH, 7 YEARS', INK), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(940, 520), 540, 560, q, 0.6)
    if q > 0.6:
        for k, (n, r, v, col) in enumerate(reversed(OPTS)):
            y = 390 + k * 120
            place(c, text_img(n, 'anton', 58, col), 290, y)
            place(c, text_img(r, 'osw5', 40, GREY), 560, y)
            place(c, text_img(lakh(v), 'anton', 64, INK), 790, y)
        place(c, text_img('Illustration, not guaranteed. Slab 30%, cess not included.', 'type', 24, GREY, 1), 540, 760)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WITH EVERYTHING IN FDs', RED, 48, -3, 163), 540, 980, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1150, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "BOND" FOR THE SHEET', 'anton', 58, INK), 540, 1150)
    foot(c, ['Sources: ratescan.in SBI FD rates (12 Dec 2026), Business Standard (2 Jul 2026),',
             'INDmoney fund data (11 Dec 2026). Not financial advice. Education only.'], 1600)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'Only', -0.2), at(2, 'about', -0.2), at(3, 'wins', -0.3), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('FD vs DEBT FUND vs RBI BOND', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
