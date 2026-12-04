"""Kaadu Bank Ep 3 (Animal Friday) - Ponni's Hidden Nuts: emergency fund of 6 months (NSO HCES 2023-24 MPCE). Paper Vox v2 + camera moves."""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, follow_btn
import tea as TEA
import saveshare as SS
import animals as A
import kaadu_cast as K

import os
SH = ROOT + os.environ.get('LDIR', 'kaadu3') + '/'
CAPS_ON = False  # owner: NO subtitles
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
HOLD = {8: 1.6}  # cheat-sheet freeze frame
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL + HOLD.get(i, 0)
DUR = _t + 1.8
B = STARTS[1:]
SOFT = (253, 251, 246); NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 116, 108); GOLD = (214, 160, 40)
PINK = (230, 90, 140); TEAL = (20, 140, 130); ORG = (230, 120, 30)
ACC = (30, 140, 125)  # theme teal (HK.THEME_ACCENT['teal'])
card_box = TEA.card_box; label = TEA.label
LAST = len(SCRIPT) - 1


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def src(c, t, txt, t0, y=1700, col=GREY, size=24):
    if t > t0: place_text(c, txt, 'type', size, col, 540, y, t, None, t0, 'fade', track=1)


def step(t, rate=6): return int(t * rate) % 4


def ammu(c, t, x, y, mood='happy', pose='down', sc=0.5, walk=False, a=1.0, rot=0):
    st = step(t, 9) if walk else 0
    bob = abs(math.sin(t * 9)) * -10 if walk else math.sin(t * 3) * 4
    place(c, K.ammu(mood, pose, st), x, y + bob, sc, rot + math.sin(t * 4) * 2, a)


def mani(c, t, x, y, mood='happy', pose='down', sc=0.45, phone=False, a=1.0, rot=0):
    place(c, K.mani(mood, pose, 0, 1.0, phone), x, y + math.sin(t * 5) * 5, sc, rot + math.sin(t * 3) * 2, a)


def thatha(c, t, x, y, mood='happy', trunk=0, sc=0.5, a=1.0):
    br = math.sin(t * 1.6) * 0.012
    place(c, K.thatha(mood, trunk), x, y + math.sin(t * 1.6) * 3, sc * (1 + br), math.sin(t * 0.9) * 0.6, a)


def kili(c, t, x, y, mood='happy', talk=False, sc=0.45, a=1.0):
    ob = talk and (int(t * 8) % 2 == 0); fl = (math.sin(t * 14) * 0.5 + 0.5) if talk else 0
    place(c, K.kili(mood, ob, True, round(fl * 3) / 3), x, y + math.sin(t * 6) * 6, sc, math.sin(t * 5) * 4, a)


@functools.lru_cache(None)
def qmark(col=RED):
    return cutout(text_img('?', 'anton', 260, col), border=8, shadow=0.35)


