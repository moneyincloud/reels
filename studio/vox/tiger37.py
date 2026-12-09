"""Vandalur tiger T-37 escape (Dec 2026) as a panic-vs-plan money lesson: original drawn tiger, verified facts only (collage, female VO)"""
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

SH = ROOT + 'tiger37/'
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
# Facts (Open magazine, 9 Dec 2026): T-37, 12-year-old tiger, escaped Wildlife Rescue Centre, Arignar Anna Zoological Park,
# Vandalur; search in 5th day; Madras HC: capture alive, not kill; officials unsure some videos are genuine. No attacks reported.
TIG = (236, 130, 40)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


@functools.lru_cache(None)
def tiger(s=1.0):
    """Original, simple paper-cut tiger head (not a photo, not any brand/character)."""
    W = int(520 * s); im = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = W / 520
    def e(x0, y0, x1, y1, f, w=6): d.ellipse((x0 * u, y0 * u, x1 * u, y1 * u), fill=f, outline=INK, width=int(w * u))
    e(70, 40, 190, 160, TIG); e(330, 40, 450, 160, TIG); e(100, 70, 160, 130, CREAM, 0); e(360, 70, 420, 130, CREAM, 0)
    e(40, 80, 480, 500, TIG)
    for x0, y0, x1, y1 in [(250, 90, 270, 190), (200, 100, 225, 170), (295, 100, 320, 170), (60, 260, 150, 285), (370, 260, 460, 285), (70, 320, 150, 340), (370, 320, 450, 340)]:
        d.rounded_rectangle((x0 * u, y0 * u, x1 * u, y1 * u), int(8 * u), fill=INK)
    e(150, 300, 370, 470, CREAM)
    e(160, 200, 225, 260, CREAM, 4); e(295, 200, 360, 260, CREAM, 4); e(180, 215, 210, 250, INK, 0); e(315, 215, 345, 250, INK, 0)
    d.polygon([(230 * u, 330 * u), (290 * u, 330 * u), (260 * u, 365 * u)], fill=(200, 90, 110), outline=INK)
    d.line((260 * u, 365 * u, 260 * u, 400 * u), fill=INK, width=int(5 * u)); d.arc((215 * u, 380 * u, 262 * u, 420 * u), 0, 160, fill=INK, width=int(5 * u)); d.arc((258 * u, 380 * u, 305 * u, 420 * u), 20, 180, fill=INK, width=int(5 * u))
    return im


def paws(c, t, t0, n=6):
    for k in range(n):
        tk = t0 + 0.18 * k
        if t < tk: continue
        x = 160 + k * 150; y = 1640 - (k % 2) * 60; a = clamp((t - tk) / 0.2)
        ImageDraw.Draw(c).ellipse((x - 34, y - 26, x + 34, y + 30), fill=(60, 45, 40))
        for j in range(4): ImageDraw.Draw(c).ellipse((x - 44 + j * 26, y - 62, x - 24 + j * 26, y - 36), fill=(60, 45, 40))


