"""Car 20/4/10 rule: ₹1.79 lakh a month salary before a ₹9 lakh car on EMI (Swift ZXI Chennai on-road, 9%, 4 yrs) vs dealer 10% down 7 yrs (collage, female VO, comment CAR)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'carrule/'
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



# ---- data (Autocar India Chennai on-road, updated 7 Dec 2026; rate 9% within SBI 8.55-9.50%, Upstox 4 Dec 2026) ----
PRICE = 898083
def emi(P, r, n):
    i = r / 1200; return P * i * (1 + i) ** n / ((1 + i) ** n - 1)
A_LOAN = PRICE * 0.8; A_EMI = emi(A_LOAN, 9, 48); A_INT = A_EMI * 48 - A_LOAN
B_LOAN = PRICE * 0.9; B_EMI = emi(B_LOAN, 9, 84); B_INT = B_EMI * 84 - B_LOAN
NEED = A_EMI / 0.10


def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


@functools.lru_cache(None)
def car_img(col=RED, w=520):
    im = Image.new('RGBA', (560, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 120, 540, 230), 40, fill=col, outline=INK, width=8)
    d.polygon([(130, 124), (190, 40), (380, 40), (450, 124)], fill=col, outline=INK)
    d.line([(130, 124), (190, 40), (380, 40), (450, 124)], fill=INK, width=8)
    d.polygon([(165, 118), (205, 58), (282, 58), (282, 118)], fill=(200, 230, 245), outline=INK)
    d.polygon([(298, 118), (298, 58), (372, 58), (420, 118)], fill=(200, 230, 245), outline=INK)
    for x in (140, 420):
        d.ellipse((x - 58, 172, x + 58, 288), fill=INK); d.ellipse((x - 26, 204, x + 26, 256), fill=(200, 196, 188))
    d.ellipse((500, 150, 530, 175), fill=YEL, outline=INK, width=4)
    im = im.resize((w, int(w * 300 / 560)), Image.LANCZOS)
    return cutout(im, border=6, shadow=0.3)


RULES = [('20%', 'DOWN PAYMENT', GRN), ('4 YRS', 'LOAN, AT MOST', BLUE), ('10%', 'OF MONTHLY INCOME', RED)]


@functools.lru_cache(None)
def rule_img(k, hi=False):
    big, sub, col = RULES[k]
    w, h = 300, 300
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=(253, 251, 246), outline=YEL if hi else INK, width=10 if hi else 6)
    d.rounded_rectangle((16, 16, w - 17, 176), 18, fill=col, outline=INK, width=4)
    tx = text_img(big, 'anton', 110 if len(big) < 4 else 92, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 96 - tx.size[1] // 2))
    for j, ln in enumerate(sub.split(', ') if ',' in sub else sub.rsplit(' ', 1) if len(sub) > 14 else [sub]):
        tx = text_img(ln, 'anton', 38, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 196 + j * 46))
    return cutout(im, border=5, shadow=0.3)


RULE_X = [200, 540, 880]


def rules(c, t, n, y=560, hi=None, t_new=None, sc0=1.0):
    place(c, label('THE 20/4/10 CAR RULE (RULE OF THUMB)', INK), 540, 250, 1.0, -1.5)
    for k in range(n):
        sc = sc0
        if k == n - 1 and t_new is not None:
            q = pp(t, t_new, 0.35, 1.5)
            if q <= 0: continue
            sc = sc0 * (0.6 + 0.4 * q)
        place(c, rule_img(k, k == hi), RULE_X[k], y, sc, (-2, 1.5, -1)[k])


def s1(c, t):
    place(c, label('SALARY YOU NEED FOR A ₹9 LAKH CAR ON EMI', INK), 540, 215, 1.0, -2)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹1.79 LAKH', RED, 150, -3, 211), 540, 440, sc, 0, a)
    place(c, text_img('A MONTH, AT LEAST', 'anton', 64, INK), 540, 640, 1.0, -1)
    q = eo(prog(t, 0.2, 0.8)); place(c, car_img(), 540 - int((1 - q) * 700), 890, 1.0, 0)
    tp = at(0, 'salary', -0.1)
    if t > tp:
        q2 = pp(t, tp, 0.35, 1.3); place(c, card(820, 250), 540, 1180, q2, 1.5)
        if q2 > 0.6:
            place(c, text_img('EMI ₹' + inr(A_EMI) + ' a month', 'anton', 62, INK), 540, 1130, 1.0, 1.5)
            place(c, text_img('÷ 10% = ₹' + inr(NEED) + ' income', 'anton', 62, RED), 540, 1225, 1.0, 1.5)
    foot(c, ['Swift ZXI, Chennai on-road ₹8,98,083 (Autocar India, updated 7 Dec 2026).',
             '20% down, 4 years at 9% (illustration). Fuel and insurance come on top.',
             '20/4/10 is a rule of thumb, not a law.'], 1560)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    rules(c, t, 1, t_new=T0 + 0.05)
    tf = at(i, 'A loan', -0.2)
    if t > tf: rules(c, t, 2, t_new=tf)
    place(c, car_img(GRN, 420), 540, 1030, 1.0, -1)
    if t > tf:
        place_text(c, 'pay 20% upfront, finish the loan in 4 years', 'mark', 44, INK, 540, 1320, t, 'r2', tf + 0.3, 'slide', rot=-1.5)
    foot(c, ['Common personal-finance rule of thumb for car buying.'], 1660)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    rules(c, t, 3, hi=2, t_new=T0 + 0.05)
    items = [('EMI', 0.15), ('FUEL', 0.45), ('INSURANCE', 0.7)]
    for j, (w, f) in enumerate(items):
        tj = VO[i] + DURS[i] * f - 0.2
        if t > tj:
            sc, a = slam(t, tj); place(c, stamp_c(w, (RED, ORG, BLUE)[j], 70, (-3, 2, -2)[j], 31 + j), 230 + j * 310, 960, sc, 0, a)
    tu = at(i, 'under', -0.2)
    if t > tu:
        q = pp(t, tu, 0.35, 1.3); place(c, card(940, 140, (255, 236, 120)), 540, 1180, q, -1)
        if q > 0.6: place(c, text_img('ALL TOGETHER: UNDER 10% OF INCOME', 'anton', 64, INK), 540, 1180, 1.0, -1)
    foot(c, ['Use take-home (in-hand) monthly income. Rule of thumb, not a law.'], 1660)


REC = [('Swift ZXI on-road, Chennai', '₹' + inr(PRICE), INK, 'Swift'),
       ('20% down payment', '− ₹' + inr(PRICE * 0.2), GRN, 'Twenty'),
       ('Loan amount', '₹' + inr(A_LOAN), INK, 'Twenty'),
       ('Rate × tenure', '9% for 48 months', BLUE, 'four years')]


def s4(c, t):
    i = 3
    place(c, label('THE MATHS', INK), 540, 220, 1.0, -1.5)
    place(c, card(960, 640), 540, 640, 1.0, 0.8)
    for j, (l, v, col, ph) in enumerate(REC):
        tj = at(i, ph, -0.25) + (0.4 if j == 2 else 0)
        if t > tj:
            y = 410 + j * 140
            place_text(c, l, 'osw5', 44, GREY, 330, y, t, 'rl%d' % j, tj, 'slide')
            place_text(c, v, 'anton', 60, col, 790, y, t, 'rv%d' % j, tj + 0.1, 'pop')
    te = at(i, 'EMI', -0.2)
    if t > te:
        q = eo(prog(t, te, 0.9))
        sc, a = slam(t, te); place(c, stamp_c('EMI ₹' + inr(A_EMI * q), RED, 110, -3, 77), 540, 1150, sc, 0, a)
    foot(c, ['Price: Autocar India, Chennai on-road, updated 7 Dec 2026.',
             'Rate: SBI car loans 8.55%-9.50% (Upstox, 4 Dec 2026); 9% used as illustration.',
             'RBI raised repo by 0.50% on 4 Dec; loan rates may change.'], 1580)


def bar(c, x, base, v, vmax, col, t, tk, maxh=420):
    q = eo(prog(t, tk, 0.7)) if t > tk else 0.0
    hg = int(v / vmax * maxh * q)
    d = ImageDraw.Draw(c)
    if hg > 0:
        d.rounded_rectangle((x - 120, base - hg, x + 120, base), 16, fill=col, outline=INK, width=6)
        place(c, text_img('₹' + f'{v * q / 1e5:.2f}' + ' L', 'anton', 66, col), x, base - hg - 46)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('SAME CAR, TWO LOANS', INK), 540, 220, 1.0, -1.5)
    cols = [('20/4/10', '20% down · 4 yrs', A_EMI, A_INT, GRN, 300), ("DEALER'S WAY", '10% down · 7 yrs', B_EMI, B_INT, RED, 780)]
    te = at(i, 'EMI just', -0.2)
    for k, (h, s, e, it, col, x) in enumerate(cols):
        tk = T0 + 0.1 if k == 0 else at(i, 'Ten percent', -0.2)
        if t > tk:
            place_text(c, h, 'anton', 64, col, x, 350, t, 'h%d' % k, tk, 'pop')
            place_text(c, s, 'osw5', 38, GREY, x, 420, t, 's%d' % k, tk + 0.1, 'slide')
        if t > te:
            place_text(c, 'EMI ₹' + inr(e), 'anton', 54, INK, x, 510, t, 'e%d' % k, te + 0.15 * k, 'pop')
    tb = at(i, 'double', -0.3)
    base = 1180
    if t > tb:
        place(c, text_img('TOTAL INTEREST PAID', 'anton', 48, INK), 540, 610)
        for k, (h, s, e, it, col, x) in enumerate(cols):
            bar(c, x, base, it, B_INT * 1.05, col, t, tb + 0.25 * k)
        ImageDraw.Draw(c).line((90, base, 990, base), fill=INK, width=6)
    td = at(i, 'Two point', -0.2)
    if t > td:
        sc, a = slam(t, td); place(c, stamp_c('DOUBLE THE INTEREST', RED, 84, -3, 93), 540, 1370, sc, 0, a)
    foot(c, ['Both at 9% on the ₹8.98 lakh car (illustration). Interest: ₹' + inr(A_INT) + ' vs ₹' + inr(B_INT) + '.',
             'Lower EMI, longer loan = more interest. Not guaranteed; actual rates vary.'], 1600)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    rules(c, t, 3, y=470, sc0=0.92)
    q = pp(t, T0 + 0.1, 0.35, 1.3); place(c, card(940, 120, (255, 236, 120)), 540, 760, q, -1)
    if q > 0.6: place(c, text_img('₹9 LAKH CAR = ₹1.79 LAKH/MONTH INCOME', 'anton', 54, INK), 540, 760, 1.0, -1)
    tb = at(i, 'Buy cheaper', -0.2)
    if t > tb:
        place_text(c, "not there yet? buy cheaper, or wait", 'mark', 50, INK, 540, 900, t, 'bc', tb, 'slide', rot=-1.5)
    place(c, car_img(BLUE, 340), 540, 1070, 1.0, 1)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND BOOKING A CAR ON EMI', RED, 50, -3, 163), 540, 1290, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1440, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "CAR" FOR THE SHEET', 'anton', 60, INK), 540, 1440)
    foot(c, ['Sources: Autocar India (7 Dec 2026), Upstox (4 Dec 2026). Illustration,',
             'not guaranteed. Rule of thumb. Not financial advice. Education only.'], 1610)


SCENES = [s1, s2, s3, s4, s5, s6]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(2, 'under', -0.2), at(3, 'EMI', -0.2), at(4, 'Two point', -0.2), at(5, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('20/4/10 CAR RULE', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
