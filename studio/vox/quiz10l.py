"""Quiz: ₹10 lakh today vs ₹1 lakh a year for 15 years. At 8%: lump sum ≈ ₹31.7 L vs yearly ≈ ₹27.2 L (FV); break-even ≈ 5.6%. Female VO, comment QUIZ"""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'quiz10l/'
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
import saveshare as SS
# ---- data (our calculation; yearly money paid at the END of each year, 15 years) ----
# 8% used as the illustration rate: RBI Floating Rate Savings Bond 8.05% (Jul-Dec 2026, NSC 7.7% + 0.35%; Angel One 2 Jul 2026).
# Post office savings account 4% (small savings rates Oct-Dec 2026, Business Today 30 Sep 2026).
N = 15
fvA = lambda r: 10 * (1 + r) ** N               # ₹ lakh
fvB = lambda r: ((1 + r) ** N - 1) / r          # ₹ lakh
A8, B8, A4, B4 = fvA(.08), fvB(.08), fvA(.04), fvB(.04)   # 31.72, 27.15, 18.01, 20.02
PVB = (1 - 1.08 ** -N) / .08                    # 8.56
BE = 5.56                                       # break-even rate, %


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


def hbar(c, t, t0, y, v, vmax, col, txt, name, x0=110, W0=860, v0=None):
    """bar grows (from v0 if given) to v; label counts up"""
    if t < t0: return
    place(c, text_img(name, 'anton', 52, INK), 540, y - 90, pp(t, t0, 0.35, 1.3), -1)
    p = eo(prog(t, t0 + 0.05, 0.9)); vv = (v0 or 0) + (v - (v0 or 0)) * p
    w = int(W0 * vv / vmax)
    place(c, cutout(bar(w, 100, col), border=4, shadow=0.25), x0 + w // 2, y + 10)
    s = txt.format(vv)
    tx = text_img(s, 'anton', 62, CREAM if w > 480 else INK)
    place(c, tx, x0 + w // 2 if w > 480 else x0 + w + 30 + tx.size[0] // 2, y + 12)


def option(c, t, t0, y, letter, big, small, col, rot):
    if t < t0: return
    q = pp(t, t0, 0.35, 1.3); place(c, card(900, 290), 540, y, q, rot)
    if q > 0.6:
        place(c, text_img(letter, 'anton', 60, CREAM if False else col), 150, y - 85, 1.0, rot)
        place(c, text_img(big, 'anton', 112, col), 560, y - 25, 1.0, rot)
        place(c, text_img(small, 'mark', 46, INK), 560, y + 85, 1.0, rot)


def s1(c, t):
    i = 0
    head_tag(c, 'QUIZ: WHICH WOULD YOU TAKE?', RED)
    option(c, t, -0.2, 460, 'A', '₹10 LAKH', 'today, all at once', GRN2, -1.5)
    place(c, text_img('OR', 'anton', 84, RED), 540, 680, 1.0, -2)
    option(c, t, -0.2, 900, 'B', '₹1 LAKH A YEAR', 'for 15 years', BLUE, 1.5)
    tf = at(i, 'Fifteen lakh', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('= ₹15 LAKH IN TOTAL', PINK, 64, 3, 57), 680, 1110, sc, 0, a)
    SS.countdown_ring(c, t, at(i, 'Three', -0.1), 3, 540, 1380, 110)
    foot(c, ['Quiz answer uses 8% a year (illustration, not guaranteed).',
             'Yearly money paid at the end of each year. Our calculation.'], 1600)


def s2(c, t):
    i = 1
    head_tag(c, 'OPTION A: ₹10 LAKH TODAY')
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3); place(c, card(780, 170, (255, 236, 120)), 540, 400, q, -1.5)
    if q > 0.6:
        place(c, text_img('INVEST IT ALL NOW', 'anton', 76, INK), 540, 380, 1.0, -1.5)
        place(c, text_img('and leave it for 15 years', 'type', 30, GREY, 1), 540, 452, 1.0, -1.5)
    hbar(c, t, at(i, 'ten lakh', -0.2), 720, 10, A8, GOLD, '₹{:.0f} LAKH', 'YOU START WITH')
    tg = at(i, 'thirty one', -0.6)
    hbar(c, t, tg, 1040, A8, A8, GRN2, '₹{:.1f} LAKH', 'AFTER 15 YEARS', v0=10)
    tf = at(i, 'eight percent', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('8% A YEAR', BLUE, 76, -4, 41), 760, 1290, sc, 0, a)
    foot(c, ['8%: about the RBI Floating Rate Savings Bond rate (8.05%, Jul-Dec 2026).',
             'Illustration, not guaranteed. Our calculation.'], 1600)


def s3(c, t):
    i = 2
    head_tag(c, 'OPTION B: ₹1 LAKH x 15 YEARS')
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3); place(c, card(820, 170, (255, 236, 120)), 540, 400, q, -1.5)
    if q > 0.6:
        place(c, text_img('INVEST EACH ₹1 LAKH', 'anton', 76, INK), 540, 380, 1.0, -1.5)
        place(c, text_img('as it arrives, at the same 8%', 'type', 30, GREY, 1), 540, 452, 1.0, -1.5)
    hbar(c, t, at(i, 'Invest each', 0.3), 720, 15, A8, GOLD, '₹{:.0f} LAKH', 'YOU PUT IN (₹1 LAKH x 15)')
    hbar(c, t, at(i, 'twenty seven', -0.6), 1040, B8, A8, BLUE, '₹{:.1f} LAKH', 'AFTER 15 YEARS')
    tw = at(i, 'So ten lakh', -0.2)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('A WINS: ₹31.7 L vs ₹27.2 L', GRN2, 66, 3, 77), 540, 1300, sc, 0, a)
    foot(c, ["In today's money, B's ₹15 lakh is worth about ₹8.6 lakh at 8%.",
             'Illustration, not guaranteed. Our calculation.'], 1600)


