"""Old vs new tax regime FY 2026-27 at ₹10/15/20 lakh salary: new regime tax ₹0 / ₹97,500 / ₹1.92 L vs old (80C+80D) ₹70,200 / ₹2.03 L / ₹3.59 L; old wins only above ₹4.5 / 5.4 / 7.1 L deductions. Male VO, send + REGIME sheet ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'regime/'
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

# ---- data: FY 2026-27 slabs unchanged by Budget 2026 (Business Today, 1 Feb 2026) ----
# New: 0-4L nil, 4-8 5%, 8-12 10%, 12-16 15%, 16-20 20%, 20-24 25%, >24 30%; 87A rebate to ₹12 L; std ded ₹75,000.
# Old (under 60): 0-2.5 nil, 2.5-5 5%, 5-10 20%, >10 30%; 87A to ₹5 L; std ded ₹50,000. 4% cess both. Salaried.
L = 1e5
def _slab(x, s):
    t = 0; p = 0
    for lim, r in s:
        if x > p: t += (min(x, lim) - p) * r
        p = lim
    return t
NEWS = [(4e5, 0), (8e5, .05), (12e5, .10), (16e5, .15), (20e5, .20), (24e5, .25), (1e12, .30)]
OLDS = [(2.5e5, 0), (5e5, .05), (10e5, .20), (1e12, .30)]
def tax_new(g):
    x = g - 75000; t = _slab(x, NEWS)
    t = 0 if x <= 12e5 else min(t, x - 12e5)
    return t * 1.04
def tax_old(g, d=175000):
    x = max(0, g - 50000 - d); t = _slab(x, OLDS)
    return (0 if x <= 5e5 else t) * 1.04
def breakeven(g):
    d = 0
    while tax_old(g, d) > tax_new(g): d += 1000
    return d
SAL = [10 * L, 15 * L, 20 * L]
TN = {g: tax_new(g) for g in SAL}; TO = {g: tax_old(g) for g in SAL}; BE = {g: breakeven(g) for g in SAL}
assert round(TN[15 * L]) == 97500 and round(TO[15 * L]) == 202800 and BE[10 * L] == 450000


def inr(v):
    v = int(round(v)); s = str(v)
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


def lk(v): return '₹%.2f L' % (v / L) if v >= L else '₹' + inr(v)


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


def vbar(c, t, t0, x, v, vmax, col, name, base=1330, H0=640, w=280):
    if t < t0: return
    p = eo(prog(t, t0 + 0.05, 0.8)); h = int(H0 * v * p / vmax)
    place(c, cutout(bar(w, h, col), border=4, shadow=0.25), x, base - h // 2)
    place(c, text_img(lk(v * p), 'anton', 70, INK), x, base - h - 50, pp(t, t0, 0.35, 1.3), 0)
    place(c, text_img(name, 'anton', 46, INK), x, base + 55, 1.0, 0)


def ratecard(c, t, t0, y, left, right, col, rot, ls=66, rs=76):
    if t < t0: return
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 200), 540, y, q, rot)
    if q > 0.6:
        place(c, text_img(left, 'anton', ls, INK), 300, y, 1.0, rot)
        place(c, text_img(right, 'anton', rs, col), 760, y, 1.0, rot)


ASSUME = 'Salaried, under 60, FY 2026-27 slabs, 4% cess included.'


def s1(c, t):
    i = 0
    sc, a = slam(t, -0.3); place(c, stamp_c('₹97,500', GRN2, 190, -4, 151), 540, 470, sc, 0, a)
    place(c, text_img('NEW regime tax', 'mark', 64, INK), 540, 680, 1.0, -2)
    place(c, text_img('on a ₹15 lakh salary', 'mark', 64, INK), 540, 760, 1.0, -2)
    to = at(i, 'Old regime', -0.3)
    if t < to:
        place(c, cutout(bar(560, 22, GRN2), border=3, shadow=0.2), 540, 1000, pp(t, 0.4, 0.4, 1.3), -2)
        place(c, text_img('vs OLD REGIME ...?', 'anton', 90, GREY), 540, 1150, pp(t, 1.2, 0.4, 1.3), 2)
    if t > to:
        q = pp(t, to, 0.35, 1.3); place(c, card(900, 260, (255, 236, 120)), 540, 1010, q, 1.2)
        if q > 0.6:
            place(c, text_img('OLD REGIME', 'anton', 70, INK), 540, 960, 1.0, 1.2)
            place(c, text_img('80C ₹1.5 L + health insurance ₹25,000', 'mark', 44, INK), 540, 1050, 1.0, 1.2)
    tt = at(i, 'Over two', -0.3)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c(lk(TO[15 * L]), RED, 120, 3, 41), 540, 1290, sc, 0, a)
    foot(c, [ASSUME, 'Old regime here: ₹50,000 standard deduction +', '80C ₹1.5 lakh + 80D ₹25,000 only.'], 1580, size=22)
    return
    foot(c, [ASSUME, 'Old regime here: 80C ₹1.5 lakh + 80D ₹25,000 only.'], 1600, size=22)


def s2(c, t):
    i = 1
    head_tag(c, 'AT A ₹10 LAKH SALARY')
    ratecard(c, t, STARTS[i] + 0.05, 520, 'NEW REGIME', '₹0 TAX', GRN2, -1, 66, 86)
    ratecard(c, t, at(i, 'Old regime', -0.3), 780, 'OLD (80C+80D)', '₹' + inr(TO[10 * L]), RED, 1, 62, 80)
    tn = at(i, 'four and a half', -0.3)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NEEDS ₹4.5 L DEDUCTIONS', INK, 70, -3, 33), 540, 1080, sc, 0, a)
    if t > tn + 0.4:
        place(c, text_img('on top of the ₹50,000 standard deduction', 'mark', 46, GREY), 540, 1230, pp(t, tn + 0.4, 0.3, 1.3), -1)
    foot(c, [ASSUME, 'New regime: 87A rebate makes tax zero up to ₹12 lakh taxable income.'], 1600, size=22)


def s3(c, t):
    i = 2
    head_tag(c, 'AT A ₹20 LAKH SALARY', RED)
    vmax = TO[20 * L] * 1.05
    vbar(c, t, at(i, 'new regime', -0.3), 330, TN[20 * L], vmax, GRN2, 'NEW')
    vbar(c, t, at(i, 'Old regime', -0.3), 750, TO[20 * L], vmax, RED, 'OLD (80C+80D)')
    foot(c, [ASSUME, 'Same 80C ₹1.5 lakh + 80D ₹25,000 in the old regime.'], 1600, size=22)


def s4(c, t):
    i = 3
    head_tag(c, 'OLD REGIME WINS ONLY ABOVE')
    place(c, text_img('deductions beyond the ₹50,000 standard deduction', 'mark', 36, GREY), 540, 330, 1.0, 0)
    ratecard(c, t, at(i, 'four and a half', -0.3), 540, '₹10 L SALARY', '₹4.5 L', RED, -1)
    ratecard(c, t, at(i, 'five point', -0.3), 780, '₹15 L SALARY', '₹%.1f L' % (BE[15 * L] / L), RED, 1)
    ratecard(c, t, at(i, 'seven', -0.3), 1020, '₹20 L SALARY', '₹%.1f L' % (BE[20 * L] / L), RED, -1)
    th = at(i, 'Think', -0.3)
    if t > th:
        sc, a = slam(t, th); place(c, stamp_c('HOME LOAN + HRA', INK, 96, -3, 71), 540, 1290, sc, 0, a)
    foot(c, ['Break-even = old regime tax falls to the new regime tax. Our maths.',
             'Max: 80C ₹1.5 L, 80D ₹25k-₹1 L, NPS ₹50k, home loan interest ₹2 L, HRA as per rent.'], 1600, size=20)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('OLD VS NEW REGIME FY 2026-27', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(980, 620), 540, 620, q, 0.6)
    if q > 0.6:
        place(c, text_img('SALARY    NEW    OLD*    OLD WINS ABOVE', 'anton', 44, GREY), 540, 390)
        for k, g in enumerate(SAL):
            y = 480 + k * 100
            place(c, text_img('₹%d L' % (g / L), 'anton', 60, INK), 175, y)
            place(c, text_img(lk(TN[g]) if TN[g] else '₹0', 'anton', 54, GRN2), 400, y)
            place(c, text_img(lk(TO[g]), 'anton', 54, RED), 640, y)
            place(c, text_img('₹%.1f L' % (BE[g] / L), 'anton', 56, BLUE), 880, y)
        place(c, text_img('*old with 80C ₹1.5 L + 80D ₹25k. Tax incl. 4% cess.', 'mark', 32, GREY), 540, 800)
        place(c, text_img('Rule of thumb: few deductions? New regime usually wins.', 'mark', 34, INK), 540, 860)
    tk = at(i, 'Comment', -0.2)
    if t > tk:
        place(c, TEA.label('COMMENT "REGIME" FOR THE SHEET', INK), 540, 1030, pp(t, tk, 0.35, 1.3), 1.5)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND STILL COLLECTING TAX PROOFS', RED, 40, -3, 163), 540, 1240, sc, 0, a)
    foot(c, ['Source: FY 2026-27 slabs, Budget 2026 (Business Today, 1 Feb 2026). Our maths.',
             'Not financial advice. Education only. Check your own numbers.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'Over two', -0.3), at(1, 'four and a half', -0.3), at(3, 'Think', -0.3), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('OLD VS NEW REGIME', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
