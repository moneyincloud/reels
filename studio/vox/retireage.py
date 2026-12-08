"""Retire at 30/40/50/60: how much you need. ₹13.8 crore hook, 30x rule of thumb + 6% inflation, 4-row board fills in, send + comment RETIRE (collage, male VO)"""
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

SH = ROOT + 'retireage/'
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
PURP = (120, 70, 170); MANILA = (236, 206, 140); MANILA_D = (214, 180, 110)
@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


# age, corpus (crore), monthly spend then, scene, phrase
ROWS = [(30, 2.41, '₹66,900', 2, 'Retire at thirty'),
        (40, 4.31, '₹1.2 lakh', 2, 'At forty'),
        (50, 7.73, '₹2.15 lakh', 2, 'At fifty'),
        (60, 13.83, '₹3.84 lakh', 3, 'At sixty')]
COLS = [TEAL, BLUE, PURP, RED]


def t_of(k):
    return at(ROWS[k][3], ROWS[k][4], -0.25)


def tick(c, x, y, p, col=GRN, s=1.0):
    if p <= 0: return
    pts = [(x - 22 * s, y + 2 * s), (x - 6 * s, y + 20 * s), (x + 26 * s, y - 22 * s)]
    marker_line(c, pts, p, col, int(11 * s))


def board(c, t, top=170, bot=1600, done=False):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((70, top, 820, top + 100), 22, fill=MANILA_D, outline=INK, width=6)
    c.alpha_composite(text_img('RETIRE AT... YOU NEED', 'anton', 46, INK), (100, top + 16))
    d.rounded_rectangle((60, top + 74, 1020, bot), 26, fill=MANILA, outline=INK, width=6)
    d.rounded_rectangle((86, top + 100, 994, bot - 26), 18, fill=(253, 251, 246), outline=INK, width=4)
    c.alpha_composite(text_img('Age 25 today · spends ₹50,000/month · 6% inflation · 30x rule', 'type', 25, GREY, 1), (112, top + 122))
    n = len(ROWS); y0 = top + 330; step = (bot - 170 - y0) / (n - 1)
    for k, (age, cr, mo, sc, ph) in enumerate(ROWS):
        y = y0 + k * step; tk = 0 if done else t_of(k)
        on = done or t >= tk
        q = 1.0 if done else eo(prog(t, tk, 0.7))
        # age tile
        d.rounded_rectangle((112, y - 78, 272, y + 78), 16, fill=(255, 255, 255), outline=INK, width=4)
        d.rectangle((114, y - 76, 270, y - 34), fill=COLS[k] if on else (200, 194, 184))
        place(c, text_img('RETIRE AT', 'anton', 26, CREAM), 192, y - 55)
        place(c, text_img(str(age), 'anton', 80, INK if on else (200, 194, 184)), 192, y + 20)
        if on:
            x0 = 300; wmax = 330; wd = max(8, int(wmax * cr / 13.83 * q))
            d.rounded_rectangle((x0, y - 70, x0 + wd, y - 4), 12, fill=COLS[k], outline=INK, width=4)
            v = text_img(f'₹{cr * q:.1f} CRORE' if q < 1 else f'₹{cr:.1f} CRORE', 'anton', 58, INK)
            vx = x0 + wd + 16 if x0 + wd + 16 + v.size[0] < 980 else x0 + wd - v.size[0] - 16
            col_im = v if x0 + wd + 16 + v.size[0] < 980 else text_img(f'₹{cr:.1f} CRORE', 'anton', 58, CREAM)
            c.alpha_composite(col_im, (int(vx), int(y - 72)))
            if q > 0.5: c.alpha_composite(text_img(f'spends {mo}/month by then', 'type', 28, GREY, 1), (302, int(y + 14)))
        if k < n - 1: d.line((300, y + step / 2, 960, y + step / 2), fill=(220, 212, 198), width=2)
    place(c, text_img('Rule of thumb + illustration, not guaranteed.', 'type', 24, GREY, 1), 540, bot - 70)