@functools.lru_cache(None)
def bubble(txt, w=520, h=150, col=INK, fill=SOFT, tail=-1):
    im = Image.new('RGBA', (w + 40, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    tx = 60 if tail < 0 else w - 40
    d.polygon([(tx, h - 4), (tx + (40 if tail < 0 else -40), h - 4), (tx - 10 * tail * -1, h + 60)], fill=fill, outline=INK)
    d.rounded_rectangle((6, 6, w, h), 40, fill=fill, outline=INK, width=7)
    d.line([(tx + 6, h - 4), (tx + (34 if tail < 0 else -34), h - 4)], fill=fill, width=10)
    tt = text_img(txt, 'anton', int(h * 0.42), col); im.alpha_composite(tt, ((w + 6) // 2 - tt.size[0] // 2, (h + 6) // 2 - tt.size[1] // 2))
    return im


def falling_grain(c, t, t0, x, y0, y1, dur=0.5, sc=0.6):
    if t0 < t < t0 + dur:
        q = (t - t0) / dur; place(c, K.grain(40), x, y0 + (y1 - y0) * q * q, sc, q * 160)


def cal_week(c, t, t0, n, x0=150, y0=640, cols=8, step_=104, tick_dur=2.4):
    """grid of n week tiles that tick green one by one"""
    d = ImageDraw.Draw(c)
    for k in range(n):
        tk = t0 + tick_dur * k / n
        r_, c_ = divmod(k, cols); x = x0 + c_ * step_; y = y0 + r_ * step_
        if t < t0 + k * 0.004: continue
        s = 1.0
        on = t > tk
        if on: s = 1 + 0.25 * math.exp(-(t - tk) * 10)
        w = 40 * s
        d.rounded_rectangle((x - w, y - w, x + w, y + w), 10, fill=(214, 238, 214) if on else (232, 226, 214), outline=INK, width=4)
        if on: d.line([(x - 20 * s, y), (x - 6 * s, y + 16 * s), (x + 22 * s, y - 18 * s)], fill=GRN, width=9)
    return sum(1 for k in range(n) if t > t0 + tick_dur * k / n)


# ---------------- Ep 2 helpers ----------------
@functools.lru_cache(None)
def phone_card(title='GOLDEN BANANA GROUP', w=560, h=820):
    im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((18, 22, w + 18, h + 22), 60, fill=(0, 0, 0, 90))
    d.rounded_rectangle((0, 0, w, h), 60, fill=INK)
    d.rounded_rectangle((22, 70, w - 22, h - 60), 26, fill=(236, 244, 232))
    d.rounded_rectangle((w // 2 - 60, 26, w // 2 + 60, 44), 9, fill=(70, 70, 70))
    d.rectangle((22, 70, w - 22, 160), fill=(40, 120, 90))
    tt = text_img(title, 'osw5', 34, CREAM); im.alpha_composite(tt, (w // 2 - tt.size[0] // 2, 115 - tt.size[1] // 2))
    return im


@functools.lru_cache(None)
def msg(txt, w=460, col=INK, fill=(255, 255, 255), size=40):
    tt = text_img(txt, 'osw5', size, col)
    h = tt.size[1] + 40; w = max(w, tt.size[0] + 50)
    im = Image.new('RGBA', (w + 10, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 6, w + 4, h + 6), 22, fill=(0, 0, 0, 50)); d.rounded_rectangle((0, 0, w, h), 22, fill=fill, outline=(180, 180, 170), width=3)
    im.alpha_composite(tt, (w // 2 - tt.size[0] // 2, h // 2 - tt.size[1] // 2)); return im


def phone(c, t, t0, x, y, msgs, sc=1.0, title='GOLDEN BANANA GROUP'):
    """phone with chat bubbles that pop in at the given times; msgs = [(text, t, col)]"""
    p = pp(t, t0, 0.4, 1.4); ph = phone_card(title)
    place(c, ph, x, y + math.sin(t * 2.4) * 6, sc * p, math.sin(t * 1.3) * 1.2)
    if p < 0.7: return
    yy = y - 175 * sc
    for k, (m, tm, col) in enumerate(msgs):
        if t > tm:
            place(c, msg(m, 440, col), x, yy + k * 118 * sc + math.sin(t * 2.4) * 6, sc * pp(t, tm, 0.25, 2.0))


def ping(c, t, t0, x, y):
    if t0 < t < t0 + 0.8:
        q = (t - t0) / 0.8; d = ImageDraw.Draw(c)
        for k in range(3):
            r = 40 + 110 * q + k * 30; a = int(255 * (1 - q))
            d.arc((x - r, y - r, x + r, y + r), 200, 340, fill=(*ACC, a) if False else ACC, width=8)


def price_line(c, t, t0, dur, pts, col, w=10, dot=True):
    """draw polyline progressively; pts in canvas coords. returns tip (x, y)"""
    q = clamp((t - t0) / dur) if dur > 0 else 1
    if q <= 0: return pts[0]
    n = len(pts) - 1; f = q * n; k = int(f); r = f - k
    sub = pts[:k + 1]
    if k < n: sub = sub + [(pts[k][0] + (pts[k + 1][0] - pts[k][0]) * r, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * r)]
    d = ImageDraw.Draw(c)
    if len(sub) > 1:
        d.line(sub, fill=INK, width=w + 8, joint='curve'); d.line(sub, fill=col, width=w, joint='curve')
    tip = sub[-1]
    if dot: d.ellipse((tip[0] - 16, tip[1] - 16, tip[0] + 16, tip[1] + 16), fill=col, outline=INK, width=5)
    return tip


def axes(c, x0, y0, x1, y1):
    d = ImageDraw.Draw(c); d.line((x0, y0, x0, y1, x1, y1), fill=INK, width=5)
    for k in range(1, 4): d.line((x0, y1 - (y1 - y0) * k / 4, x1, y1 - (y1 - y0) * k / 4), fill=(220, 212, 198), width=2)


def aandhai(c, t, x, y, mood='calm', sc=0.5, paper=True):
    place(c, K.aandhai(mood, paper), x, y + math.sin(t * 2.2) * 4, sc, math.sin(t * 1.4) * 2)


def ponni(c, t, x, y, mood='happy', sc=0.4):
    place(c, K.ponni(mood, True), x, y + abs(math.sin(t * 5)) * -8, sc, math.sin(t * 3) * 3)



# ---------------- Ep 3 helpers ----------------
NUT = (150, 100, 50); NUT_D = (110, 70, 40); BARK = (140, 96, 58)


@functools.lru_cache(None)
def nut_img(r=34):
    im = Image.new('RGBA', (r * 3, r * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = cy = r * 1.5
    d.ellipse((cx - r, cy - r * 0.6, cx + r, cy + r * 1.1), fill=NUT, outline=INK, width=5)
    d.chord((cx - r * 1.05, cy - r * 0.95, cx + r * 1.05, cy + r * 0.2), 180, 360, fill=NUT_D, outline=INK, width=5)
    d.line((cx, cy - r * 0.95, cx + 4, cy - r * 1.35), fill=INK, width=6)
    return im


@functools.lru_cache(None)
def nut_pile(n, w=560):
    H_ = 380; im = Image.new('RGBA', (w, H_), (0, 0, 0, 0)); r = random.Random(3); k = 0; row = 0
    nu = nut_img(30)
    while k < n:
        cnt = max(1, 9 - row); y = H_ - 70 - row * 40
        for j in range(cnt):
            if k >= n: break
            x = w / 2 + (j - (cnt - 1) / 2) * 56 + r.uniform(-6, 6)
            im.alpha_composite(nu, (int(x - 45), int(y - 45 + r.uniform(-4, 4)))); k += 1
        row += 1
    return im


@functools.lru_cache(None)
def treehouse():
    w, h = 520, 420; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(40, 170), (260, 30), (480, 170)], fill=(200, 70, 50), outline=INK)
    d.line([(40, 170), (260, 30), (480, 170)], fill=INK, width=8)
    d.rectangle((80, 170, 440, 380), fill=(222, 180, 110), outline=INK, width=8)
    for k in range(1, 5): d.line((80, 170 + k * 42, 440, 170 + k * 42), fill=(180, 140, 80), width=4)
    d.rectangle((210, 250, 310, 380), fill=(110, 70, 40), outline=INK, width=6)
    d.rectangle((110, 210, 180, 270), fill=(250, 240, 200), outline=INK, width=6)
    from paperchars import shadowed
    return shadowed(im)


def branch(c, x0=0, y0=900, x1=760, y1=860):
    d = ImageDraw.Draw(c); d.line((x0, y0, x1, y1), fill=INK, width=60); d.line((x0, y0, x1, y1), fill=BARK, width=44)


def rain(c, t, amt=1.0, seed=1):
    d = ImageDraw.Draw(c); r = random.Random(seed); n = int(70 * amt)
    for k in range(n):
        x0 = r.uniform(-200, 1200); sp = r.uniform(1400, 2000); ph = r.uniform(0, 3)
        y = ((t + ph) * sp) % 2100 - 150; x = x0 + y * 0.25
        d.line((x, y, x + 14, y + 56), fill=(90, 130, 190), width=5)


def flash(c, t, t0, dur=0.35):
    if t0 < t < t0 + dur:
        c.alpha_composite(Image.new('RGBA', c.size, (255, 255, 240, int(210 * (1 - (t - t0) / dur)))))


@functools.lru_cache(None)
def bolt(h=420):
    im = Image.new('RGBA', (240, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    p = [(140, 0), (60, h * 0.45), (120, h * 0.45), (50, h), (200, h * 0.35), (130, h * 0.35), (190, 0)]
    d.polygon(p, fill=(255, 214, 51)); d.line(p + [p[0]], fill=INK, width=7); return im


def cloud(c, t, x, y, sc=1.0, dark=True):
    d = ImageDraw.Draw(c); col = (120, 128, 140) if dark else (240, 240, 240); dx = math.sin(t * 0.8 + x) * 14
    for (ox, oy, r) in ((-120, 20, 90), (0, -20, 120), (130, 20, 90), (60, 50, 90), (-60, 50, 90)):
        rr = r * sc; d.ellipse((x + dx + ox * sc - rr, y + oy * sc - rr, x + dx + ox * sc + rr, y + oy * sc + rr), fill=col, outline=INK, width=6)
    for (ox, oy, r) in ((-120, 20, 84), (0, -20, 114), (130, 20, 84), (60, 50, 84), (-60, 50, 84)):
        rr = r * sc; d.ellipse((x + dx + ox * sc - rr, y + oy * sc - rr, x + dx + ox * sc + rr, y + oy * sc + rr), fill=col)


@functools.lru_cache(None)
def jar(locked=True, label_txt='TIP STOCK'):
    w, h = 380, 460; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 90, 340, 440), 50, fill=(220, 236, 240), outline=INK, width=8)
    d.rectangle((70, 60, 310, 100), fill=(200, 70, 50), outline=INK, width=7)
    pile = nut_pile(14, 300); im.alpha_composite(pile.resize((260, 330)), (60, 110))
    lb = text_img(label_txt, 'anton', 44, INK); d.rectangle((60, 240, 320, 310), fill=CREAM, outline=INK, width=5)
    im.alpha_composite(lb, (190 - lb.size[0] // 2, 275 - lb.size[1] // 2))
    if locked:
        for k in range(7):
            x = 40 + k * 50; d.ellipse((x - 26, 420 - k * 12, x + 26, 446 - k * 12), outline=(110, 110, 120), width=10)
        d.rounded_rectangle((150, 360, 230, 430), 10, fill=GOLD, outline=INK, width=6)
        d.arc((160, 320, 220, 380), 180, 360, fill=INK, width=10)
    return im


@functools.lru_cache(None)
def person(col, h=170):
    im = Image.new('RGBA', (120, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = 30
    d.ellipse((60 - r, 4, 60 + r, 4 + 2 * r), fill=(230, 180, 140), outline=INK, width=5)
    d.rounded_rectangle((20, 2 * r + 12, 100, h), 26, fill=col, outline=INK, width=5); return im


def hole(c, t, x, y, q, n_nuts):
    """tree trunk with a hidden hole that opens (q 0..1) and shows a nut store"""
    d = ImageDraw.Draw(c)
    d.polygon([(x - 260, y + 420), (x + 260, y + 420), (x + 200, y - 380), (x - 200, y - 380)], fill=BARK, outline=INK)
    d.line([(x - 260, y + 420), (x - 200, y - 380)], fill=INK, width=9); d.line([(x + 260, y + 420), (x + 200, y - 380)], fill=INK, width=9)
    for k in range(-2, 3): d.line((x + k * 70, y - 360, x + k * 80, y + 400), fill=(110, 74, 44), width=6)
    rw, rh = 170, 140
    d.ellipse((x - rw, y - rh, x + rw, y + rh), fill=(50, 32, 20), outline=INK, width=9)
    if q > 0:
        pile = nut_pile(n_nuts, 380); place(c, pile, x, y + 30, 0.8 * q)
    # bark door slides away
    if q < 1:
        dx = 330 * eio(q)
        d.ellipse((x - rw + dx, y - rh, x + rw + dx, y + rh), fill=(160, 112, 70), outline=INK, width=9)
        d.line((x - 100 + dx, y - 40, x + 100 + dx, y - 50), fill=(110, 74, 44), width=6)
        d.line((x - 90 + dx, y + 40, x + 110 + dx, y + 30), fill=(110, 74, 44), width=6)


def month_tiles(c, t, t0, x0=170, y=1300, step_=148, n=6, dur=1.6):
    d = ImageDraw.Draw(c); names = ['M1', 'M2', 'M3', 'M4', 'M5', 'M6']
    for k in range(n):
        tk = t0 + dur * k / n
        if t < tk: continue
        s = 1 + 0.3 * math.exp(-(t - tk) * 10); x = x0 + k * step_; w = 58 * s
        d.rounded_rectangle((x - w, y - w, x + w, y + w), 14, fill=(214, 238, 230), outline=INK, width=5)
        place(c, nut_img(26), x, y - 12, s)
        place(c, text_img(names[k], 'osw5', 30, INK), x, y + 34)


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    tn = at(i, 'next month', -0.2); ts = at(i, 'One storm', -0.2)
    cloud(c, t, 260, 260, 0.9); cloud(c, t, 820, 230, 1.0)
    if int(t * 3) % 5 == 0 or t < 0.3: place(c, bolt(380), 560, 470, 0.9, 0)
    flash(c, t, 0.0, 0.3); flash(c, t, 2.4, 0.3)
    branch(c, 0, 900, 720, 860)
    wob = math.sin(t * 22) * 3
    place(c, treehouse(), 380, 690, 0.95, wob)
    mani(c, t, 700, 1010, 'wow', 'head', 0.55)
    ponni(c, t, 930, 1060, 'happy', 0.3)
    rain(c, t, 1.0, 1)
    p = pp(t, 0.0, 0.3, 1.4)
    place(c, card_box(900, 200, SOFT), 540, 1320, p, -1)
    if p > 0.5:
        place(c, text_img('MONEY YOU NEED', 'osw5', 46, GREY), 540, 1270, 1, -1)
        place(c, text_img('NEXT MONTH?', 'anton', 100, INK), 540, 1355, 1, -1)
    if t > tn - 0.3:
        s_, a = slam(t, tn - 0.3); place(c, stamp_c("DON'T INVEST IT", RED, 84, -5, 11), 540, 1560, s_, 0, a)
    if t > ts:
        place(c, label('KAADU BANK · EPISODE 3', ACC), 540, 1700, 0.9 * pp(t, ts), 1)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, K.bank(), 540, 560, 0.85 * pp(t, T0, 0.45, 1.3))
    te = at(i, 'episode three', -0.25)
    if t > te:
        s_, a = slam(t, te); place(c, stamp_c('EPISODE 3', ACC, 90, -7, 21), 790, 300, s_, 0, a)
    tl = at(i, 'Last week', -0.3); tn = at(i, 'Now all', -0.3); tst = at(i, 'stuck', -0.2)
    if t < tl:
        cast = [(K.ammu('happy'), 0.34), (K.mani('happy', 'down', 0, 1.0, False), 0.28), (K.thatha('happy', 1), 0.26),
                (K.kili('happy', False, True, 0), 0.3), (K.aandhai('happy'), 0.28), (K.ponni('happy'), 0.28)]
        xs = [120, 290, 480, 670, 830, 980]; ys = [1260, 1250, 1290, 1250, 1260, 1260]
        for k, (im, sc) in enumerate(cast):
            tk = T0 + 0.4 + 0.12 * k
            if t > tk: place(c, im, xs[k], ys[k] + math.sin(t * 3 + k) * 6, sc * pp(t, tk, 0.3, 1.8))
    elif t < tn:
        p = pp(t, tl, 0.4, 1.3)
        place(c, card_box(940, 640, (255, 246, 214)), 540, 1290, p, 1)
        if p > 0.6:
            place(c, text_img('LAST WEEK', 'anton', 64, NAVY), 540, 1010)
            place(c, msg('FREE TIP: BUY NOW!', 420, RED), 330, 1150, pp(t, tl + 0.2, 0.25, 2.0), -3)
            kili(c, t, 300, 1380, 'happy', True, 0.36)
            f = clamp((t - tl - 0.5) / 0.6)
            mani(c, t, 740, 1360 - 120 * math.sin(math.pi * f), 'wow', 'both_up', 0.4)
            place(c, label("EP 2 · MANI JUMPED ON KILI'S TIP", ORG), 540, 1560, 0.9 * pp(t, tl + 0.6), -1)
    else:
        place(c, jar(True), 540, 1180 + math.sin(t * 2) * 6, 1.05 * pp(t, tn, 0.4, 1.4), -2)
        mani(c, t, 870, 1380, 'sad', 'head', 0.36)
        place(c, label("ALL OF MANI'S NUTS", ORG), 540, 1600, 0.9 * pp(t, tn + 0.1), -1)
        if t > tst:
            s_, a = slam(t, tst); place(c, stamp_c('STUCK', RED, 110, 8, 22), 300, 930, s_, 0, a)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    tc = at(i, 'Crack', -0.1); tb = at(i, 'breaks', -0.2); tt = at(i, 'today', -0.2); tny = at(i, 'not next year', -0.2)
    cloud(c, t, 220, 250, 0.9); cloud(c, t, 560, 210, 1.1); cloud(c, t, 900, 260, 0.9)
    place_text(c, 'THEN THE STORM CAME', 'anton', 92, INK, 540, 430, t, 'sc', T0 + 0.05, 'pop')
    if tc - 0.1 < t < tc + 0.5: place(c, bolt(520), 640, 560, 1.0, -8)
    flash(c, t, tc, 0.35)
    branch(c, 0, 960, 760, 920)
    if t < tc:
        place(c, treehouse(), 380, 760, 0.9, math.sin(t * 25) * 2)
        mani(c, t, 380, 1060, 'calm', 'down', 0.34)
    else:
        f = clamp((t - tc) / 0.9)
        place(c, treehouse(), 300 - 60 * f, 760 + 520 * f * f, 0.9, 25 * f)
        place(c, treehouse(), 520 + 60 * f, 760 + 560 * f * f, 0.6, -30 * f, 1 - 0.5 * f)
        s_, a = slam(t, tc); place(c, stamp_c('CRACK!', RED, 120, -8, 31), 760, 760, s_, 0, a)
        mani(c, t, 760, 1240, 'cry' if False else 'sad', 'head', 0.4)
    rain(c, t, 1.3, 2)
    if t > tt:
        p = pp(t, tt, 0.3, 1.6); place(c, card_box(440, 170, YEL), 290, 1580, p, -2)
        if p > 0.6: place(c, text_img('NEEDS: TODAY', 'anton', 64, INK), 290, 1580, 1, -2)
    if t > tny:
        p = pp(t, tny, 0.3, 1.6); place(c, card_box(440, 170, SOFT), 790, 1580, p, 2)
        if p > 0.6:
            place(c, text_img('NEXT YEAR', 'anton', 64, GREY), 790, 1580, 1, 2)
            ImageDraw.Draw(c).line((600, 1600, 980, 1560), fill=RED, width=12)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    td = at(i, 'it is down', -0.3); tl = at(i, 'Sell at a loss', -0.2); tb = at(i, 'Borrow', -0.2); tw = at(i, 'But wait', -0.2); tp = at(i, 'Why is Ponni', -0.2)
    place_text(c, 'THE TIP STOCK', 'anton', 100, INK, 540, 220, t, 'ts', T0 + 0.05, 'pop')
    x0, y0, x1, y1 = 120, 360, 960, 860
    axes(c, x0, y0, x1, y1)
    pts = [(140, 420), (240, 440), (340, 520), (440, 500), (540, 620), (640, 700), (740, 680), (840, 780), (940, 820)]
    price_line(c, t, T0 + 0.2, max(0.6, td - T0 + 0.3), pts, RED)
    place(c, text_img('illustration', 'type', 26, GREY), 860, 895)
    if t > td:
        s_, a = slam(t, td); place(c, stamp_c('DOWN', RED, 90, 6, 41), 300, 760, s_, 0, a)
    opts = [('SELL AT A LOSS?', tl, -2), ('BORROW AT HIGH INTEREST?', tb, 2)]
    for k, (txt, tk, rr) in enumerate(opts):
        if t > tk:
            p = pp(t, tk, 0.3, 1.6); place(c, card_box(900, 140, SOFT if k == 0 else (255, 226, 222)), 540, 1010 + k * 170, p, rr)
            if p > 0.6: place(c, text_img(txt, 'anton', 68, RED if k else INK), 540, 1010 + k * 170, 1, rr)
    if t < tw:
        mani(c, t, 540, 1460, 'sad', 'head', 0.36)
        place(c, qmark(RED), 800, 1400 + math.sin(t * 7) * 12, 0.4 * pp(t, tl), 8)
    else:
        mani(c, t, 300, 1480, 'wow', 'down', 0.32)
        ponni(c, t, 760, 1480, 'happy', 0.36 * pp(t, tw, 0.4, 1.6))
        if t > tp:
            s_, a = slam(t, tp); place(c, stamp_c('WHY SO CALM?', ACC, 72, -4, 42), 640, 1700 - 90, s_, 0, a)
            place(c, qmark(ACC), 960, 1350 + math.sin(t * 7) * 12, 0.35 * pp(t, tp + 0.1), -6)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    if t - T0 < 0.3: c.alpha_composite(Image.new('RGBA', c.size, (255, 214, 51, int(200 * (1 - (t - T0) / 0.3)))))
    s_, a = slam(t, T0 + 0.08); place(c, stamp_c('THE TWIST', RED, 110, -6, 61), 540, 240, s_, 0, a)
    to = at(i, 'opens', -0.3); tsx = at(i, 'Six months', -0.3); tsf = at(i, 'safe', -0.2); te = at(i, 'easy to reach', -0.2)
    tns = at(i, 'No selling', -0.2); tnl = at(i, 'No loan', -0.2)
    q = eio(clamp((t - to) / 0.8)) if t > to else 0
    hole(c, t, 400, 700, q, 30)
    ponni(c, t, 820, 820, 'happy', 0.44)
    if t > to: place(c, label("PONNI'S HIDDEN NUT STORE", PINK), 420, 1170, 0.85 * pp(t, to + 0.3), -1)
    if t > tsx:
        month_tiles(c, t, tsx, 170, 1320)
    for k, (txt, tk, col, xx) in enumerate([('SAFE', tsf, GRN, 300), ('EASY TO REACH', te, ACC, 720)]):
        if t > tk:
            s2_, a2 = slam(t, tk); place(c, stamp_c(txt, col, 60, (-4, 3)[k], 62 + k), xx, 1480, s2_, 0, a2)
    for k, (txt, tk, xx) in enumerate([('NO SELLING', tns, 300), ('NO LOAN', tnl, 760)]):
        if t > tk:
            s3_, a3 = slam(t, tk); place(c, stamp_c(txt, NAVY, 64, (3, -3)[k], 70 + k), xx, 1630, s3_, 0, a3)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    SS.myth_fact(c, t, T0 + 0.1, ['Invest every', 'rupee, the day', 'you get it'], ['First hide', '6 months of', 'expenses'], y0=200, y1=1080)
    to = at(i, 'official', -0.3); ts = at(i, 'spending survey', -0.2)
    if t > to:
        p = pp(t, to, 0.4, 1.3); place(c, card_box(900, 280, YEL), 540, 1300, p, -1)
        if p > 0.6:
            place(c, text_img("INDIA'S OFFICIAL SPENDING SURVEY", 'osw5', 40, INK), 540, 1220)
            place(c, text_img('NSO · HCES 2023-24', 'anton', 92, NAVY), 540, 1320)
    aandhai(c, t, 860, 1580, 'calm', 0.32 * pp(t, ts, 0.4, 1.5))
    if t > ts: place(c, qmark(ACC), 200, 1560 + math.sin(t * 7) * 12, 0.35 * pp(t, ts), -6)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    tc = at(i, 'average city', -0.3); tn = at(i, 'six thousand', -0.3); tv = at(i, 'In villages', -0.3); tf = at(i, 'four thousand', -0.3)
    words_line(c, t, [("WHAT", INK, T0 + 0.05), ("ONE", INK, T0 + 0.2), ("PERSON", ACC, T0 + 0.35), ("SPENDS", ACC, T0 + 0.5)], 'anton', 104, 230, key='sp')
    place_text(c, 'per month, on average (2023-24)', 'mark', 44, NAVY, 540, 330, t, 'sp2', T0 + 0.6, 'fade')
    if t > tc:
        p = pp(t, tc, 0.4, 1.3); place(c, card_box(940, 380, SOFT), 540, 610, p, -1)
        if p > 0.6:
            place(c, text_img('CITY · PER PERSON / MONTH', 'osw5', 44, GREY), 540, 480)
            vv = SS.roll_number(t, tn, 2.2, 0, 6996) if t > tn else 0
            place(c, text_img(f'₹{int(vv):,}', 'anton', 170, ACC), 540, 640)
    if t > tv:
        p = pp(t, tv, 0.4, 1.3); place(c, card_box(940, 380, (236, 246, 232)), 540, 1060, p, 1)
        if p > 0.6:
            place(c, text_img('VILLAGE · PER PERSON / MONTH', 'osw5', 44, GREY), 540, 930)
            vv = SS.roll_number(t, tf, 1.8, 0, 4122) if t > tf else 0
            place(c, text_img(f'₹{int(vv):,}', 'anton', 170, GRN), 540, 1090)
    aandhai(c, t, 220, 1420, 'calm', 0.3)
    ammu(c, t, 860, 1430, 'happy', 'down', 0.3)
    src(c, t, 'Source: NSO HCES 2023-24, avg MPCE without imputation', tc, 1640, GREY, 26)
    src(c, t, '(MoSPI press release via PIB, 27 Dec 2024)', tc, 1690, GREY, 26)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    tf = at(i, 'family of four', -0.3); ts = at(i, 'six months', -0.3); ta = at(i, 'one point six', -0.3); th = at(i, 'That is', -0.2)
    place_text(c, 'THE NUT STORE MATHS', 'anton', 96, INK, 540, 220, t, 'nm', T0 + 0.05, 'pop')
    place(c, card_box(940, 150, SOFT), 540, 400, pp(t, T0 + 0.1, 0.3, 1.4), -1)
    place(c, text_img('₹6,996 a person a month', 'anton', 72, INK), 540, 400, pp(t, T0 + 0.1, 0.3, 1.4), -1)
    if t > tf:
        cols = [NAVY, PINK, ORG, GRN]
        for k in range(4):
            tk = tf + 0.12 * k
            if t > tk: place(c, person(cols[k], 170 if k < 2 else 130), 200 + k * 110, 640, pp(t, tk, 0.3, 1.8))
        place(c, text_img('× 4 PEOPLE', 'anton', 80, ACC), 790, 640, pp(t, tf + 0.3, 0.3, 1.6))
    if t > ts:
        month_tiles(c, t, ts, 170, 850, 148, 6, 1.0)
        place(c, text_img('× 6 MONTHS', 'anton', 64, ACC), 540, 960, pp(t, ts + 0.6, 0.3, 1.6))
    if t > ta:
        p = pp(t, ta, 0.4, 1.3); place(c, card_box(940, 330, YEL), 540, 1200, p, -1)
        if p > 0.6:
            vv = SS.roll_number(t, ta + 0.1, 1.6, 0, 167904)
            place(c, text_img(f'= ₹{int(vv):,}', 'anton', 120, INK), 540, 1160)
            if t > ta + 1.7: place(c, text_img('ABOUT ₹1.68 LAKH', 'anton', 84, ACC), 540, 1285, pp(t, ta + 1.7, 0.3, 1.8))
    if t > th:
        s_, a = slam(t, th); place(c, stamp_c('= THE HIDDEN NUT STORE', PINK, 64, -4, 81), 540, 1460, s_, 0, a)
    src(c, t, 'Our maths from NSO HCES 2023-24 averages.', T0 + 0.3, 1650, GREY, 26)
    src(c, t, 'Your own expenses set your number.', T0 + 0.3, 1700, GREY, 26)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    tl = at(i, 'invest for the long run', -0.3); tf = at(i, 'but first', -0.2); th = at(i, 'hide six', -0.2)
    tc = VO[i] + DURS[i] + 0.1
    if t < tc:
        thatha(c, t, 540, 1150, 'happy', 1 if t > tl else 0, 0.75)
        place(c, label('YAANAI THATHA', BLUE), 540, 1530, 1.2 * pp(t, T0 + 0.2), -2)
        if t > tl:
            p = pp(t, tl, 0.4, 1.3); place(c, card_box(940, 420, YEL), 540, 480, p, -1)
            if p > 0.6:
                place(c, text_img('Invest for the long run,', 'pf', 58, INK), 540, 370)
                if t > tf: place(c, text_img('but first...', 'pfi', 54, GREY), 540, 450)
                if t > th:
                    s_, a = slam(t, th); place(c, stamp_c('HIDE 6 MONTHS OF NUTS', ACC, 66, -3, 91), 540, 590, s_, 0, a)
    else:
        SS.cheat_sheet(c, t, tc, 'KAADU BANK · EP 3', [
            ('THE STORM', 'CASH NEEDED NOW', RED), ("PONNI'S STORE", '6 MONTHS', PINK),
            ('CITY SPEND', '₹6,996/MONTH', NAVY), ('FAMILY OF 4', '~₹1.68 LAKH', ACC), ('RULE', 'NUTS FIRST', GRN)], y0=240)
        ponni(c, t, 230, 1540, 'happy', 0.3); thatha(c, t, 830, 1560, 'happy', 1, 0.3)
        src(c, t, 'Source: NSO HCES 2023-24 (PIB, 27 Dec 2024); maths ours', tc + 0.4, 1710, GREY, 24)


def s10(c, t):
    i = 9; T0 = STARTS[i]
    SS.send_frame(c, t, T0 + 0.05, "your all-in-stocks friend", y=360)
    ts = at(i, 'Save this', -0.3)
    if t > ts:
        p = pp(t, ts, 0.4, 1.8); bob = math.sin((t - ts) * 7) * 8 * math.exp(-(t - ts) * 0.8)
        place(c, SS.bookmark_icon(100), 340, 640 + bob, p, -8)
        place(c, text_img('SAVE THIS', 'anton', 84, CREAM), 590, 640, p)
    tfo = at(i, 'follow', -0.2)
    if t > tfo:
        q = prog(t, tfo, 0.35); place(c, follow_btn(), 540, 800, 0.5 + 0.5 * eback(q), 0, clamp(q * 3))
    te = at(i, 'episode four', -0.3)
    if t > te:
        p = pp(t, te, 0.4, 1.3); place(c, card_box(800, 330, (255, 246, 214)), 600, 1170, p, 1.5)
        if p > 0.6:
            place(c, text_img('NEXT · EPISODE 4', 'osw5', 40, GREY), 640, 1060)
            place(c, text_img('AANDHAI READS THE LABEL', 'anton', 64, NAVY), 640, 1150)
            place(c, text_img('(a fund fees story)', 'mark', 40, ACC), 640, 1240, 1, -1)
        aandhai(c, t, 170, 1190, 'calm', 0.3 * p)
    for k, ln in enumerate(['Data: NSO HCES 2023-24 (MoSPI via PIB, 27 Dec 2024).',
                            'Fictional characters. Real survey numbers; maths ours.',
                            'No buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 21, (210, 204, 192), 540, 1560 + k * 38, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

# camera move per scene: (kind, strength)
CAMS = ['crash', 'pullout', 'shake', 'dutch', 'pushin', 'tilt', 'crash', 'track', 'pushin', 'whip']


def SLAMS():
    return [at(0, 'next month', -0.5), at(1, 'episode three', -0.25), at(1, 'stuck', -0.2), at(2, 'Crack', -0.1), at(3, 'it is down', -0.3),
            STARTS[4] + 0.08, at(4, 'safe', -0.2), at(4, 'easy to reach', -0.2), at(7, 'That is', -0.2), at(8, 'hide six', -0.2)] + [STARTS[k] + 0.05 for k in (1, 2, 5, 6, 7)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('KAADU BANK · EP 3', 'type', 30, ACC if not dark else YEL, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=ACC if not dark else YEL, width=8)


def transition(c, t):
    cols = [(GRN, INK), (GOLD, INK), (ORG, YEL), (YEL, INK), (TEAL, CREAM), (NAVY, CREAM), (GRN, YEL), (INK, ACC), (YEL, NAVY), (ACC, CREAM)]
    for bi, b in enumerate(B):
        d = 0.5
        if abs(t - b) > d / 2 + 0.12: continue
        for layer, delay in ((0, -0.05), (1, 0.0)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SWd, skew = 2050, 320
            xl = (W + 60) + p * (-(SWd + skew) - (W + 60) - 40)
            r = random.Random(bi * 10 + layer + 7900)
            left = [(xl + r.uniform(-14, 14) - skew * (y / H), y) for y in range(0, H + 1, 40)]
            right = [(xl + SWd + r.uniform(-14, 14) - skew * (y / H), y) for y in range(H, -1, -40)]
            if layer == 0:
                left = [(x - 70, y) for x, y in left]; right = [(x + 70, y) for x, y in right]
            poly_fill(c, left + right, cols[bi % len(cols)][layer], 255, S=1)


def slam_times(): return SLAMS()


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def cam(i, t, st, en):
    """returns zoom, dx, dy, rot for scene i at time t (camera kit, paper Vox port)"""
    u = clamp((t - st) / max(0.1, en - st)); e = t - st; kind = CAMS[i]
    z, dx, dy, rot = 1.0, 0.0, 0.0, 0.0
    if kind == 'crash':
        z = 1.0 + 0.12 * math.exp(-e * 7) + 0.03 * u      # crash in then slow push
    elif kind == 'pullout':
        z = 1.12 - 0.10 * eio(u)
    elif kind == 'pushin':
        z = 1.0 + 0.07 * eio(u)
    elif kind == 'track':
        z = 1.06; dx = -40 + 80 * eio(u)                   # follow Ammu to the bank
    elif kind == 'dutch':
        z = 1.07; rot = -3.5 * eio(clamp(e / 0.6)) + 0.6 * math.sin(e * 2)
    elif kind == 'whip':
        z = 1.05 + 0.03 * u; dx = 260 * math.exp(-e * 9) * (1 if e < 0.6 else 0)
    elif kind == 'shake':
        z = 1.05; dx = 6 * math.sin(e * 31) * (1 + 3 * math.exp(-abs(e - 1.4) * 4)); dy = 5 * math.cos(e * 27)
    elif kind == 'tilt':
        z = 1.06; dy = 50 - 100 * eio(u)
    return z, dx, dy, rot


def render(t):
    LOOP = 0.6
    if t > DUR - LOOP:
        a = _render(t); b = _render(1.15, loop=True); q = eio((t - (DUR - LOOP)) / LOOP)
        return (a * (1 - q) + b * q).astype(np.uint8)
    return _render(t)


def _render(t, loop=False):
    pbg, dbg = bgs()
    i = scene_at(t); dark = (i == LAST)
    c = (dbg if dark else pbg).copy()
    st = STARTS[i]; en = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
    SCENES[i](c, t)
    z, dx, dy, rot = cam(i, t, st, en)
    sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < 0.35:
            k = math.exp(-(t - ts) * 14) * 8
            sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    if rot:
        c = c.rotate(rot, Image.BICUBIC, center=(W / 2, H / 2), fillcolor=(244, 238, 226, 255)); z *= 1.08
    cw, ch = W / z, H / z
    cx, cy = W / 2 + sx + dx, max(ch / 2, H * 0.47) + sy + dy
    cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    # whip blur on scene change
    if CAMS[i] == 'whip' and t - st < 0.25:
        k = int(30 * (1 - (t - st) / 0.25))
        if k > 2:
            arr = np.asarray(c).astype(np.float32); acc = arr.copy()
            for j in (1, 2, 3): acc += np.roll(arr, j * k // 3, axis=1)
            c = Image.fromarray((acc / 4).astype(np.uint8), 'RGBA')
    header(c, dark, t if not loop else 0); transition(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
