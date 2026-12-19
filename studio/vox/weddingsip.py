"""Wedding SIP: ₹20 lakh wedding fund at 12% for 20 yrs ≈ ₹1.93 cr; avg wedding ₹40.9 L (WedMeGood 2026-27); Priya (fictional) ₹24k SIP x 5 yrs. Female VO, comment WEDDING"""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'weddingsip/'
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
# Average Indian wedding 2026: ₹40.9 lakh, up 4% (WedMeGood Annual Wedding Industry Report 2026-2027, 3 Dec 2026;
#   also Business Today 10 Dec 2026). 81% fund mainly from savings, 9% take a bank loan (same report).
# Story: Priya is a fictional name. ₹24,000/month SIP for 5 yrs at 12% (1%/month, start of month) = ₹19.8 lakh ≈ ₹20 lakh.
# ₹20 lakh lump sum at 12%/yr: 10 yrs ₹62.1 lakh, 20 yrs ₹1.93 crore. Illustration, not guaranteed (our calculation).
FUND = 20e5; SIPM = 24000
F = lambda n: ((1.01 ** n - 1) / 0.01) * 1.01
YRS = [SIPM * F(12 * y) for y in range(1, 6)]
V10 = FUND * 1.12 ** 10; V20 = FUND * 1.12 ** 20
PINK = (214, 60, 110)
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
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


def s1(c, t):
    i = 0
    head_tag(c, 'A ₹20 LAKH WEDDING FUND')
    sc, a = slam(t, -0.15); place(c, stamp_c('₹1.9 CRORE', GRN2, 150, -3, 211), 540, 470, sc, 0, a)
    place(c, text_img('IT COULD GROW INTO', 'anton', 84, INK), 540, 690, 1.0, -1)
    tw = at(i, 'twenty lakh', -0.2)
    if t > tw:
        q = pp(t, tw, 0.35, 1.3); place(c, card(900, 300, (255, 236, 120)), 540, 1000, q, -1)
        if q > 0.6:
            place(c, text_img('₹20 LAKH TODAY', 'anton', 96, PINK), 540, 940, 1.0, -1)
            place(c, text_img('if it stays invested', 'mark', 50, INK), 540, 1060, 1.0, -1)
    ty = at(i, 'for twenty years', -0.1)
    if t > ty:
        sc, a = slam(t, ty); place(c, stamp_c('20 YEARS', RED, 80, 6, 31), 790, 1260, sc, 0, a)
    foot(c, ['₹20 lakh at 12% a year for 20 years = ~₹1.93 crore.',
             'Illustration, not guaranteed. Our calculation.'], 1580)


