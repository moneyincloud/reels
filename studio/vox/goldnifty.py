"""₹1 lakh in Dec 2016: gold ₹4.60 L vs Nifty 50 ₹3.19 L vs FD ₹1.95 L (before tax) on 22-23 Dec 2026. Female VO, send ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'goldnifty/'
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
# Gold 24K (99.9) Mumbai: ₹27,430/10 g on 23 Dec 2016 (PTI via Business Standard) -> ₹1,26,110/10 g on 23 Dec 2026 (HDFC Sky / Goodreturns)
# Nifty 50 (price index): 7,985.75 close 23 Dec 2016 (domain-b) -> 25,465.20 close 22 Dec 2026 (INDmoney)
# FD: 6.9% a year (SBI 1-year rate from 17 Nov 2016, Business Standard/PTI), compounded yearly for 10 yrs, before tax; 30% slab -> 4.83% net
G0, G1 = 27430, 126110
N0, N1 = 7985.75, 25465.20
GOLDV = 100000 * G1 / G0 / 1e5        # 4.60 lakh
NIFV = 100000 * N1 / N0 / 1e5         # 3.19
FDV = 1.069 ** 10                     # 1.95
FDT = (1 + 0.069 * 0.7) ** 10         # 1.60
VMAX = 4.8


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


def hbar(c, t, t0, y, v, vmax, col, txt, name, x0=110, W0=860, v0=None, d=0.9):
    if t < t0: return
    place(c, text_img(name, 'anton', 52, INK), 540, y - 90, pp(t, t0, 0.35, 1.3), -1)
    p = eo(prog(t, t0 + 0.05, d)); vv = (v0 if v0 is not None else 0) + (v - (v0 if v0 is not None else 0)) * p
    w = int(W0 * vv / vmax)
    place(c, cutout(bar(w, 100, col), border=4, shadow=0.25), x0 + w // 2, y + 10)
    s = txt.format(vv)
    tx = text_img(s, 'anton', 62, CREAM if w > 480 else INK)
    place(c, tx, x0 + w // 2 if w > 480 else x0 + w + 30 + tx.size[0] // 2, y + 12)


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
    sc, a = slam(t, -0.3); place(c, stamp_c('₹4.6 LAKH', GOLDD, 180, -4, 151), 540, 470, sc, 0, a)
    place(c, text_img('from ₹1 lakh of gold', 'mark', 72, INK), 540, 700, 1.0, -2)
    tb = at(i, 'December', -0.3)
    if t > tb:
        q = pp(t, tb, 0.35, 1.3); place(c, card(860, 170, (255, 236, 120)), 540, 900, q, 1.5)
        if q > 0.6: place(c, text_img('BOUGHT DEC 2016, WORTH TODAY', 'anton', 64, INK), 540, 900, 1.0, 1.5)
    for k in range(5):
        coin(c, 220 + k * 160, 1200 - (k % 2) * 60, 70, 0.6 + 0.25 * k, t)
    foot(c, ['24K gold, Mumbai: ₹27,430 per 10 g (23 Dec 2016) to ₹1,26,110 (23 Dec 2026).',
             'Before making charges and GST. Past returns, not a promise.'], 1600)


def bars3(c, t, i, gt, nt, ft, fv=None, fv0=None, fname='BANK FD AT 6.9% (BEFORE TAX)', ftxt='₹{:.2f} LAKH'):
    hbar(c, t, gt, 520, GOLDV, VMAX, GOLD, '₹{:.2f} LAKH', 'GOLD', d=0.01 if gt < STARTS[i] else 0.9)
    hbar(c, t, nt, 820, NIFV, VMAX, BLUE, '₹{:.2f} LAKH', 'NIFTY 50 (PRICE ONLY)')
    hbar(c, t, ft, 1120, fv if fv is not None else FDV, VMAX, GRN2, ftxt, fname, v0=fv0)


def s2(c, t):
    i = 1
    head_tag(c, '₹1 LAKH: DEC 2016 TO DEC 2026')
    bars3(c, t, i, STARTS[i] - 1, at(i, 'Nifty', -0.4), at(i, 'bank FD', -0.3))
    tu = at(i, 'Under two', -0.2)
    if t > tu:
        sc, a = slam(t, tu); place(c, stamp_c('FD: UNDER ₹2 LAKH', RED, 70, 3, 33), 600, 1370, sc, 0, a)
    foot(c, ['Nifty 50 index 7,985.75 (23 Dec 2016) to 25,465.20 (22 Dec 2026). Dividends not added.',
             'FD: SBI 1-year rate from Nov 2016, held 10 years, yearly compounding. Illustration.'], 1600, size=22)


def pricecard(c, t, t0, y, name, a, b, col, rot):
    if t < t0: return
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 300), 540, y, q, rot)
    if q > 0.6:
        place(c, text_img(name, 'osw5', 44, GREY), 540, y - 100, 1.0, rot)
        place(c, text_img(a, 'anton', 84, INK), 280, y + 20, 1.0, rot)
        ImageDraw.Draw(c).polygon([(495, y + 8), (555, y + 8), (555, y - 8), (590, y + 20), (555, y + 48), (555, y + 32), (495, y + 32)], fill=col, outline=INK)
    tb = t0 + 0.9
    if t > tb:
        sc, al = slam(t, tb); place(c, stamp_c(b, col, 84, -3, 71), 790, y + 20, sc, 0, al)


def s3(c, t):
    i = 2
    head_tag(c, 'WHAT MOVED')
    pricecard(c, t, STARTS[i] + 0.05, 620, '24K GOLD, 10 GRAMS (MUMBAI)', '₹27,430', '₹1,26,110', GOLDD, -1.2)
    pricecard(c, t, at(i, 'The Nifty', -0.2), 1080, 'NIFTY 50 INDEX', '7,986', '25,465', BLUE, 1.2)
    tg = at(i, 'The Nifty', -0.3)
    foot(c, ['Gold: PTI (Business Standard) 23 Dec 2016; HDFC Sky/Goodreturns 23 Dec 2026.',
             'Nifty: domain-b 23 Dec 2016 close; INDmoney 22 Dec 2026 close.'], 1600, size=22)


def s4(c, t):
    i = 3
    head_tag(c, 'THE CATCH', RED)
    tt = at(i, 'thirty percent', -0.3)
    if t < tt:
        bars3(c, t, i, STARTS[i] - 1, STARTS[i] - 1, STARTS[i] - 1)
    else:
        bars3(c, t, i, STARTS[i] - 1, STARTS[i] - 1, tt, FDT, FDV, 'BANK FD, AFTER 30% TAX')
        sc, a = slam(t, tt + 0.6); place(c, stamp_c('AFTER TAX: ₹1.6 LAKH', RED, 66, -3, 71), 620, 1310, sc, 0, a) if t > tt + 0.6 else None
    tr = at(i, 'last decade', -0.3)
    if t > tr:
        q = pp(t, tr, 0.35, 1.3); place(c, card(900, 140, (255, 236, 120)), 540, 1500, q, -1)
        if q > 0.6: place(c, text_img("PAST WINNER IS NO PROMISE", 'anton', 64, INK), 540, 1500, 1.0, -1)
    foot(c, ['FD tax at 30% slab on interest each year, cess not included. Our calculation.'], 1640, size=22)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('₹1 LAKH: DEC 2016 TO DEC 2026', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 560), 540, 590, q, 0.6)
    if q > 0.6:
        place(c, text_img('WHAT ₹1 LAKH BECAME', 'anton', 60, INK), 540, 400)
        place(c, text_img('GOLD (24K)   ₹4.60 LAKH', 'anton', 66, GOLDD), 540, 500)
        place(c, text_img('NIFTY 50   ₹3.19 LAKH', 'anton', 66, BLUE), 540, 600)
        place(c, text_img('FD 6.9%   ₹1.95 L  (₹1.60 L after tax)', 'anton', 54, GRN2), 540, 700)
        place(c, text_img('Nifty is price only; dividends would add more.', 'mark', 36, GREY), 540, 790)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO SAYS GOLD IS A WASTE', RED, 46, -3, 163), 540, 1080, sc, 0, a)
    foot(c, ['Sources: PTI/Business Standard, HDFC Sky/Goodreturns, domain-b, INDmoney.',
             'Past returns, not a promise. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'Under two', -0.2), STARTS[2] + 0.95, at(2, 'The Nifty', 0.7), at(3, 'thirty percent', 0.3), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('GOLD vs NIFTY vs FD', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
