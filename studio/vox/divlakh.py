"""How much in dividend stocks for ₹1 lakh/month: yield maths, Nifty 50 top payers, catches, tax (collage, female VO)"""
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

SH = ROOT + 'divlakh/'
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
# Trailing 1-yr dividend yields, Trendlyne Nifty 50 top-dividend screener, updated 27 Nov 2026
PAYERS = [('ONGC', 6.84), ('COAL INDIA', 6.81), ('ITC', 4.72), ('INFOSYS', 4.31), ('TCS', 4.24), ('POWER GRID', 2.81)]
PHR = ['ONGC', 'Coal India', 'ITC', 'Infosys', 'TCS', 'Power Grid']


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def coin(c, x, y, r=46, a=1.0):
    im = Image.new('RGBA', (2 * r + 8, 2 * r + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((4, 4, 4 + 2 * r, 4 + 2 * r), fill=YEL, outline=INK, width=5)
    d.ellipse((16, 16, 2 * r - 8, 2 * r - 8), outline=(200, 150, 20), width=3)
    t = text_img('₹', 'anton', int(r * 1.1), INK); im.alpha_composite(t, (r + 4 - t.size[0] // 2, r + 4 - t.size[1] // 2))
    place(c, im, x, y, 1, 0, a)


def s1(c, t):
    i = 0
    place(c, label('DIVIDEND INCOME', NAVY), 540, 250, pp(t, 0.1))
    for k in range(12):   # coins rain into a pile
        t0 = 0.3 + 0.22 * k
        if t < t0: continue
        q = eo(prog(t, t0, 0.5)); x = 300 + (k % 4) * 160; y_end = 900 - (k // 4) * 70
        coin(c, x, -80 + (y_end + 80) * q)
    tl = at(i, 'one lakh', -0.25)
    if t > tl:
        sc, a = slam(t, tl); place(c, stamp_c('₹1 LAKH / MONTH', RED, 120, -5, 31), 540, 600, sc, 0, a)
    tm = at(i, 'real maths', -0.4)
    if t > tm: place_text(c, 'how much must you invest?', 'mark', 64, INK, 540, 1180, t, 'hm', tm, 'slide', rot=-2)
    ts = at(i, 'Save', -0.2)
    if t > ts: SS.save_pulse(c, t, ts, 540, 1380, 'SAVE THIS')


def s2(c, t):
    i = 1; T0 = STARTS[i]
    for k in range(12):
        tk = T0 + 0.2 + 0.11 * k
        if t < tk: continue
        x = 190 + (k % 4) * 233; y = 330 + (k // 4) * 150; q = pp(t, tk, 0.3, 1.3)
        place(c, card(210, 128, (240, 250, 240)), x, y, q, (-2, 1.5, -1, 2)[k % 4])
        if q > 0.6: place(c, text_img('₹1L', 'anton', 64, GRN), x, y)
    ty = at(i, 'twelve lakh', -0.3)
    if t > ty:
        sc, a = slam(t, ty); place(c, stamp_c('= ₹12 LAKH A YEAR', GRN, 100, -4, 37), 540, 830, sc, 0, a)
    tf = at(i, 'Money needed', -0.3)
    if t > tf:
        q = pp(t, tf, 0.4, 1.2); place(c, card(940, 400, (255, 250, 236)), 540, 1240, q, -1)
        if q > 0.6:
            place(c, text_img('MONEY NEEDED', 'anton', 84, INK), 540, 1110)
            d = ImageDraw.Draw(c); d.line((140, 1185, 940, 1185), fill=INK, width=5)
            place(c, text_img('YEARLY INCOME', 'anton', 72, GRN), 540, 1250)
            place(c, text_img('divided by  DIVIDEND YIELD', 'mark', 58, RED), 540, 1350)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place_text(c, 'DIVIDEND YIELD?', 'anton', 110, INK, 540, 280, t, 'dy', T0 + 0.05, 'pop')
    q = pp(t, T0 + 0.4, 0.4, 1.2); place(c, card(900, 420), 540, 640, q, 1)
    if q > 0.6:
        place(c, text_img('DIVIDEND PAID IN 1 YEAR', 'anton', 64, GRN), 540, 530)
        ImageDraw.Draw(c).line((150, 600, 930, 600), fill=INK, width=5)
        place(c, text_img('SHARE PRICE', 'anton', 64, NAVY), 540, 670)
        place(c, text_img('e.g. ₹1.50 / ₹100 = 1.5%', 'type', 40, GREY, 2), 540, 780)
    tn = at(i, 'Nifty', -0.3)
    if t > tn:
        q2 = pp(t, tn, 0.4, 1.2); place(c, card(700, 300, (40, 38, 36)), 540, 1160, q2, -1.5)
        if q2 > 0.6:
            place(c, text_img('NIFTY 50 AVERAGE', 'anton', 58, CREAM), 540, 1080)
            v = 0.1 + 1.4 * eo(prog(t, tn + 0.3, 0.8)) if t < at(i, 'half', 0.2) else 1.5
            place(c, text_img(f'ABOUT {v:.1f}%', 'anton', 120, YEL), 540, 1200)
    src(c, t, 'NSE: Nifty 50 dividend yield 1.45% (4 Nov 2026)', at(i, 'percent', 0), 1400)


def needbar(c, t, tk, y, ylab, val, maxv, col, txt):
    if t < tk: return
    q = eo(prog(t, tk, 0.7)); d = ImageDraw.Draw(c); x0 = 300; w = int(620 * val / maxv * q)
    place(c, text_img(ylab, 'anton', 80, INK), 175, y)
    d.rounded_rectangle((x0, y - 55, x0 + max(w, 12), y + 55), 14, fill=col, outline=INK, width=4)
    if q > 0.85:
        v = text_img(txt, 'anton', 72, CREAM if w > 380 else INK)
        c.alpha_composite(v, (int(x0 + w - v.size[0] - 20 if w > 380 else x0 + w + 16), int(y - v.size[1] // 2)))


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'MONEY NEEDED', 'anton', 110, INK, 540, 280, t, 'mn', T0 + 0.05, 'pop')
    place_text(c, 'for ₹12 lakh a year', 'mark', 56, RED, 540, 390, t, 'fy', T0 + 0.25, 'slide')
    needbar(c, t, at(i, 'one and a half', -0.3), 620, '1.5%', 8.28, 8.28, RED, '₹8.3 CR')
    needbar(c, t, at(i, 'three percent', -0.3), 820, '3%', 4.0, 8.28, ORG, '₹4 CR')
    te = at(i, 'eight crore', -0.2)
    if t > te:
        sc, a = slam(t, te); place(c, stamp_c('OVER ₹8 CRORE!', RED, 100, -6, 41), 540, 1180, sc, 0, a)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place_text(c, 'NIFTY 50 TOP PAYERS', 'anton', 96, INK, 540, 260, t, 'tp', T0 + 0.05, 'pop')
    for r, (nm, y) in enumerate(PAYERS):
        tk = at(i, PHR[r], -0.3)
        if t < tk: continue
        yy = 430 + r * 170; q = pp(t, tk, 0.3, 1.25)
        place(c, card(940, 140), 540, yy, q, (-0.8, 0.6)[r % 2])
        if q > 0.6:
            c.alpha_composite(text_img(nm, 'anton', 64, INK), (100, int(yy - 42)))
            w = int(330 * y / 7 * eo(prog(t, tk + 0.1, 0.5))); d = ImageDraw.Draw(c)
            col = GRN if y > 6 else (ORG if y > 4 else TEAL)
            d.rounded_rectangle((470, yy - 32, 470 + max(w, 8), yy + 32), 10, fill=col, outline=INK, width=3)
            v = text_img(f'{y:.1f}%', 'anton', 60, INK); c.alpha_composite(v, (int(980 - v.size[0]), int(yy - 40)))
    src(c, t, 'Trailing 1-yr yield · Trendlyne, 27 Nov 2026', T0 + 1, 1480)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    q = pp(t, T0 + 0.1, 0.4, 1.2); place(c, card(920, 480), 540, 500, q, -1.2)
    if q > 0.6:
        place(c, text_img('COAL INDIA ALONE (6.8%)', 'anton', 66, INK), 540, 330)
        n = int(45300 * eo(prog(t, at(i, 'forty-five', -0.3), 0.8)))
        place(c, text_img(f'{n:,} SHARES', 'anton', 100, NAVY), 540, 470)
    tw = at(i, 'worth', -0.2)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('₹1.76 CRORE', GRN, 110, -4, 43), 540, 640, sc, 0, a)
    tm = at(i, 'equal mix', -0.3)
    if t > tm:
        q2 = pp(t, tm, 0.4, 1.2); place(c, card(920, 440, (255, 250, 236)), 540, 1130, q2, 1.2)
        if q2 > 0.6:
            place(c, text_img('EQUAL MIX OF ALL 6 (5.0%)', 'anton', 66, INK), 540, 980)
            for k in range(6): coin(c, 260 + k * 112, 1090, 40)
    tt = at(i, 'two crore', -0.2)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c('₹2.42 CRORE', ORG, 110, -4, 47), 540, 1260, sc, 0, a)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place_text(c, 'THE CATCH', 'anton', 120, YEL, 540, 280, t, 'ct', T0 + 0.05, 'pop')
    rows = [('DIVIDENDS ARE NOT FIXED', 'not fixed'), ('COMPANIES CAN CUT THEM', 'cut them'), ('HIGH YIELD = PRICE FELL?', 'very high')]
    for r, (txt, ph) in enumerate(rows):
        tk = at(i, ph, -0.4)
        if t < tk: continue
        y = 560 + r * 230; q = pp(t, tk, 0.35, 1.3)
        place(c, card(920, 180, (40, 38, 36)), 540, y, q, (-1.2, 1, -0.8)[r])
        if q > 0.6:
            place(c, warn_icon(YEL), 160, y)
            c.alpha_composite(text_img(txt, 'anton', 62, CREAM), (225, int(y - 40)))
    tf = at(i, 'fallen', -0.3)
    if t > tf:
        d = ImageDraw.Draw(c); q = eo(prog(t, tf, 0.7))
        pts = [(220, 1300), (420, 1330), (560, 1420), (760, 1470), (880, 1520)]
        marker_line(c, pts, q, RED, 12, head=True, head_size=40)
        place(c, text_img('PRICE', 'anton', 54, RED), 220, 1250)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    place_text(c, 'DON\'T FORGET TAX', 'anton', 104, INK, 540, 280, t, 'tx', T0 + 0.05, 'pop')
    place_text(c, 'dividends = taxed at your slab', 'mark', 56, RED, 540, 400, t, 'sl', at(i, 'slab rate', -0.4), 'slide')
    ts = at(i, 'thirty percent', -0.3)
    if t > ts:
        q = pp(t, ts, 0.4, 1.2); place(c, card(920, 440), 540, 760, q, -1)
        if q > 0.6:
            place(c, text_img('IN THE 30% SLAB (+4% CESS)', 'anton', 58, INK), 540, 610)
            place(c, text_img('YOU NEED ₹17.4 LAKH A YEAR', 'anton', 66, NAVY), 540, 730)
            place(c, text_img('TO KEEP ₹12 LAKH', 'anton', 66, GRN), 540, 830)
    tc = at(i, 'fifty-six', -0.5)
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('₹2.56 CRORE', RED, 120, -5, 53), 540, 1170, sc, 0, a)
    te = at(i, 'even at', -0.2)
    if t > te: place_text(c, 'even at 6.8% yield', 'type', 44, GREY, 540, 1340, t, None, te, 'fade', track=2)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 800), 540, 560, q, -0.4)
    if q > 0.6:
        place(c, text_img('₹1 LAKH / MONTH FROM DIVIDENDS', 'anton', 52, INK), 540, 220)
        d = ImageDraw.Draw(c); d.line((90, 262, 990, 262), fill=INK, width=4)
        rows = [('YIELD 1.5% (NIFTY 50)', '₹8.3 CR', RED), ('YIELD 3%', '₹4 CR', ORG), ('YIELD 5% (MIX OF 6)', '₹2.42 CR', TEAL),
                ('YIELD 6.8% (COAL INDIA)', '₹1.76 CR', GRN), ('6.8% + 30% TAX SLAB', '₹2.56 CR', NAVY)]
        for k, (a, b, col) in enumerate(rows):
            if t < T0 + 0.2 + 0.08 * k: continue
            y = 300 + k * 112
            c.alpha_composite(text_img(a, 'anton', 50, col), (110, y))
            v = text_img(b, 'anton', 58, INK); c.alpha_composite(v, (975 - v.size[0], y - 4))
        place(c, text_img('Before tax unless shown. Dividends can change.', 'type', 28, GREY, 1), 540, 900)
    SS.save_pulse(c, t, at(i, 'Save', -0.2), 540, 1110, 'SAVE THIS')
    ts = at(i, 'send', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO A DIVIDEND DREAMER', RED, 66, -4, 59), 540, 1280, sc, 0, a)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1440, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Yields: Trendlyne trailing 1-yr, 27 Nov 2026. Nifty 50 yield: NSE, 4 Nov 2026.',
                            'Not a buy/sell call. Education only. I may hold some of the stocks named.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1640 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {6}


def slam_times():
    return [at(0, 'one lakh', -0.25), at(1, 'twelve lakh', -0.3), at(3, 'eight crore', -0.2), at(5, 'worth', -0.2),
            at(5, 'two crore', -0.2), at(7, 'fifty-six', -0.5), at(8, 'send', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 9)]
def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('₹1 LAKH A MONTH', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
