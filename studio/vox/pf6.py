"""6 things nobody told you about your PF: ₹7 lakh EDLI hook, 6-row checklist fills in (dense replay), send + comment PF (collage, male VO)"""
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

SH = ROOT + 'pf6/'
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


# big stat, line 1, line 2, scene index, phrase that triggers it
ROWS = [('₹7 LAKH', 'free life cover (EDLI)', 'employer pays · min ₹2.5 lakh', 0, 'Up to'),
        ('8.25%', 'PF interest, FY 2025-26', 'ratified June 2026', 1, 'eight point'),
        ('8.33%', "of boss's 12% goes to pension", 'EPS, wage-capped · not your PF', 2, 'part of'),
        ('10 YRS', 'service for EPS pension', 'less? you get a withdrawal instead', 3, 'that pension'),
        ('₹2.5 LAKH', 'your yearly share above this:', 'its interest is taxed', 4, 'interest on'),
        ('5 YRS', 'withdraw before = taxable', '10% TDS from ₹50,000', 5, 'withdraw before')]
COLS = [RED, TEAL, BLUE, PURP, ORG, GRN]


def t_of(k):
    return 0.0 if k == 0 else at(ROWS[k][3], ROWS[k][4], -0.25)


def counter(c, t, n, x=930, y=210):
    im = card(170, 110, (255, 236, 120)).copy()
    tx = text_img(f'{n}/6', 'anton', 72, INK); im.alpha_composite(tx, (85 - tx.size[0] // 2, 14))
    place(c, im, x, y, 1.0, 3 + 1.5 * math.sin(t * 2.2))


def board(c, t, top=280, bot=1640, done=False):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((70, top, 760, top + 100), 22, fill=MANILA_D, outline=INK, width=6)
    c.alpha_composite(text_img('YOUR PF: 6 THINGS', 'anton', 50, INK), (100, top + 14))
    d.rounded_rectangle((60, top + 74, 1020, bot), 26, fill=MANILA, outline=INK, width=6)
    d.rounded_rectangle((86, top + 100, 994, bot - 26), 18, fill=(253, 251, 246), outline=INK, width=4)
    n = len(ROWS); y0 = top + 205; step = (bot - 120 - y0) / (n - 1)
    for k, (big, l1, l2, sc, ph) in enumerate(ROWS):
        y = y0 + k * step; tk = t_of(k)
        on = done or t >= tk
        q = 1.0 if done else eo(prog(t, tk, 0.5))
        d.rounded_rectangle((110, y - 70, 210, y + 70), 16, fill=COLS[k] if on else (220, 212, 198), outline=INK, width=4)
        place(c, text_img(str(k + 1), 'anton', 84, CREAM if on else (180, 172, 160)), 160, y)
        if not on:
            d.line((240, y, 960, y), fill=(220, 212, 198), width=3); continue
        bi = text_img(big, 'anton', 72, COLS[k])
        place(c, bi, 240 + bi.size[0] / 2, y - 18, 0.6 + 0.4 * eback(prog(t, tk, 0.4), 2.0) if not done else 1.0, 0, clamp(q * 2))
        if q > 0.4:
            x2 = 240 + bi.size[0] + 22
            fs = 34 if x2 < 600 else 30
            c.alpha_composite(text_img(l1, 'osw5', fs, INK), (int(x2), int(y - 52)))
            c.alpha_composite(text_img(l2, 'type', 26, GREY, 1), (int(x2), int(y - 4)))
        if k < n - 1: d.line((240, y + step / 2, 970, y + step / 2), fill=(225, 218, 205), width=2)
        # current row highlight
        if not done and k == current_row(t) and k > 0:
            a = 0.5 + 0.5 * math.sin(t * 6)
            d.rounded_rectangle((98, y - 84, 1002, y + 84), 20, outline=(230, 60, 50), width=int(4 + 3 * a))


def current_row(t):
    k = 0
    for i in range(len(ROWS)):
        if t >= t_of(i): k = i
    return k


def shield(c, x, y, s, rot=0):
    w, h = int(300 * s), int(340 * s)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(10, 10), (w + 10, 10), (w + 10, int(h * 0.55)), (w // 2 + 10, h + 10), (10, int(h * 0.55))]
    d.polygon(pts, fill=TEAL, outline=INK); d.line(pts + [pts[0]], fill=INK, width=8)
    tx = text_img('EDLI', 'anton', int(90 * s), CREAM); im.alpha_composite(tx, ((w + 20 - tx.size[0]) // 2, int(h * 0.22)))
    hx, hy = (w + 20) // 2, int(h * 0.68)
    r = int(26 * s); d.ellipse((hx - 2 * r, hy - r, hx, hy + r), fill=RED); d.ellipse((hx, hy - r, hx + 2 * r, hy + r), fill=RED)
    d.polygon([(hx - 2 * r + 2, hy + 6), (hx + 2 * r - 2, hy + 6), (hx, hy + int(2.4 * r))], fill=RED)
    place(c, im, x, y, 1.0, rot)


def s1(c, t):
    i = 0
    place(c, label('UP TO', INK), 540, 205, 1.0, -2)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹7 LAKH', RED, 200, -4, 171), 540, 410, sc, 0, a)
    place(c, text_img('FREE LIFE COVER', 'anton', 96, INK), 540, 610)
    place_text(c, 'hiding in your PF', 'mark', 66, RED, 540, 730, t, 'hid', 0.0, 'slide', rot=-2)
    shield(c, 300, 1080 + 10 * math.sin(t * 2), 0.95, -5 + 3 * math.sin(t * 1.5))
    tp = at(i, 'Free life', -0.1)
    if t > tp:
        q = pp(t, tp, 0.4); place(c, card(430, 300, (255, 236, 120)), 770, 1060, q, 4)
        if q > 0.6:
            for k, ln in enumerate(['EMPLOYER PAYS', 'NO PREMIUM', 'MIN ₹2.5 LAKH']):
                place(c, text_img(ln, 'anton', 50, INK), 770, 975 + k * 85)
    tn = at(i, 'Nobody', -0.2)
    if t > tn:
        sc2, a2 = slam(t, tn); place(c, stamp_c('NOBODY TOLD YOU', INK, 70, 3, 157), 540, 1390, sc2, 0, a2)
    to = at(i, "That's one", -0.2)
    if t > to:
        counter(c, t, 1, 540, 1560)
    place(c, text_img('EDLI: paid to nominee if a member dies in service. Business Today, Jun 2026.', 'type', 23, GREY, 1), 540, 1700)


def s_board(c, t):
    board(c, t)
    counter(c, t, current_row(t) + 1)
    place(c, text_img('Sources on the last card.', 'type', 22, GREY, 1), 540, 1700)


def s6(c, t):
    board(c, t)
    counter(c, t, 6)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    sub = Image.new('RGBA', (W, H), (0, 0, 0, 0)); board(sub, t, done=True)
    sub = sub.crop((40, 260, 1040, 1660)).resize((680, 952), Image.LANCZOS)
    place(c, sub, 540, 160 + 476 + 10, pp(t, T0 + 0.05, 0.4, 1.3), -1.5)
    th = at(i, 'How many', -0.2)
    if t > th: place_text(c, 'how many did you know?', 'mark', 52, RED, 540, 1190, t, 'hm', th, 'slide', rot=-2)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WITH A FIRST PAYSLIP', RED, 42, -3, 163), 540, 1305, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 140, (255, 236, 120)), 540, 1460, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "PF" FOR THE CHECKLIST', 'anton', 56, INK), 540, 1460)
    for k, ln in enumerate(['EDLI: Business Today, 5 Jun 2026. 8.25%: Tribune, 18 Jun 2026.',
                            'Tax on interest: ClearTax. TDS: Business Today, 10 Jun 2026.',
                            'EPS: EPFO rules. Rules can change.',
                            'Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1585 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s_board, s_board, s_board, s_board, s6, s7]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'Nobody', -0.2), at(6, 'Send this', -0.2)] + [t_of(k) for k in range(1, len(ROWS))]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('PF FACTS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
    cx, cy = W / 2 + sx, max(H * 0.47 + sy, ch / 2)
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
