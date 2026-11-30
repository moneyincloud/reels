"""No-cost EMI hidden cost: GST on interest, processing fee, lost cash discount (share reel, collage, male VO)"""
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

SH = ROOT + 'noemi/'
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
# Illustration: ₹80,000 phone, 6-month credit-card no-cost EMI, bank rate 15% p.a. (reducing):
# interest ₹3,536 (absorbed as brand discount); 18% GST on interest ₹637; fee ₹199 + 18% GST ₹36 = ₹235; total ₹872.


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def phone(c, x, y, s=1.0, sticker=None, a=1.0):
    w, h = int(330 * s), int(600 * s)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + w, 10 + h), int(50 * s), fill=INK)
    d.rounded_rectangle((10 + int(18 * s), 10 + int(40 * s), 10 + w - int(18 * s), 10 + h - int(40 * s)), int(30 * s), fill=(90, 120, 220))
    d.rounded_rectangle((10 + w // 2 - int(40 * s), 10 + int(14 * s), 10 + w // 2 + int(40 * s), 10 + int(28 * s)), 6, fill=(60, 60, 60))
    place(c, im, x, y, 1, 0, a)
    if sticker: place(c, sticker, x, y + int(40 * s))


def row(c, t, tk, y, a, b, col=INK, bcol=INK, w=920, fill=(253, 251, 246), sz=60, rot=0):
    if t < tk: return
    q = pp(t, tk, 0.3, 1.25); place(c, card(w, 130, fill), 540, y, q, rot)
    if q > 0.6:
        c.alpha_composite(text_img(a, 'anton', sz, col), (int(540 - w / 2 + 40), int(y - sz * 0.62)))
        v = text_img(b, 'anton', sz + 6, bcol); c.alpha_composite(v, (int(540 + w / 2 - 40 - v.size[0]), int(y - sz * 0.66)))


def s1(c, t):
    i = 0
    place(c, label('SEND THIS TO A FRIEND', NAVY), 540, 240, pp(t, 0.1))
    tp = at(i, 'no-cost EMI', -0.4)
    if t > tp:
        q = pp(t, tp, 0.45, 1.15)
        phone(c, 540, 700, 0.95 * min(q, 1.1), stamp_c('NO-COST EMI', GRN, 44, -8, 61) if q > 0.7 else None)
    tn = at(i, 'not always', -0.3)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NOT ALWAYS FREE', RED, 112, -5, 63), 540, 1150, sc, 0, a)
    place_text(c, 'here is the hidden maths', 'mark', 52, INK, 540, 1330, t, 'hm', tn + 0.8, 'slide', rot=-2) if t > tn + 0.8 else None


def s2(c, t):
    i = 1; T0 = STARTS[i]
    phone(c, 300, 560, 0.7)
    tg = at(i, 'eighty thousand', -0.3)
    if t > tg:
        place(c, stamp_c('₹80,000', INK, 100, -3, 67), 730, 500, pp(t, tg, 0.4, 1.2), 0)
    ts = at(i, 'Six months', -0.3)
    for k in range(6):
        tk = ts + 0.12 * k
        if t < tk: continue
        x = 200 + (k % 3) * 340; y = 1000 + (k // 3) * 170; q = pp(t, tk, 0.3, 1.3)
        place(c, card(300, 140, (240, 250, 240)), x, y, q, (-2, 1.5, -1)[k % 3])
        if q > 0.6:
            place(c, text_img(f'MONTH {k+1}', 'type', 26, GREY, 2), x, y - 36)
            place(c, text_img('₹13,333', 'anton', 58, GRN), x, y + 14)
    tl = at(i, 'Looks free', -0.3)
    if t > tl: place_text(c, 'looks free, right?', 'mark', 70, RED, 540, 1420, t, 'lf', tl, 'slide', rot=-3)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place_text(c, 'BEHIND THE SCENES', 'anton', 100, INK, 540, 270, t, 'bs', T0 + 0.05, 'pop')
    row(c, t, at(i, 'still charges', -0.3), 500, 'BANK INTEREST AT 15%', '', NAVY)
    tf = at(i, 'three thousand', -0.3)
    if t > tf:
        n = int(3536 * eo(prog(t, tf, 0.7))); v = text_img(f'+₹{n:,}', 'anton', 66, RED); c.alpha_composite(v, (int(960 - v.size[0]), 455))
    row(c, t, at(i, 'brand gives', -0.3), 700, 'BRAND DISCOUNT', '-₹3,536', GRN, GRN, rot=0.8)
    tt = at(i, 'total stays', -0.3)
    if t > tt:
        ImageDraw.Draw(c).line((120, 800, 960, 800), fill=INK, width=6)
        sc, a = slam(t, tt); place(c, stamp_c('TOTAL = ₹80,000', INK, 100, -3, 71), 540, 930, sc, 0, a)
    src(c, t, 'Illustration: 15% a year, 6 months, reducing balance', T0 + 2.0, 1120)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'THE HIDDEN BITS', 'anton', 108, RED, 540, 270, t, 'hb', T0 + 0.05, 'pop')
    row(c, t, at(i, 'eighteen percent', -0.3), 500, '18% GST ON INTEREST', '+₹637', INK, RED)
    row(c, t, at(i, 'processing fee', -0.3), 680, 'PROCESSING FEE', '+₹199', INK, RED, rot=-0.8)
    row(c, t, at(i, 'GST again', -0.3), 860, '18% GST ON THE FEE', '+₹36', INK, RED, rot=0.6)
    src(c, t, 'Example fee: HDFC Bank EasyEMI ₹199 + GST. Fees vary by bank.', at(i, 'processing fee', 0.3), 1020)


def receipt(c, t, tk, lines, total, y=760):
    q = pp(t, tk, 0.4, 1.2); h = 150 + 90 * len(lines) + 140
    place(c, card(760, h, (255, 253, 245)), 540, y, q, -1.5)
    if q < 0.6: return
    top = y - h / 2 + 50
    place(c, text_img('RECEIPT', 'type', 40, GREY, 6), 540, top + 10)
    for k, (a, b) in enumerate(lines):
        yy = top + 90 + 90 * k
        c.alpha_composite(text_img(a, 'anton', 50, INK), (200, int(yy - 30)))
        v = text_img(b, 'anton', 54, RED); c.alpha_composite(v, (int(880 - v.size[0]), int(yy - 32)))
    ImageDraw.Draw(c).line((190, top + 60 + 90 * len(lines), 890, top + 60 + 90 * len(lines)), fill=INK, width=4)
    return top + 130 + 90 * len(lines)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    ty = receipt(c, t, T0 + 0.05, [('GST ON INTEREST', '₹637'), ('PROCESSING FEE', '₹199'), ('GST ON FEE', '₹36')], 872, 700)
    tq = at(i, 'quietly', -0.2)
    if t > tq:
        sc, a = slam(t, tq); place(c, stamp_c('+₹872 EXTRA', RED, 130, -6, 73), 540, 1200, sc, 0, a)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place_text(c, 'THE BIGGER TRAP', 'anton', 104, INK, 540, 270, t, 'bt', T0 + 0.05, 'pop')
    tp = at(i, 'pay in full', -0.3)
    if t > tp:
        q = pp(t, tp, 0.4, 1.2); place(c, card(440, 360, (240, 250, 240)), 290, 600, q, -2)
        if q > 0.6:
            place(c, text_img('PAY IN FULL', 'anton', 58, GRN), 290, 490)
            place(c, text_img('-₹4,000', 'anton', 100, GRN), 290, 610)
            place(c, text_img('instant discount', 'type', 30, GREY, 1), 290, 710)
    te = at(i, 'Choose EMI', -0.3)
    if t > te:
        q = pp(t, te, 0.4, 1.2); place(c, card(440, 360, (255, 240, 236)), 790, 600, q, 2)
        if q > 0.6:
            place(c, text_img('EMI', 'anton', 58, RED), 790, 490)
            place(c, text_img('₹0 OFF', 'anton', 100, RED), 790, 610)
            place(c, text_img('discount lost', 'type', 30, GREY, 1), 790, 710)
    ta = at(i, 'almost five', -0.3)
    if t > ta:
        sc, a = slam(t, ta); place(c, stamp_c('NOW +₹4,872', RED, 130, -5, 79), 540, 1060, sc, 0, a)
        place_text(c, 'about 6% more than paying in full', 'mark', 52, INK, 540, 1240, t, 'pm', ta + 0.4, 'slide', rot=-2) if t > ta + 0.4 else None


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place(c, warn_icon(YEL), 540, 420, pp(t, T0 + 0.05, 0.3, 1.4) * 2.2)
    tm = at(i, 'Miss one', -0.3)
    if t > tm: place_text(c, 'MISS 1 EMI?', 'anton', 140, YEL, 540, 680, t, 'm1', tm, 'pop')
    tl = at(i, 'late fees', -0.3)
    if t > tl:
        sc, a = slam(t, tl); place(c, stamp_c('LATE FEE', RED, 110, -4, 83), 540, 950, sc, 0, a)
    tc = at(i, 'full card', -0.3)
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('+ FULL CARD INTEREST', RED, 90, 3, 89), 540, 1160, sc, 0, a)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    place_text(c, 'BEFORE YOU TAP EMI', 'anton', 100, INK, 540, 270, t, 'bf', T0 + 0.05, 'pop')
    qs = [('TOTAL I PAY, WITH FEES + GST?', 'total'), ('DISCOUNT FOR PAYING IN FULL?', 'discount'), ('WOULD I BUY IT WITHOUT EMI?', 'without EMI')]
    for r, (txt, ph) in enumerate(qs):
        tk = at(i, ph, -0.4)
        if t < tk: continue
        y = 520 + r * 230; q = pp(t, tk, 0.35, 1.25)
        place(c, card(940, 190), 540, y, q, (-1, 0.8, -0.6)[r])
        if q > 0.6:
            d = ImageDraw.Draw(c); d.rounded_rectangle((100, y - 40, 180, y + 40), 14, fill=GRN, outline=INK, width=4)
            place(c, text_img(str(r + 1), 'anton', 64, CREAM), 140, y)
            c.alpha_composite(text_img(txt, 'anton', 54, INK), (210, int(y - 36)))


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 760), 540, 540, q, -0.4)
    if q > 0.6:
        place(c, text_img('"NO-COST" EMI ON ₹80,000 (6 MONTHS)', 'anton', 50, INK), 540, 220)
        d = ImageDraw.Draw(c); d.line((90, 262, 990, 262), fill=INK, width=4)
        rows = [('18% GST ON INTEREST', '₹637'), ('PROCESSING FEE + GST', '₹235'), ('LOST PAY-IN-FULL DISCOUNT*', '₹4,000'), ('TOTAL EXTRA', '₹4,872')]
        for k, (a, b) in enumerate(rows):
            if t < T0 + 0.2 + 0.08 * k: continue
            y = 300 + k * 120; col = RED if k == 3 else INK
            c.alpha_composite(text_img(a, 'anton', 54, col), (110, y))
            v = text_img(b, 'anton', 60, col); c.alpha_composite(v, (975 - v.size[0], y - 4))
        place(c, text_img('*only if the sale offers one. Bank rate 15% assumed.', 'type', 28, GREY, 1), 540, 820)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE EMI FRIEND', RED, 76, -4, 97), 540, 1130, sc, 0, a)
    SS.save_pulse(c, t, at(i, 'sale order', -0.2), 540, 1290, 'SAVE THIS')
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1440, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['18% GST on card EMI interest + fees: BankBazaar, May 2026.', 'Fee example: HDFC Bank EasyEMI ₹199 + GST. Charges vary.', 'Illustration only. Not a buy/sell call. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1620 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {6}


def slam_times():
    return [at(0, 'not always', -0.3), at(2, 'total stays', -0.3), at(4, 'quietly', -0.2), at(5, 'almost five', -0.3),
            at(6, 'late fees', -0.3), at(6, 'full card', -0.3), at(8, 'Send this', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 9)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('NO-COST EMI?', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
