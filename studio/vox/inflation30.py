"""Inflation: ₹1 crore in 2046 buys what ₹28 lakh buys today (CPI-IW 3.6x 2006-07 to Oct 2026), petrol, gold, basket (collage, male VO, comment PRICES)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'inflation30/'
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
# CPI-IW (2001=100) 2006-07 average = 125 (RBI Handbook of Statistics, Table 34, 31 Jul 2026)
# CPI-IW Oct 2026 = 156.7 (2016=100, Labour Bureau press release Nov 2026) x linking factor 2.88 (Labour Bureau, Oct 2020)
# Petrol Delhi: ₹47.51 from 6 Jun 2006 (PPAC RSP table); ₹102.12 on 11 Dec 2026 (HDFC Sky news)
# Gold: ₹9,240 per 10 g = 2006-07 Mumbai average (RBI Handbook Table 35); ₹1,26,898 = MCX Gold Feb futures 14 Dec 2026 11:49 IST (INDmoney)
CPI_OLD = 125.0; CPI_NEW = 156.7 * 2.88
MULT = CPI_NEW / CPI_OLD
RATE = MULT ** (1 / 20) - 1
REAL = 1e7 / MULT
PET = (47.51, 102.12); GLD = (9240, 126898)


def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


@functools.lru_cache(None)
def note_img(w=820):
    """Paper ₹1 crore 'note'."""
    h = int(w * 0.46)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=(214, 236, 214), outline=INK, width=6)
    d.rounded_rectangle((16, 16, w - 17, h - 17), 14, outline=(40, 130, 80), width=4)
    d.ellipse((w - 250, h // 2 - 95, w - 60, h // 2 + 95), fill=(190, 222, 190), outline=(40, 130, 80), width=4)
    tx = text_img('₹', 'anton', 150, (40, 130, 80)); im.alpha_composite(tx, (w - 155 - tx.size[0] // 2, h // 2 - tx.size[1] // 2))
    tx = text_img('₹1 CRORE', 'anton', int(w * 0.14), INK); im.alpha_composite(tx, (60, h // 2 - tx.size[1] // 2 - 20))
    tx = text_img('TODAY\'S VALUE', 'osw5', 34, GREY); im.alpha_composite(tx, (66, h // 2 + 55))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def price_tag(year, price, col, w=380):
    h = 300
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240), outline=INK, width=6)
    d.rectangle((6, 6, w - 7, 86), fill=col); d.line((6, 86, w - 7, 86), fill=INK, width=5)
    tx = text_img(year, 'anton', 56, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 46 - tx.size[1] // 2))
    fs = 96
    while text_w(price, 'anton', fs) > w - 40: fs -= 4
    tx = text_img(price, 'anton', fs, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 190 - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


def arrow(c, t, t0, y):
    p = eo(prog(t, t0, 0.4))
    if p > 0: marker_line(c, [(380, y), (380 + 320 * p, y)], 1.0, RED, 12, head=p > 0.95, head_size=34)


def head_tag(c, txt='IF PRICES RISE LIKE 2006 TO 2026'):
    place(c, label(txt, INK), 540, 215, 1.0, -2)


def s1(c, t):
    head_tag(c)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹28 LAKH', RED, 170, -3, 211), 540, 440, sc, 0, a)
    place(c, text_img('IS ALL ₹1 CRORE BUYS IN 2046', 'anton', 64, INK), 540, 640, 1.0, -1)
    # the note shrinks to its real value
    t1 = at(0, 'that', -0.1)
    q = eo(prog(t, t1, 1.6)) if t > t1 else 0.0
    s = 1.0 - (1 - 1 / MULT) * q
    place(c, note_img(), 540, 1010, 0.25 + 0.75 * s if q > 0 else 1.0, 2)
    if q > 0.9:
        place_text(c, 'same note, 1/3.6 of the shopping', 'mark', 50, INK, 540, 1300, t, 'sm', t1 + 1.5, 'slide', rot=-1.5)
    foot(c, ['₹1 crore ÷ 3.61 = ₹27.7 lakh (rounded to ₹28 lakh) in today\'s money,',
             'if prices rise 6.6% a year for 20 years, like 2006-07 to Oct 2026 (CPI-IW).',
             'Illustration, not guaranteed.'], 1560)


def compare(c, t, i, item, old, new, mult, col, src):
    T0 = STARTS[i]
    head_tag(c, item)
    place(c, price_tag('2006', old, GREY), 230, 560, pp(t, T0 + 0.05, 0.4, 1.4), -2)
    tn = at(i, 'Today', -0.25)
    arrow(c, t, tn - 0.35, 560)
    if t > tn:
        sc, a = slam(t, tn); place(c, price_tag('TODAY', new, col), 850, 560, sc, 2, a)
    elif t > T0 + 0.6:
        place(c, stamp_c('TODAY = ?', INK, 84, 4, 400 + i), 820, 560, 1.0 + 0.04 * math.sin(t * 9), 0)
        place(c, text_img('guess first', 'mark', 50, GREY), 540, 1000, 1.0, -1.5)
    tm = tn + 0.9
    if t > tm:
        sc, a = slam(t, tm); place(c, stamp_c(mult, RED, 150, -4, 300 + i), 540, 1020, sc, 0, a)
        place_text(c, 'costlier', 'mark', 60, INK, 540, 1200, t, 'cx%d' % i, tm + 0.15, 'slide', rot=2)
    foot(c, src, 1580)


def s2(c, t):
    compare(c, t, 1, 'PETROL, 1 LITRE, DELHI', '₹47.51', '₹102.12', f'{PET[1] / PET[0]:.1f}x', ORG,
            ['2006: ₹47.51 from 6 Jun 2006 (PPAC, retail price at Delhi).',
             'Today: ₹102.12 on 11 Dec 2026 (HDFC Sky fuel prices).'])


def s3(c, t):
    compare(c, t, 2, 'GOLD, 10 GRAMS', '₹9,240', '₹1,26,898', f'{GLD[1] / GLD[0]:.1f}x', GOLD,
            ['2006: ₹9,240 = 2006-07 Mumbai average (RBI Handbook, Table 35).',
             'Today: MCX gold Feb futures, 14 Dec 2026, 11:49 am (INDmoney).'])


def s4(c, t):
    i = 3; T0 = STARTS[i]
    head_tag(c, 'THE WHOLE SHOPPING BASKET (CPI-IW)')
    base = 1080; d = ImageDraw.Draw(c)
    for k, (yr, v, col) in enumerate((('2006-07', 100, GREY), ('OCT 2026', 100 * MULT, BLUE))):
        x = (330, 750)[k]; tk = T0 + 0.1 + 0.6 * k
        q = eo(prog(t, tk, 0.8)) if t > tk else 0.0
        hg = int(v / (100 * MULT) * 620 * q)
        if hg > 0:
            d.rounded_rectangle((x - 140, base - hg, x + 140, base), 16, fill=col, outline=INK, width=6)
            place(c, text_img('₹' + inr(v * q), 'anton', 76, col), x, base - hg - 52)
        place(c, text_img(yr, 'anton', 52, INK), x, base + 52)
    d.line((110, base, 970, base), fill=INK, width=6)
    tx = at(i, 'three point six', -0.2)
    if t > tx:
        sc, a = slam(t, tx); place(c, stamp_c('3.6x', RED, 120, -6, 61), 330, 640, sc, 0, a)
    tr = at(i, 'six point six', -0.2)
    if t > tr:
        q = pp(t, tr, 0.35, 1.3); place(c, card(880, 130, (255, 236, 120)), 540, 1290, q, -1)
        if q > 0.6: place(c, text_img(f'ABOUT {RATE * 100:.1f}% A YEAR, FOR 20 YEARS', 'anton', 60, INK), 540, 1290, 1.0, -1)
    foot(c, ['What ₹100 of shopping in 2006-07 costs now. CPI for Industrial Workers:',
             '125 (2001=100, RBI Handbook) to 156.7 Oct 2026 (2016=100) × 2.88 link = 451.'], 1580)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('2006 TO 2026: WHAT GOT COSTLIER', INK), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(940, 520), 540, 560, q, 0.6)
    if q > 0.6:
        rows = [('PETROL /L', '₹47.51 to ₹102', ORG), ('GOLD /10 G', '₹9,240 to ₹1.27 L', GOLD),
                ('BASKET', '₹100 to ₹361', BLUE), ('₹1 CRORE IN 2046', 'ABOUT ₹28 LAKH', RED)]
        for k, (n, v, col) in enumerate(rows):
            y = 380 + k * 100
            place(c, text_img(n, 'anton', 50, col), 300, y)
            place(c, text_img(v, 'anton', 54, INK), 730, y)
        place(c, text_img('₹28 lakh is an illustration, not guaranteed.', 'type', 24, GREY, 1), 540, 790)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO SAYS ₹1 CR IS ENOUGH', RED, 44, -3, 163), 540, 980, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1150, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "PRICES" FOR THE SHEET', 'anton', 58, INK), 540, 1150)
    foot(c, ['Sources: RBI Handbook (Jul 2026), Labour Bureau CPI-IW (Oct 2026),',
             'PPAC, HDFC Sky (11 Dec 2026), INDmoney (14 Dec 2026).',
             'Not financial advice. Education only.'], 1580)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'Today', -0.25), at(2, 'Today', -0.25), at(3, 'three point six', -0.2), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('PRICES 2006 TO 2026', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