def s2(c, t):
    i = 1
    head_tag(c, 'AVERAGE INDIAN WEDDING, 2026')
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 420), 540, 600, q, 0.6)
    if q > 0.6:
        v = 40.9 * eo(prog(t, t0 + 0.1, 0.9))
        place(c, text_img(f'₹{v:.1f} LAKH', 'anton', 150, PINK), 540, 560)
        place(c, text_img('per wedding (up 4% in a year)', 'mark', 44, GREY), 540, 700)
    te = at(i, 'eighty one', -0.3)
    if t > te:
        y = 1100; W0 = 860; x0 = 110
        qq = pp(t, te, 0.3, 1.3)
        place(c, text_img('HOW COUPLES PAY', 'anton', 58, INK), 540, 940, qq, -1)
        p = eo(prog(t, te + 0.05, 0.7))
        place(c, cutout(bar(W0, 110, (232, 224, 208)), border=4, shadow=0.25), x0 + W0 // 2, y)
        w1 = int(W0 * 0.81 * p); w2 = int(W0 * 0.09 * p)
        if w1 > 4: place(c, bar(w1, 98, GRN2), x0 + w1 // 2, y)
        if w2 > 4: place(c, bar(w2, 98, RED), x0 + int(W0 * 0.81 * p) + w2 // 2, y)
        if p > 0.3:
            place(c, text_img(f'{round(81 * p)}% SAVINGS', 'anton', 60, CREAM), x0 + w1 // 2, y + 2)
        if p > 0.8:
            place(c, text_img('9% BANK LOAN', 'anton', 44, RED), 760, y + 120)
    foot(c, ['WedMeGood Annual Wedding Industry Report 2026-27 (Dec 2026),',
             'also reported by Business Today (10 Dec 2026).'], 1580)


def s3(c, t):
    i = 2
    head_tag(c, "PRIYA'S WEDDING FUND")
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3)
    place(c, card(700, 170, (255, 236, 120)), 540, 400, q, -1.5)
    if q > 0.6:
        place(c, text_img('MEET PRIYA', 'anton', 80, INK), 540, 380, 1.0, -1.5)
        place(c, text_img('(fictional name)', 'type', 28, GREY, 1), 540, 450, 1.0, -1.5)
    ts = at(i, 'twenty four', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('₹24,000 SIP / MONTH', BLUE, 64, -2, 57), 540, 600, sc, 0, a)
    tb = at(i, 'built', -0.1)
    if t > tb:
        base = 1380; HMAX = 560
        for k, v in enumerate(YRS):
            tk = tb + k * 0.35
            if t < tk: continue
            p = eo(prog(t, tk, 0.4)); h = int(HMAX * v / YRS[-1] * p)
            x = 180 + k * 180
            place(c, cutout(bar(120, h, GOLD if k < 4 else GRN2), border=4, shadow=0.25), x, base - h // 2)
            place(c, text_img(f'YR {k + 1}', 'anton', 40, INK), x, base + 45)
            if p > 0.8: place(c, text_img(f'₹{v / 1e5:.1f}L', 'anton', 38, INK), x, base - h - 32)
        tf = at(i, 'over five', -0.1)
        if t > tf:
            sc, a = slam(t, tf); place(c, stamp_c('ABOUT ₹20 LAKH IN 5 YEARS', GRN2, 62, 4, 91), 420, 760, sc, 0, a)
    foot(c, ['₹24,000 a month for 5 years at 12% (1% a month) = ₹19.8 lakh.',
             'Illustration, not guaranteed. Story and name are fictional.'], 1580)


def s4(c, t):
    i = 3
    head_tag(c, 'IF THE ₹20 LAKH STAYS INVESTED')
    rows = [('TODAY', FUND, '₹20 LAKH', PINK, None), ('10 YEARS', V10, '₹62 LAKH', GOLD, 'sixty two'),
            ('20 YEARS', V20, '₹1.93 CRORE', GRN2, 'one point nine')]
    for k, (nm, v, txt, col, key) in enumerate(rows):
        t0 = at(i, key, -0.3) if key else STARTS[i] + 0.05
        if t < t0: continue
        y = 470 + k * 330
        place(c, text_img(nm, 'anton', 58, INK), 540, y - 95, pp(t, t0, 0.35, 1.3), -1)
        p = eo(prog(t, t0 + 0.05, 0.7)); w = int(860 * v / V20 * p)
        place(c, cutout(bar(w, 100, col), border=4, shadow=0.25), 110 + w // 2, y + 10)
        if p > 0.4:
            tx = text_img(txt, 'anton', 62, CREAM if w > 480 else INK)
            place(c, tx, 110 + w // 2 if w > 480 else 110 + w + 30 + tx.size[0] // 2, y + 12)
    tl = at(i, 'one point nine', 0.6)
    if t > tl:
        sc, a = slam(t, tl); place(c, stamp_c('ALMOST 10X', RED, 72, -4, 41), 540, 1380, sc, 0, a)
    foot(c, ['12% a year compounded, lump sum. Equity returns vary and can be negative.',
             'Illustration, not guaranteed. Our calculation.'], 1580)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('CELEBRATE, BUT…', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 500), 540, 560, q, 0.6)
    if q > 0.6:
        place(c, text_img('A ₹20 LAKH WEDDING FUND', 'anton', 64, INK), 540, 400)
        place(c, text_img('= ~₹1.9 CRORE', 'anton', 120, GRN2), 540, 540)
        place(c, text_img('in 20 years at 12% (illustration)', 'mark', 40, GREY), 540, 680)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND PLANNING A BIG FAT WEDDING', RED, 40, -3, 163), 540, 960, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(940, 150, (255, 236, 120)), 540, 1180, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "WEDDING" FOR THE SHEET', 'anton', 58, INK), 540, 1180)
    foot(c, ['Average wedding ₹40.9 lakh: WedMeGood report 2026-27. Returns: 12% a year,',
             'our calculation, not guaranteed. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'for twenty years', -0.1), at(2, 'twenty four', -0.2), at(2, 'over five', -0.1), at(3, 'one point nine', 0.6),
            at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('WEDDING MONEY MATHS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
