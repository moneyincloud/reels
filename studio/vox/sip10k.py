"""₹10,000 a month SIP at an assumed 12% (1%/month, start of month): 5y ₹8.25 L, 10y ₹23.2 L, 15y ₹50.5 L, 20y ₹99.9 L, 25y ₹1.90 Cr on ₹30 L invested; last 5 years add ~₹90 L; ≈₹44 L in today's money at 6% inflation. Female VO, send + SIP sheet ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'sip10k/'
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

# ---- data: SIP maths, our calculation. 12% a year = 1% a month, invested at the start of each month. ----
L = 1e5; CR = 1e7
def fv(years, amt=10000, r=0.01):
    n = years * 12; return amt * ((1 + r) ** n - 1) / r * (1 + r)
YRS = [5, 10, 15, 20, 25]
V = {y: fv(y) for y in YRS}
INV = {y: y * 12 * 10000 for y in YRS}
TODAY = V[25] / 1.06 ** 25
assert round(V[20]) == 9991479 and round(V[25]) == 18976351 and 44e5 < TODAY < 44.5e5


def lk(v):
    if v >= CR: return '₹%.2f CR' % (v / CR)
    return '₹%.1f L' % (v / L) if v < 10 * L or v % L else '₹%d L' % (v / L)


def lks(v):
    return '₹%.2f CR' % (v / CR) if v >= CR else ('₹%.2f L' % (v / L) if v < 10 * L else '₹%.1f L' % (v / L))


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


ASSUME = 'Illustration, not guaranteed: 12% a year (1% a month).'
ASSUME2 = '₹10,000 invested at the start of each month. Our maths.'
WHY12 = 'Why 12%? Nifty 500 TRI 20-year SIP return: 13.19%'
WHY12b = '(to 11 Feb 2026, Business Today). Past, not a promise.'

FILL = {}
def _fill_times():
    if FILL: return FILL
    FILL[5] = at(1, 'Five', -0.2); FILL[10] = at(1, 'Ten years', -0.2); FILL[15] = at(1, 'Fifteen', -0.2)
    FILL[20] = at(2, 'Twenty years', -0.2); FILL[25] = at(2, 'Twenty five', -0.2)
    return FILL


def sip_list(c, t, t_in):
    F = _fill_times()
    place(c, text_img('YEARS      PUT IN       COULD BECOME', 'anton', 42, GREY), 540, 345)
    for k, y in enumerate(YRS):
        yy = 480 + k * 200
        q = pp(t, t_in + 0.06 * k, 0.3, 1.3)
        place(c, card(960, 175), 540, yy, q, (-1) ** k * 0.8)
        if q < 0.6: continue
        place(c, text_img('%d Y' % y, 'anton', 72, INK), 140, yy - 18, 1.0, 0)
        place(c, text_img('₹%d L' % (INV[y] / L), 'anton', 54, GREY), 360, yy - 18, 1.0, 0)
        if t < F[y]:
            place(c, text_img('?', 'anton', 90, RED), 740, yy - 18, 1.0 + 0.06 * math.sin(t * 8 + k), 0)
        else:
            p = eo(prog(t, F[y], 0.7))
            col = GRN2 if y < 25 else RED
            place(c, text_img(lks(V[y] * p), 'anton', 74, col), 740, yy - 22, pp(t, F[y], 0.3, 1.4), 0)
            bw = int(820 * (V[y] / V[25]) * p)
            if bw > 4:
                b = bar(bw, 16, col); c.alpha_composite(b, (130, yy + 52))


def s1(c, t):
    i = 0
    sc, a = slam(t, -0.3); place(c, stamp_c('₹1.9 CRORE', GRN2, 190, -4, 151), 540, 470, sc, 0, a)
    place(c, text_img('from ₹10,000 a month', 'mark', 72, INK), 540, 690, 1.0, -2)
    ty = at(i, 'twenty five', -0.3)
    if t > ty:
        sc, a = slam(t, ty); place(c, stamp_c('IN 25 YEARS', INK, 120, 3, 41), 540, 880, sc, 0, a)
    # coin tower growing
    p = eo(prog(t, 0.2, max(0.5, VO[0] + DURS[0] - 0.4)))
    n = int(2 + 12 * p)
    for k in range(n):
        x = 540 + int(6 * math.sin(k * 1.7))
        place(c, cutout(bar(260, 26, GOLD), border=3, shadow=0.15), x, 1440 - k * 30)
    ta = at(i, 'at an assumed', -0.3)
    if t > ta:
        place(c, label('AT AN ASSUMED 12% A YEAR', RED), 540, 1060, pp(t, ta, 0.35, 1.3), 2)
    foot(c, [ASSUME, ASSUME2], 1600, size=24)


def s2(c, t):
    head_tag(c, '₹10,000 A MONTH SIP')
    sip_list(c, t, STARTS[1])
    foot(c, [ASSUME, ASSUME2], 1620, size=24)


def s3(c, t):
    i = 2
    head_tag(c, '₹10,000 A MONTH SIP')
    sip_list(c, t, -10)
    tp = at(i, 'You put in', -0.3)
    if t > tp:
        sc, a = slam(t, tp); place(c, stamp_c('YOU PUT IN ONLY ₹30 L', INK, 84, -3, 33), 540, 1500, sc, 0, a)
    foot(c, [ASSUME, ASSUME2], 1620, size=24)


def s4(c, t):
    i = 3
    head_tag(c, 'LOOK CLOSER', RED)
    base, H0 = 1030, 560; vmax = (V[25] - V[20]) * 1.08
    for x, v, col, nm, t0 in ((310, V[15], GRN2, 'YEARS 1-15', at(i, 'last five', -0.6)),
                              (770, V[25] - V[20], RED, 'YEARS 21-25', at(i, 'ninety', -0.3))):
        if t < t0: continue
        p = eo(prog(t, t0 + 0.05, 0.8)); h = int(H0 * v * p / vmax)
        place(c, cutout(bar(300, h, col), border=4, shadow=0.25), x, base - h // 2)
        place(c, text_img(('+' if x > 500 else '') + lks(v * p), 'anton', 68, INK), x, base - h - 50, pp(t, t0, 0.35, 1.3), 0)
        place(c, text_img(nm, 'anton', 46, INK), x, base + 50)
    place(c, text_img('value built', 'mark', 34, GREY), 310, base + 100)
    place(c, text_img('added in just 5 years', 'mark', 34, GREY), 770, base + 100)
    tg = at(i, 'twelve percent', -0.3)
    if t > tg:
        sc, a = slam(t, tg); place(c, stamp_c('12% IS NOT GUARANTEED', RED, 76, -3, 71), 540, 1260, sc, 0, a)
    tt = at(i, "today's money", -0.3)
    if t > tt:
        q = pp(t, tt, 0.35, 1.3); place(c, card(980, 170, (255, 236, 120)), 540, 1450, q, 1.0)
        if q > 0.6:
            place(c, text_img("₹1.9 CR IN 25 YRS = ABOUT %s TODAY" % ('₹%d L' % round(TODAY / L)), 'anton', 54, INK), 540, 1430, 1.0, 1.0)
            place(c, text_img('if prices rise 6% a year (assumption)', 'mark', 34, GREY), 540, 1492, 1.0, 1.0)
    foot(c, [WHY12, WHY12b], 1620, size=24)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('₹10,000 A MONTH SIP · 12% ILLUSTRATION', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(980, 640), 540, 640, q, 0.6)
    if q > 0.6:
        place(c, text_img('YEARS     PUT IN     COULD BECOME', 'anton', 44, GREY), 540, 390)
        for k, y in enumerate(YRS):
            yy = 470 + k * 82
            place(c, text_img('%d' % y, 'anton', 58, INK), 210, yy)
            place(c, text_img('₹%d L' % (INV[y] / L), 'anton', 54, GREY), 450, yy)
            place(c, text_img(lks(V[y]), 'anton', 58, GRN2 if y < 25 else RED), 780, yy)
        place(c, text_img("Last 5 yrs add ₹90 L. In today's money: about ₹44 L (6% inflation)", 'mark', 30, INK), 540, 885)
    tk = at(i, 'Comment', -0.2)
    if t > tk:
        place(c, TEA.label('COMMENT "SIP" FOR THE SHEET', INK), 540, 1060, pp(t, tk, 0.35, 1.3), 1.5)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND STARTING "NEXT YEAR"', RED, 54, -3, 163), 540, 1260, sc, 0, a)
    foot(c, [ASSUME, ASSUME2, 'Not financial advice. Education only.'], 1560, size=24)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'twenty five', -0.3), at(2, 'You put in', -0.3), at(3, 'twelve percent', -0.3), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('SIP MATHS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