def s4(c, t):
    i = 3
    head_tag(c, 'THE TWIST', RED)
    t0 = STARTS[i] + 0.05
    sc, a = slam(t, t0); place(c, stamp_c('BREAK-EVEN: ABOUT 5.6% A YEAR', RED, 72, -3, 33), 540, 400, sc, 0, a)
    rows = [('IF YOU EARN', 'A: TODAY', 'B: YEARLY', INK, at(i, 'below', -0.1)),
            ('8% a year', '₹31.7 L', '₹27.2 L', GRN2, at(i, 'below', 0.2)),
            ('4% a year', '₹18.0 L', '₹20.0 L', BLUE, at(i, 'four percent', -0.2))]
    for k, (r0, r1, r2, col, tk) in enumerate(rows):
        if t < tk: continue
        y = 640 + k * 170; q = pp(t, tk, 0.3, 1.3)
        place(c, card(960, 140, (253, 251, 246) if k else (255, 236, 120)), 540, y, q, 0)
        if q > 0.6:
            f = 'osw5' if k == 0 else 'anton'; s = 40 if k == 0 else 56
            place(c, text_img(r0, f, s, INK), 230, y); place(c, text_img(r1, f, s, GRN2 if k == 1 else INK), 560, y)
            place(c, text_img(r2, f, s, BLUE if k == 2 else INK), 850, y)
    tw = at(i, 'yearly money wins', -0.3)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('LOW RATE? B WINS', BLUE, 80, 3, 91), 540, 1250, sc, 0, a)
    foot(c, ['Value after 15 years. 4%: post office savings account rate',
             '(Oct-Dec 2026). Our calculation, not guaranteed.'], 1600)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('₹10 LAKH NOW vs ₹1 LAKH x 15', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 520), 540, 560, q, 0.6)
    if q > 0.6:
        place(c, text_img('AFTER 15 YEARS', 'anton', 60, INK), 540, 390)
        place(c, text_img('AT 8%: A ₹31.7 L  |  B ₹27.2 L', 'anton', 62, GRN2), 540, 500)
        place(c, text_img('AT 4%: A ₹18.0 L  |  B ₹20.0 L', 'anton', 62, BLUE), 540, 600)
        place(c, text_img('Break-even: about 5.6% a year (illustration)', 'mark', 40, GREY), 540, 710)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO PICKS THE BIGGER NUMBER', RED, 44, -3, 163), 540, 970, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(940, 150, (255, 236, 120)), 540, 1190, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "QUIZ" FOR THE SHEET', 'anton', 62, INK), 540, 1190)
    foot(c, ['8%: near RBI FRSB 8.05% (Jul-Dec 2026); 4% post office savings.',
             'Our calculation, not guaranteed. Not financial advice. Education only.'], 1600)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'eight percent', -0.2), at(2, 'So ten lakh', -0.2), STARTS[3] + 0.05, at(3, 'yearly money wins', -0.3), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('MONEY QUIZ', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
