"""Is ₹1 crore enough to retire? 4% rule of thumb = ₹33,333/month; 6% inflation; 3% = ₹25,000/month. Female VO, send + CRORE sheet ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'onecrore/'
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
PINK = (214, 60, 110)
PURP = (120, 70, 170)
GOLDD = (200, 140, 20)
import saveshare as SS
# ---- data ----
# 4% rule: Bengen 1994, Journal of Financial Planning (US stocks/bonds from 1926, 30-yr retirements, inflation-adjusted withdrawals)
# India CPI ~6-7% avg over two decades (Outlook Money, 31 Jul 2026); RBI target 4% (2-6% band) to Mar 2031 (Business Today, 25 Mar 2026)
# Safer Indian withdrawal 2.5-3% (Outlook Money, 31 Jul 2026). Our maths.
CR = 1e7
M4 = CR * 0.04 / 12            # 33,333
M3 = CR * 0.03 / 12            # 25,000
I10 = M4 * 1.06 ** 10          # 59,694
I20 = M4 * 1.06 ** 20          # 1,06,903
NEED4 = 50000 * 12 / 0.04 / CR # 1.5 cr
NEED3 = 50000 * 12 / 0.03 / CR # 2.0 cr


def inr(v):
    v = int(round(v)); s = str(v)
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


def vbar(c, t, t0, x, v, vmax, col, txt, name, base=1330, H0=640, w=230):
    if t < t0: return
    p = eo(prog(t, t0 + 0.05, 0.8)); h = int(H0 * v * p / vmax)
    place(c, cutout(bar(w, h, col), border=4, shadow=0.25), x, base - h // 2)
    place(c, text_img('₹' + inr(v * p), 'anton', 58, INK), x, base - h - 50, pp(t, t0, 0.35, 1.3), 0)
    place(c, text_img(name, 'anton', 46, INK), x, base + 55, 1.0, 0)


def coin(c, x, y, r, t0, t):
    if t < t0: return
    q = pp(t, t0, 0.35, 1.4)
    im = Image.new('RGBA', (2 * r + 8, 2 * r + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((4, 4, 2 * r + 4, 2 * r + 4), fill=GOLD + (255,), outline=INK, width=5)
    d.ellipse((4 + r * 0.25, 4 + r * 0.25, 2 * r + 4 - r * 0.25, 2 * r + 4 - r * 0.25), outline=(150, 100, 10), width=4)
    place(c, im, x, y, q, 0)
    place(c, text_img('₹', 'anton', int(r * 0.9), INK), x, y, q, 0)


def s1(c, t):
    i = 0
    sc, a = slam(t, -0.3); place(c, stamp_c('₹33,333/MONTH', GRN2, 116, -4, 151), 540, 470, sc, 0, a)
    place(c, text_img('is all ₹1 crore pays you', 'mark', 76, INK), 540, 690, 1.0, -2)
    tb = at(i, 'four percent', -0.3)
    if t > tb:
        q = pp(t, tb, 0.35, 1.3); place(c, card(820, 170, (255, 236, 120)), 540, 890, q, 1.5)
        if q > 0.6: place(c, text_img('THE 4% RULE OF THUMB', 'anton', 72, INK), 540, 890, 1.0, 1.5)
    for k in range(5):
        coin(c, 220 + k * 160, 1200 - (k % 2) * 60, 70, 0.6 + 0.25 * k, t)
    foot(c, ['₹1 crore x 4% = ₹4 lakh a year = ₹33,333 a month.',
             'Rule of thumb, not a guarantee. Before tax.'], 1600)


def s2(c, t):
    i = 1
    head_tag(c, 'THE 4% RULE')
    rows = [('₹1 CRORE', INK, STARTS[i] + 0.05), ('x 4% = ₹4 LAKH A YEAR', BLUE, at(i, 'four lakh', -0.3)),
            ('= ₹33,333 A MONTH', GRN2, at(i, 'four lakh', 0.5))]
    q0 = pp(t, STARTS[i] + 0.05, 0.35, 1.3); place(c, card(940, 470), 540, 580, q0, -0.8)
    for k, (s, col, t0) in enumerate(rows):
        if t > t0 and q0 > 0.6: place(c, text_img(s, 'anton', 82 if k == 0 else 66, col), 540, 430 + k * 140, pp(t, t0, 0.3, 1.4), -0.8)
    tu = at(i, 'US study', -0.4)
    if t > tu:
        q = pp(t, tu, 0.35, 1.3); place(c, card(900, 300, (255, 236, 120)), 540, 1090, q, 1.2)
        if q > 0.6:
            place(c, text_img('US STUDY, 1994', 'osw5', 50, GREY), 540, 1000, 1.0, 1.2)
            place(c, text_img('LASTED 30 YEARS', 'anton', 92, INK), 540, 1100, 1.0, 1.2)
            place(c, text_img('withdrawal raised with inflation each year', 'mark', 40, INK), 540, 1190, 1.0, 1.2)
    foot(c, ['William Bengen, Journal of Financial Planning, 1994: US stocks and bonds from 1926.',
             'Taxes and fees not included. Rule of thumb, not a guarantee.'], 1600, size=22)


def s3(c, t):
    i = 2
    head_tag(c, 'SAME LIFESTYLE, 6% INFLATION', RED)
    vbar(c, t, STARTS[i] + 0.05, 230, M4, I20 * 1.05, GREY, '', 'TODAY')
    vbar(c, t, at(i, 'sixty thousand', -0.3), 540, I10, I20 * 1.05, ORG, '', 'IN 10 YRS')
    vbar(c, t, at(i, 'over a lakh', -0.3), 850, I20, I20 * 1.05, RED, '', 'IN 20 YRS')
    foot(c, ['India CPI averaged about 6-7% a year over two decades (Outlook Money, 31 Jul 2026).',
             '₹33,333 x 1.06^10 and ^20. Illustration, not guaranteed.'], 1600, size=22)


def ratecard(c, t, t0, y, rate, monthly, col, rot):
    if t < t0: return
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 230), 540, y, q, rot)
    if q > 0.6:
        place(c, text_img(rate, 'anton', 76, INK), 270, y, 1.0, rot)
        place(c, text_img(monthly, 'anton', 76, col), 720, y, 1.0, rot)


def s4(c, t):
    i = 3
    head_tag(c, 'WHAT ₹1 CRORE PAYS A MONTH')
    ratecard(c, t, STARTS[i] + 0.05, 520, '4% RULE', '₹33,333', GRN2, -1)
    ratecard(c, t, at(i, 'three percent', -0.3), 800, '3% (SAFER?)', '₹25,000', RED, 1)
    ts = at(i, 'Spend fifty', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SPEND ₹50K A MONTH?', INK, 78, -2, 33), 540, 1090, sc, 0, a)
    tn = at(i, 'You need', -0.2)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NEED ₹2 CRORE', RED, 120, 3, 71), 540, 1320, sc, 0, a)
    foot(c, ['Safer Indian withdrawal rate 2.5-3% (Outlook Money, 31 Jul 2026).',
             '₹50,000 x 12 / 3% = ₹2 crore. At 4%: ₹1.5 crore. Illustration, not guaranteed.'], 1600, size=22)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('IS ₹1 CRORE ENOUGH?', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 600), 540, 610, q, 0.6)
    if q > 0.6:
        place(c, text_img('₹1 CRORE, IN RETIREMENT', 'anton', 60, INK), 540, 400)
        place(c, text_img('4% RULE: ₹33,333 A MONTH', 'anton', 62, GRN2), 540, 495)
        place(c, text_img('3% (SAFER): ₹25,000 A MONTH', 'anton', 62, RED), 540, 590)
        place(c, text_img('6% INFLATION: ₹33K TO ₹60K IN 10 YRS', 'anton', 52, ORG), 540, 685)
        place(c, text_img('₹50K/MONTH NEEDS ₹1.5-2 CRORE', 'anton', 56, BLUE), 540, 775)
        place(c, text_img('Rules of thumb. Before tax.', 'mark', 34, GREY), 540, 850)
    tk = at(i, 'Comment', -0.2)
    if t > tk:
        place(c, TEA.label('COMMENT "CRORE" FOR THE SHEET', INK), 540, 1010, pp(t, tk, 0.35, 1.3), 1.5)
    ts = at(i, 'send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO THINKS ₹1 CRORE IS THE FINISH LINE', RED, 37, -3, 163), 540, 1220, sc, 0, a)
    foot(c, ['Sources: Bengen (1994), Outlook Money (31 Jul 2026), Business Today.',
             'Illustration, not guaranteed. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(3, 'Spend fifty', -0.3), at(3, 'You need', -0.2), at(4, 'send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('IS ₹1 CRORE ENOUGH?', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