def s1(c, t):
    i = 0
    sc, a = slam(t, -0.15); place(c, stamp_c('₹13.8 CRORE', RED, 170, -4, 171), 540, 360, sc, 0, a)
    place(c, text_img('TO RETIRE AT 60', 'anton', 96, INK), 540, 610)
    tf = at(i, "if you're", -0.3)
    if t > tf:
        place_text(c, "if you're 25 today", 'mark', 60, INK, 540, 740, t, 'fy', tf, 'slide', rot=-2)
        place_text(c, "and spend ₹50,000 a month", 'mark', 60, RED, 540, 830, t, 'fy2', tf + 0.6, 'slide', rot=-2)
    # four age tiles drop in, 60 highlighted
    for k, (age, cr, mo, sc_, ph) in enumerate(ROWS):
        tk = -0.9 + 0.14 * k
        if t < tk: continue
        q = eo(prog(t, tk, 0.5)); r = random.Random(k)
        x = 200 + k * 227; y = 1180 + (k % 2) * 60 + r.uniform(-15, 15)
        im = card(200, 230).copy(); ImageDraw.Draw(im).rectangle((5, 5, 194, 60), fill=COLS[k])
        tx = text_img('RETIRE AT', 'anton', 30, CREAM); im.alpha_composite(tx, (100 - tx.size[0] // 2, 14))
        dd = text_img(str(age), 'anton', 110, INK); im.alpha_composite(dd, (100 - dd.size[0] // 2, 68))
        place(c, im, x, y - 200 * (1 - q), 1.15 if k == 3 else 1, r.uniform(-10, 10) + 4 * math.sin(t * 2 + k), clamp(q * 2))
    tq = at(i, 'fifty thousand', 0.2)
    if t > tq:
        sc2, a2 = slam(t, tq); place(c, stamp_c('?', INK, 110, 6, 157), 960, 1440, sc2, 0, a2)
    place(c, text_img('6% inflation, 30x expenses (rule of thumb). Illustration, not guaranteed.', 'type', 23, GREY, 1), 540, 1560)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, label('RULE OF THUMB', RED), 540, 260, pp(t, T0 + 0.05), -2)
    tx = at(i, 'thirty times', -0.2)
    if t > tx:
        sc, a = slam(t, tx); place(c, stamp_c('30×', INK, 220, -3, 171), 300, 520, sc, 0, a)
        q = pp(t, tx + 0.2, 0.4); place(c, card(420, 230, (255, 236, 120)), 730, 520, q, 2)
        if q > 0.6:
            place(c, text_img('YEARLY', 'anton', 66, INK), 730, 470); place(c, text_img('EXPENSES', 'anton', 66, INK), 730, 550)
        place_text(c, 'in the year you stop working', 'mark', 52, INK, 540, 740, t, 'stop', at(i, 'in the year', -0.2), 'slide', rot=-1)
    ti = at(i, 'prices rise', -0.3)
    if t > ti:
        place(c, label('+6% A YEAR', ORG), 540, 900, pp(t, ti), 2)
        # monthly spend climbing bars: today -> 60
        pts = [('TODAY', 0.5, '₹50K'), ('AT 40', 1.198, '₹1.2L'), ('AT 50', 2.146, '₹2.15L'), ('AT 60', 3.843, '₹3.84L')]
        d = ImageDraw.Draw(c); base = 1560
        for k, (lab, v, s, ) in enumerate(pts):
            tk = ti + 0.3 + 0.35 * k
            if t < tk: continue
            qq = eo(prog(t, tk, 0.5)); x = 210 + k * 220; h = int(v / 3.843 * 440 * qq)
            d.rounded_rectangle((x - 75, base - h, x + 75, base), 12, fill=[GREY, BLUE, PURP, RED][k], outline=INK, width=5)
            place(c, text_img(s, 'anton', 50, INK), x, base - h - 36)
            place(c, text_img(lab, 'osw5', 34, GREY), x, base + 36)
        d.line((90, base, 990, base), fill=INK, width=5)
        place(c, text_img('Monthly spend, same lifestyle', 'type', 26, GREY, 1), 540, base + 96)


def s_board(c, t):
    board(c, t)


def s4(c, t):
    board(c, t)
    tl = at(3, 'Same lifestyle', -0.2)
    if t > tl: place_text(c, 'same lifestyle. inflation does the rest.', 'mark', 44, RED, 540, 1665, t, 'inf', tl, 'slide', rot=-2)
    tf = at(3, 'Screenshot', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('SCREENSHOT THIS', GRN, 50, 5, 157), 540, 1770, sc, 0, a)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    sub = Image.new('RGBA', (W, H), (0, 0, 0, 0)); board(sub, t, done=True)
    sub = sub.crop((40, 150, 1040, 1620)).resize((640, 941), Image.LANCZOS)
    place(c, sub, 540, 140 + 490 + 10, pp(t, T0 + 0.05, 0.4, 1.3), -1.5)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO THINKS ₹1 CRORE IS ENOUGH', RED, 40, -3, 163), 540, 1265, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 150, (255, 236, 120)), 540, 1450, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "RETIRE" FOR THE SHEET', 'anton', 58, INK), 540, 1450)
    for k, ln in enumerate(['30x = rule of thumb (freefincal). Retire early? Some use 33-40x.',
                            "6%/yr ~ long-run CPI (Outlook Money). Illustration, not guaranteed.",
                            'Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1600 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s_board, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'thirty times', -0.2), at(3, 'Screenshot', -0.2), at(4, 'Send this', -0.2)] + [t_of(k) for k in range(len(ROWS))]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('RETIREMENT MATHS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