def s1(c, t):
    sc, a = slam(t, 0.05); place(c, stamp_c('DAY 5', RED, 170, -6, 201), 540, 330, sc, 0, a)
    place(c, tiger(1.0), 540, 760, pp(t, 0.5, 0.5, 1.15), 4 * math.sin(t * 3))
    tt = at(0, 'T-37', -0.3)
    if t > tt: place(c, label('TIGER T-37 IS STILL OUT', INK), 540, 1100, pp(t, tt), -2)
    tv = at(0, 'Vandalur', -0.3)
    if t > tv: place(c, text_img("escaped Vandalur's wildlife rescue centre", 'type', 34, GREY, 1), 540, 1190, pp(t, tv))
    paws(c, t, at(0, 'still out', 0.0))
    tm = at(0, 'market crash', -0.4)
    if t > tm:
        sc2, a2 = slam(t, tm); place(c, stamp_c('= A MARKET CRASH', NAVY, 84, 4, 203), 540, 1320, sc2, 0, a2)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place_text(c, 'FEAR > FACTS', 'anton', 140, RED, 540, 300, t, 'ff', T0 + 0.05, 'pop')
    tv = at(i, 'Videos', -0.3)
    for k in range(4):
        tk = tv + 0.2 * k
        if t < tk: continue
        x = 220 + (k % 2) * 640 * 0.6 + (k // 2) * 40; y = 560 + (k // 2) * 330; q = pp(t, tk, 0.3, 1.2)
        place(c, card(380, 280, (40, 38, 36)), 300 + (k % 2) * 480, y, q, (-4, 3, 2, -3)[k])
        if q > 0.6:
            place(c, text_img('▶' if False else 'VIDEO', 'anton', 54, CREAM), 300 + (k % 2) * 480, y - 30)
            place(c, text_img('REAL?', 'anton', 64, YEL), 300 + (k % 2) * 480, y + 50)
    to = at(i, 'not even sure', -0.3)
    if t > to: place(c, label("OFFICIALS: NOT ALL VERIFIED", NAVY), 540, 1230, pp(t, to), 2)
    ts = at(i, 'sell at the bottom', -0.4)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('RUMOUR = SELLING AT THE BOTTOM', RED, 60, -4, 207), 540, 1400, sc, 0, a)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place_text(c, 'THE PLAN', 'anton', 140, GRN, 540, 300, t, 'tp', T0 + 0.05, 'pop')
    steps = [('NO PANIC', 'not panic'), ('FOLLOW A PLAN', 'follow a plan'), ('HC: CATCH IT ALIVE, DON\'T KILL', 'catch it alive')]
    for r, (txt, ph) in enumerate(steps):
        tk = at(i, ph, -0.3)
        if t < tk: continue
        y = 520 + r * 180; q = pp(t, tk, 0.35, 1.25); place(c, card(900, 140), 540, y, q, (-1, 1, -0.6)[r])
        if q > 0.6: place(c, text_img(txt, 'anton', 60, NAVY if r < 2 else RED), 540, y)
    ts = at(i, 'never kill', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c("DON'T KILL YOUR SIP", GRN, 104, -4, 211), 540, 1120, sc, 0, a)
    tm = at(i, 'markets fall', -0.3)
    if t > tm:
        d = ImageDraw.Draw(c); q = eo(prog(t, tm, 0.8))
        pts = [(140, 1320), (300, 1400), (420, 1480), (560, 1430), (720, 1350), (900, 1260)]
        marker_line(c, pts, q, GRN, 12, head=True, head_size=40)
        place(c, text_img('SIP KEEPS BUYING', 'type', 32, INK, 1), 540, 1560, pp(t, tm + 0.4))


def s4(c, t):
    i = 3; T0 = STARTS[i]
    tm = at(i, 'six months', -0.3)
    if t > tm:
        sc, a = slam(t, tm); place(c, stamp_c('6 MONTHS OF EXPENSES', GRN, 96, -4, 213), 540, 380, sc, 0, a)
    place(c, text_img('kept aside = your safe enclosure', 'mark', 58, INK), 540, 560, pp(t, tm + 0.6))
    tf = at(i, 'check the facts', -0.3)
    if t > tf:
        q = pp(t, tf, 0.35, 1.2); place(c, card(860, 260, (255, 250, 236)), 540, 900, q, 1)
        if q > 0.6:
            place(c, text_img('CHECK FACTS', 'anton', 90, NAVY), 540, 860); place(c, text_img('before you act', 'mark', 56, RED), 540, 960)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, tiger(0.6), 540, 430, pp(t, T0 + 0.05, 0.4, 1.1))
    ts = at(i, 'Stay safe', -0.3)
    if t > ts: place(c, label('STAY SAFE, CHENNAI', GRN), 540, 720, pp(t, ts), -2)
    to = at(i, 'official advice', -0.3)
    if t > to: place(c, text_img('follow forest department & police advice', 'type', 32, INK, 1), 540, 810, pp(t, to))
    tf = at(i, 'Send this', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('SEND TO THE FRIEND WHO PANICS', RED, 64, 3, 217), 540, 1000, sc, 0, a)
    for k, ln in enumerate(['Facts as reported on 9 Dec 2026 (Open magazine); the search is ongoing.', 'Illustration only. Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1620 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.05, at(0, 'market crash', -0.4), at(1, 'sell at the bottom', -0.4), at(2, 'never kill', -0.3), at(3, 'six months', -0.3),
            at(4, 'Send this', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('TIGER T-37 LESSON', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
