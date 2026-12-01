"""₹1 lakh salary split, 40-second cut: number-first hook, stacked split bar, send + comment SPLIT (collage, male VO)"""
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

SH = ROOT + 'split40/'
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
PURP = (120, 70, 170); PINK = (230, 120, 160)
@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


# label, amount, colour, scene, phrase
S = [('SIP', 20000, GRN, 1, 'Twenty thousand'), ('EMERGENCY FUND', 5000, TEAL, 1, 'Five thousand'), ('INSURANCE', 4000, PURP, 2, 'Four thousand'),
     ('RENT / EMI', 30000, BLUE, 2, 'Thirty thousand'), ('BILLS & GROCERIES', 15000, ORG, 2, 'Fifteen thousand'), ('TRANSPORT', 6000, NAVY, 3, 'Six for'),
     ('KIDS', 8000, GOLD, 3, 'Eight for'), ('PARENTS', 5000, RED, 3, 'Five for'), ('FUN, GUILT-FREE', 7000, PINK, 3, 'seven thousand')]


def t_of(k):
    return at(S[k][3], S[k][4], -0.25)


def splitbar(c, t, top=300, bot=1560, x0=90, w=170):
    """Stacked ₹1 lakh column on the left; each slice drops in on its phrase, label on the right."""
    d = ImageDraw.Draw(c); H = bot - top
    d.rounded_rectangle((x0 - 8, top - 8, x0 + w + 8, bot + 8), 18, fill=(253, 251, 246), outline=INK, width=6)
    y = top; ly = []; prev = -1e9
    for nm, amt, *_ in S:   # label centres, pushed apart so thin slices don't collide
        mid = y + H * amt / 100000 / 2; mid = max(mid, prev + 64); ly.append(mid); prev = mid; y += H * amt / 100000
    y = top
    for k, (nm, amt, col, sc, ph) in enumerate(S):
        h = H * amt / 100000; tk = t_of(k)
        if t >= tk:
            q = eo(prog(t, tk, 0.35)); yy = y - 300 * (1 - q)
            d.rectangle((x0, yy, x0 + w, yy + h), fill=col, outline=INK, width=3)
            if q > 0.7:
                lab = text_img(nm, 'anton', 50, col); c.alpha_composite(lab, (x0 + w + 40, int(ly[k] - lab.size[1] / 2)))
                v = text_img(f'₹{amt // 1000}K', 'anton', 54, INK); c.alpha_composite(v, (990 - v.size[0], int(ly[k] - v.size[1] / 2)))
        y += h
    place(c, text_img('₹1 LAKH', 'anton', 44, INK), x0 + w / 2, top - 46)


def s1(c, t):
    i = 0
    sc, a = slam(t, 0.05); place(c, stamp_c('₹1.84 CRORE', GRN, 150, -5, 151), 540, 560, sc, 0, a)
    tw = at(i, 'one lakh', -0.3)
    if t > tw: place_text(c, 'from a ₹1 lakh salary', 'mark', 72, INK, 540, 820, t, 'fs', tw, 'slide', rot=-2)
    tl = at(i, 'split it', -0.3)
    if t > tl: place(c, label('IF YOU SPLIT IT LIKE THIS', RED), 540, 1000, pp(t, tl), 2)
    for k in range(10):   # notes fanning out
        tk = 0.4 + 0.12 * k
        if t < tk: continue
        q = eo(prog(t, tk, 0.5)); ang = math.radians(-60 + 13.3 * k)
        x = 540 + 330 * q * math.sin(ang); y = 1400 - 200 * q * math.cos(ang)
        place(c, card(150, 80, (220, 240, 220)), x, y, 1, -60 + 13.3 * k)


def s_split(c, t):
    splitbar(c, t)
    tp = at(1, 'pay yourself', -0.3)
    if STARTS[1] <= t < STARTS[2] + 0.5 and t > tp:
        place(c, label('DAY 1: PAY YOURSELF FIRST', RED), 600, 220, pp(t, tp), -1.5)


def s4(c, t):
    s_split(c, t)
    tf = at(3, 'guilt free', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('GUILT-FREE', PINK, 70, 8, 157), 760, 1680, sc, 0, a)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('THE ₹20K SIP', GRN), 540, 250, pp(t, T0 + 0.05))
    tg = at(i, 'becomes', -0.3)
    q = eo(prog(t, tg, 1.4)) if t > tg else 0
    v = 0.0 + 1.84 * q
    place(c, text_img(f'₹{v:.2f} CR', 'anton', 190, GRN), 540, 470)
    place(c, text_img('in 20 years at 12% (illustration) · you put in ₹48 lakh', 'type', 30, GREY, 1), 540, 610)
    for k in range(20):
        if t < tg + 0.07 * k: continue
        h = 20 + 380 * ((1.01) ** (12 * (k + 1)) - 1) / ((1.01) ** 240 - 1)
        x = 130 + k * 42; ImageDraw.Draw(c).rectangle((x, 1100 - h, x + 30, 1100), fill=GRN, outline=INK, width=2)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO SOMEONE WHO GOT A RAISE', RED, 60, -4, 163), 540, 1230, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(860, 150, (255, 236, 120)), 540, 1420, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "SPLIT" FOR THE SHEET', 'anton', 58, INK), 540, 1420)
    for k, ln in enumerate(['Sample split for ₹1 lakh take-home. Adjust for your city and family.', '12% is an illustration, not a promise. Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1620 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s_split, s_split, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.05, at(3, 'guilt free', -0.2), at(4, 'Send this', -0.2)] + [t_of(k) for k in range(9)] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('₹1 LAKH SPLIT', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
