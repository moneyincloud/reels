"""GTA 6 money lesson: ₹1 crore without a heist (SIP maths + protect your crew), original visuals only, no game art (collage, male VO)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, typed, drop, warn_icon, receipt
from fridge import follow_btn
import saveshare as SS
import suzlon as SZ
import tea as TEA

SH = ROOT + 'gta6/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
B = STARTS[1:]
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30)
SOFT = (252, 250, 244)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def src(c, t, txt, t0, y=1720, col=GREY):
    if t > t0: place_text(c, txt, 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)


def bars(c, t, rows, base, maxh, vmax, x0=200, gap=230, w=150, unit='₹', suffix=' CR', neg_base=None):
    d = ImageDraw.Draw(c)
    for k, (lab, v, col, tk) in enumerate(rows):
        if t < tk: continue
        x = x0 + k * gap; q = eo(prog(t, tk, 0.8)); hg = int(abs(v) / vmax * maxh * q)
        if v >= 0:
            d.rounded_rectangle((x - w / 2, base - hg, x + w / 2, base), 12, fill=col, outline=INK, width=5)
            place(c, text_img(f'{unit}{int(v * q):,}{suffix}', 'anton', 46, INK), x, base - hg - 34)
        else:
            d.rounded_rectangle((x - w / 2, base, x + w / 2, base + hg), 12, fill=col, outline=INK, width=5)
            place(c, text_img(f'-{unit}{int(-v * q):,}{suffix}', 'anton', 46, RED), x, base + hg + 34)
        place(c, text_img(lab, 'osw5', 34, GREY), x, base + (40 if v >= 0 else -30))
    d.line((80, base, 1000, base), fill=INK, width=5)


# ---------------- scenes ----------------
# No game art, logos, characters' likenesses or trailer lines: original collage only. Game facts: launched 19 Nov 2026 (PS5/Xbox).
NEON = (255, 70, 160); SKY = (40, 180, 220)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def skyline(c, t, y0=1500, a=1.0):
    d = ImageDraw.Draw(c); import random; r = random.Random(7)
    x = 0
    while x < 1080:
        w = r.randint(60, 130); h = r.randint(140, 420); col = (30 + r.randint(0, 20), 26, 60 + r.randint(0, 30))
        d.rectangle((x, y0 - h, x + w, y0), fill=col, outline=INK, width=3)
        for wy in range(y0 - h + 20, y0 - 20, 36):
            for wx in range(x + 12, x + w - 12, 26):
                if r.random() < 0.45: d.rectangle((wx, wy, wx + 10, wy + 14), fill=YEL if r.random() < 0.7 else NEON)
        x += w + 6
    for k in range(5):   # palm silhouettes
        px = 80 + k * 230; d.line((px, y0, px + 14, y0 - 230), fill=INK, width=12)
        for ang in (-60, -25, 15, 50):
            import math as m
            d.line((px + 14, y0 - 230, px + 14 + 110 * m.cos(m.radians(ang + 180 if ang < 0 else ang)), y0 - 230 - 60 * m.sin(m.radians(abs(ang)))), fill=INK, width=9)


def s1(c, t):
    d = ImageDraw.Draw(c); d.rectangle((0, 0, 1080, 1920), fill=(26, 18, 46))
    skyline(c, t)
    sc, a = slam(t, 0.05); place(c, stamp_c('₹1 CRORE', GRN, 170, -5, 181), 540, 470, sc, 0, a)
    for k, (w, ph) in enumerate([('NO HEIST', 'No heist'), ('NO COPS', 'No cops'), ('NO GETAWAY CAR', 'getaway')]):
        tk = at(0, ph, -0.25)
        if t > tk:
            sc2, a2 = slam(t, tk); place(c, stamp_c(w, RED, 74, (-4, 3, -2)[k], 183 + k), 540, 720 + k * 160, sc2, 0, a2)
    tj = at(0, 'ten thousand', -0.3)
    if t > tj: place(c, label('JUST ₹10,000 A MONTH', GRN), 540, 1230, pp(t, tj), 2)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    d = ImageDraw.Draw(c); d.rectangle((0, 0, 1080, 1920), fill=(26, 18, 46)); skyline(c, t, 1700)
    place_text(c, 'GTA 6', 'anton', 190, NEON, 540, 330, t, 'g6', T0 + 0.05, 'pop')
    place(c, text_img('launched 19 Nov 2026', 'type', 34, CREAM, 2), 540, 470, pp(t, T0 + 0.3))
    tj = at(i, 'Jason', -0.3)
    if t > tj:
        q = pp(t, tj, 0.4, 1.2); place(c, card(860, 220, (40, 34, 70)), 540, 680, q, -1.5)
        if q > 0.6:
            place(c, text_img('2 CRIMINALS', 'anton', 80, CREAM), 540, 640); place(c, text_img('chasing ONE big score', 'mark', 54, YEL), 540, 730)
    tn = at(i, 'No spoilers', -0.3)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NO SPOILERS', SKY, 90, 4, 191), 540, 950, sc, 0, a)
    tl = at(i, 'real money lesson', -0.3)
    if t > tl: place(c, label('BUT A REAL MONEY LESSON', GRN), 540, 1130, pp(t, tl), -2)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    tf = at(i, 'Fast money', -0.2)
    q = pp(t, tf, 0.35, 1.2); place(c, card(470, 300, (40, 34, 70)), 290, 380, q, -2)
    if q > 0.6:
        place(c, text_img('FAST MONEY', 'anton', 64, NEON), 290, 330); place(c, text_img('= FAST RISK', 'anton', 64, RED), 290, 420)
    tb = at(i, 'boring', -0.3)
    if t > tb:
        q2 = pp(t, tb, 0.35, 1.2); place(c, card(470, 300), 790, 380, q2, 2)
        if q2 > 0.6:
            place(c, text_img('REAL WEALTH', 'anton', 64, GRN), 790, 330); place(c, text_img('= BORING', 'anton', 64, INK), 790, 420)
    tt = at(i, 'Ten thousand', -0.3)
    if t > tt:
        place(c, text_img('₹10K / MONTH · 12% · 21 YEARS', 'anton', 60, INK), 540, 620, pp(t, tt, 0.3, 1.2))
        for k in range(21):
            if t < tt + 0.5 + 0.07 * k: continue
            r = 1.12 ** (1 / 12) - 1; fv = ((1 + r) ** (12 * (k + 1)) - 1) / ((1 + r) ** 252 - 1)
            h = 16 + 460 * fv; x = 100 + k * 42
            ImageDraw.Draw(c).rectangle((x, 1240 - h, x + 32, 1240), fill=GRN, outline=INK, width=2)
    tc = at(i, 'one crore', -0.3)
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('ABOUT ₹1.04 CRORE', GRN, 100, -4, 193), 540, 1380, sc, 0, a)
    tp = at(i, 'You put in', -0.3)
    if t > tp: place(c, label('YOU PUT IN ONLY ₹25.2 LAKH', NAVY), 540, 1540, pp(t, tp), 2)
    src(c, t, '12% is an illustration, not a promise', tc + 0.4, 1650)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'PROTECT YOUR CREW', 'anton', 104, INK, 540, 300, t, 'pc', T0 + 0.05, 'pop')
    rows = [('TERM PLAN', 'for your family', 'term plan', NAVY), ('HEALTH COVER', 'for everyone', 'Health', TEAL), ('6 MONTHS SAVED', 'emergency fund', 'Six months', GRN)]
    for r, (a_, b_, ph, col) in enumerate(rows):
        tk = at(i, ph, -0.3)
        if t < tk: continue
        y = 560 + r * 260; q = pp(t, tk, 0.35, 1.25)
        place(c, card(900, 210), 540, y, q, (-1, 1, -0.6)[r])
        if q > 0.6:
            ImageDraw.Draw(c).ellipse((110, y - 45, 200, y + 45), fill=col, outline=INK, width=4)
            place(c, text_img('✓' if False else str(r + 1), 'anton', 60, CREAM), 155, y)
            c.alpha_composite(text_img(a_, 'anton', 72, col), (240, int(y - 70))); c.alpha_composite(text_img(b_, 'type', 36, GREY, 1), (244, int(y + 18)))


def s5(c, t):
    i = 4; T0 = STARTS[i]
    d = ImageDraw.Draw(c); d.rectangle((0, 0, 1080, 1920), fill=(26, 18, 46)); skyline(c, t, 1900)
    place_text(c, 'HAPPY OR SAD ENDING?', 'anton', 96, YEL, 540, 330, t, 'hs', T0 + 0.05, 'pop')
    tg = at(i, 'In a game', -0.3)
    if t > tg:
        q = pp(t, tg, 0.35, 1.2); place(c, card(860, 150, (40, 34, 70)), 540, 560, q, -1)
        if q > 0.6: place(c, text_img('GAME: THE WRITERS DECIDE', 'anton', 64, CREAM), 540, 560)
    tr = at(i, 'real life', -0.3)
    if t > tr:
        sc, a = slam(t, tr + 0.4); place(c, stamp_c('REAL LIFE: YOU DECIDE', GRN, 88, -4, 197), 540, 760, sc, 0, a)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO YOUR GAMING FRIEND', NEON, 70, 3, 199), 540, 980, sc, 0, a)
    for k, ln in enumerate(['GTA 6 is a game by Rockstar Games; this reel is not affiliated with it.', 'SIP at 12% is an illustration, not a promise. Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, (200, 190, 175), 540, 1150 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = {0, 1, 4}


def slam_times():
    return [0.05, at(0, 'No heist', -0.25), at(0, 'No cops', -0.25), at(0, 'getaway', -0.25), at(1, 'No spoilers', -0.3),
            at(2, 'one crore', -0.3), at(4, 'real life', 0.1), at(4, 'Send this', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('GTA 6 MONEY LESSON', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(GOLD, INK), (YEL, INK), (RED, YEL), (GRN, CREAM), (YEL, RED), (INK, YEL), (RED, YEL), (YEL, INK)]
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
    z = 1.0 + 0.04 * clamp((t - st) / (en - st))
    sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < 0.35:
            k = math.exp(-(t - ts) * 14) * 9
            sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    cw, ch = W / z, H / z
    cx, cy = W / 2 + sx, H * 0.47 + sy
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
