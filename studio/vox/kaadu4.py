"""Kaadu Bank Ep 4 (Animal Friday) - Aandhai Reads the Label: direct vs regular plan expense ratio (INDmoney, Dec 2026). Paper Vox v2 + camera moves."""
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
SH = ROOT + os.environ.get('LDIR', 'kaadu4') + '/'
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
ACC = (34, 70, 150)  # theme navy (HK.THEME_ACCENT['navy'])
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



# ---------------- Ep 4 helpers ----------------
WICK = (196, 146, 82); WICK_D = (150, 104, 54)


@functools.lru_cache(None)
def basket(sign='REGULAR', shiny=False, n=16):
    w, h = 440, 520; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pile = nut_pile(n, 360); im.alpha_composite(pile.resize((360, 330)), (40, -10))
    d.polygon([(40, 260), (400, 260), (360, 470), (80, 470)], fill=WICK, outline=INK)
    d.line([(40, 260), (400, 260), (360, 470), (80, 470), (40, 260)], fill=INK, width=8)
    for k in range(1, 5): d.line((40 + k * 8, 260 + k * 42, 400 - k * 8, 260 + k * 42), fill=WICK_D, width=5)
    for k in range(1, 7): x = 40 + k * 52; d.line((x, 264, x - (x - 220) * 0.12, 466), fill=WICK_D, width=4)
    # sign on a stick
    sc = (255, 214, 51) if shiny else CREAM
    d.rounded_rectangle((70, 330, 370, 420), 16, fill=sc, outline=INK, width=6)
    tt = text_img(sign, 'anton', 62, RED if shiny else NAVY); im.alpha_composite(tt, (220 - tt.size[0] // 2, 375 - tt.size[1] // 2))
    from paperchars import shadowed
    return shadowed(im)


def sparkle(c, t, x, y, r=26, ph=0.0):
    s = 0.5 + 0.5 * math.sin(t * 6 + ph)
    if s < 0.15: return
    d = ImageDraw.Draw(c); rr = r * s
    d.polygon([(x, y - rr * 2), (x + rr * 0.4, y - rr * 0.4), (x + rr * 2, y), (x + rr * 0.4, y + rr * 0.4), (x, y + rr * 2),
               (x - rr * 0.4, y + rr * 0.4), (x - rr * 2, y), (x - rr * 0.4, y - rr * 0.4)], fill=(255, 214, 51), outline=INK)


@functools.lru_cache(None)
def magnifier(r=110):
    im = Image.new('RGBA', (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = cy = r * 1.4
    d.line((cx + r * 0.7, cy + r * 0.7, cx + r * 2.2, cy + r * 2.2), fill=INK, width=40)
    d.line((cx + r * 0.75, cy + r * 0.75, cx + r * 2.15, cy + r * 2.15), fill=(120, 70, 36), width=26)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(220, 240, 250, 150), outline=INK, width=14)
    d.arc((cx - r * 0.7, cy - r * 0.7, cx + r * 0.7, cy + r * 0.7), 200, 250, fill=(255, 255, 255), width=10)
    return im


@functools.lru_cache(None)
def tag_card(title, val, col, w=440, h=300, fill=SOFT):
    im = card_box(w, h, fill).copy()
    a = text_img(title, 'osw5', 40, GREY); im.alpha_composite(a, (im.size[0] // 2 - a.size[0] // 2, 40))
    b = text_img(val, 'anton', 120, col); im.alpha_composite(b, (im.size[0] // 2 - b.size[0] // 2, h // 2 - b.size[1] // 2 + 30))
    return im


@functools.lru_cache(None)
def pouch(txt="SELLER'S CUT"):
    w, h = 300, 300; im = Image.new('RGBA', (w, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((30, 70, 270, 290), fill=(170, 120, 200), outline=INK, width=8)
    d.polygon([(100, 80), (200, 80), (230, 30), (70, 30)], fill=(170, 120, 200), outline=INK)
    d.line((90, 80, 210, 80), fill=INK, width=10)
    tt = text_img(txt, 'anton', 40, CREAM); im.alpha_composite(tt, (150 - tt.size[0] // 2, 180 - tt.size[1] // 2))
    return im


def flying_nut(c, t, t0, p0, p1, dur=0.6, sc=0.7):
    if t0 < t < t0 + dur:
        q = eio((t - t0) / dur); x = p0[0] + (p1[0] - p0[0]) * q; y = p0[1] + (p1[1] - p0[1]) * q - 180 * math.sin(math.pi * q)
        place(c, nut_img(30), x, y, sc, q * 300)


def bar(c, t, t0, x, ybase, val, vmax, col, w=230, hmax=620, dur=1.2, lab='', money=True):
    q = eo(clamp((t - t0) / dur)) if t > t0 else 0
    if q <= 0: return
    h = hmax * val / vmax * q; d = ImageDraw.Draw(c)
    d.rectangle((x - w / 2 + 10, ybase - h + 10, x + w / 2 + 10, ybase), fill=(0, 0, 0, 60))
    d.rectangle((x - w / 2, ybase - h, x + w / 2, ybase), fill=col, outline=INK, width=7)
    v = val * q
    place(c, text_img(f'₹{v:,.2f}' if money else f'{v:.2f}', 'anton', 78, INK), x, ybase - h - 60)
    place(c, text_img(lab, 'anton', 58, col), x, ybase + 55)


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    tn = at(i, 'two prices', -0.3); ta = at(i, 'Aandhai', -0.2)
    s0, a0 = slam(t, 0.0)
    place(c, text_img('ONE FUND', 'anton', 150, INK), 540, 270, s0, -2, a0)
    sw = math.sin(t * 3.2) * 6
    vr = SS.roll_number(t, 0.05, 1.1, 0, 88.36); vd = SS.roll_number(t, 0.05, 1.1, 0, 96.55)
    place(c, tag_card('REGULAR PLAN', f'₹{vr:.2f}', RED, 440, 300, (255, 236, 230)), 300, 640, pp(t, 0.0, 0.3, 1.5), -5 + sw)
    place(c, tag_card('DIRECT PLAN', f'₹{vd:.2f}', GRN, 440, 300, (232, 246, 232)), 780, 640, pp(t, 0.1, 0.3, 1.5), 5 - sw)
    place(c, text_img('NAV per unit · same fund · INDmoney, Dec 2026', 'type', 26, GREY), 540, 840)
    if t > tn:
        s_, a = slam(t, tn); place(c, stamp_c('TWO PRICES?', RED, 110, -4, 11), 540, 1010, s_, 0, a)
    if t > 1.0:
        aandhai(c, t, 330, 1360, 'calm', 0.5 * pp(t, 1.0, 0.4, 1.4))
        place(c, magnifier(100), 640 + math.sin(t * 2.5) * 30, 1330 + math.cos(t * 2) * 20, 0.8 * pp(t, 1.2, 0.3, 1.6), 0)
    if t > ta:
        place(c, label('KAADU BANK · EPISODE 4', ACC), 540, 1700, 0.9 * pp(t, ta), 1)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, K.bank(), 540, 560, 0.85 * pp(t, T0, 0.45, 1.3))
    te = at(i, 'episode four', -0.25)
    if t > te:
        s_, a = slam(t, te); place(c, stamp_c('EPISODE 4', ACC, 90, -7, 21), 790, 300, s_, 0, a)
    tl = at(i, "last week's storm", -0.3); tg = at(i, 'grow the rest', -0.4)
    if t < tl:
        cast = [(K.ammu('happy'), 0.34), (K.mani('happy', 'down', 0, 1.0, False), 0.28), (K.thatha('happy', 1), 0.26),
                (K.kili('happy', False, True, 0), 0.3), (K.aandhai('happy'), 0.28), (K.ponni('happy'), 0.28)]
        xs = [120, 290, 480, 670, 830, 980]; ys = [1260, 1250, 1290, 1250, 1260, 1260]
        for k, (im, sc) in enumerate(cast):
            tk = T0 + 0.4 + 0.12 * k
            if t > tk: place(c, im, xs[k], ys[k] + math.sin(t * 3 + k) * 6, sc * pp(t, tk, 0.3, 1.8))
    elif t < tg:
        p = pp(t, tl, 0.4, 1.3)
        place(c, card_box(940, 640, (255, 246, 214)), 540, 1290, p, 1)
        if p > 0.6:
            place(c, text_img('LAST WEEK', 'anton', 64, NAVY), 540, 1010)
            month_tiles(c, t, tl + 0.3, 170, 1150, 148, 6, 1.2)
            mani(c, t, 330, 1400, 'happy', 'down', 0.3)
            ponni(c, t, 760, 1400, 'happy', 0.3)
            place(c, label("EP 3 · 6 MONTHS OF NUTS, HIDDEN WITH PONNI", PINK), 540, 1580, 0.8 * pp(t, tl + 0.6), -1)
    else:
        mani(c, t, 380, 1300, 'happy', 'both_up', 0.42)
        place(c, nut_pile(10, 360), 780, 1330, 0.8 * pp(t, tg, 0.3, 1.5))
        g = SS.roll_number(t, tg, 1.4, 0, 1)
        d = ImageDraw.Draw(c); ah = 260 * g
        d.line((780, 1180, 780, 1180 - ah), fill=INK, width=26); d.line((780, 1180, 780, 1180 - ah), fill=GRN, width=14)
        if g > 0.9: d.polygon([(730, 1180 - ah + 10), (830, 1180 - ah + 10), (780, 1180 - ah - 70)], fill=GRN, outline=INK)
        place(c, label('NOW: GROW THE REST, LONG RUN', GRN), 540, 1600, 0.9 * pp(t, tg + 0.1), -1)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    tst = at(i, 'two baskets', -0.2); tsn = at(i, 'very same nuts', -0.2); tr = at(i, 'Regular', -0.3); td = at(i, 'Direct', -0.3)
    place_text(c, 'AT THE MARKET', 'anton', 100, INK, 540, 230, t, 'mk', T0 + 0.05, 'pop')
    # stall awning
    d = ImageDraw.Draw(c)
    for k in range(9):
        col = RED if k % 2 == 0 else CREAM
        d.polygon([(60 + k * 107, 330), (167 + k * 107, 330), (167 + k * 107, 400), (60 + k * 107, 400)], fill=col, outline=INK)
        d.chord((60 + k * 107, 360, 167 + k * 107, 440), 0, 180, fill=col, outline=INK, width=5)
    d.line((60, 330, 1023, 330), fill=INK, width=8)
    p = pp(t, T0 + 0.2, 0.4, 1.4)
    place(c, basket('REGULAR' if t > tr else '?', t > tr, 16), 290, 800, 1.2 * p, -2)
    place(c, basket('DIRECT' if t > td else '?', False, 16), 790, 800, 1.2 * pp(t, T0 + 0.35, 0.4, 1.4), 2)
    if t > tr:
        for k, (x, y) in enumerate([(120, 620), (450, 600), (140, 1010), (470, 980)]): sparkle(c, t, x, y, 24, k * 1.7)
    if t > tst:
        s_, a = slam(t, tst); place(c, stamp_c('TWO BASKETS', NAVY, 80, -4, 31), 300, 1250, s_, 0, a)
    if t > tsn:
        s_, a = slam(t, tsn); place(c, stamp_c('SAME NUTS', NAVY, 84, 4, 32), 780, 1250, s_, 0, a)
    if t > tr:
        place(c, label('SHINY SIGN', RED), 290, 1440, 0.9 * pp(t, tr), -2)
    if t > td:
        place(c, label('PLAIN SIGN', GREY), 790, 1440, 0.9 * pp(t, td), 2)
    mani(c, t, 540, 1580, 'wow', 'down', 0.28)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    tg = at(i, 'grabs', -0.2); tw = at(i, 'But wait', -0.2); tq = at(i, 'squinting', -0.2); tl = at(i, 'tiny label', -0.2)
    f = clamp((t - tg) / 0.6) if t > tg else 0
    place(c, basket('REGULAR', True, 16), 300, 560 - 40 * math.sin(math.pi * f) if f < 1 else 520, 0.8, -4)
    sparkle(c, t, 140, 380, 22, 0.3); sparkle(c, t, 470, 400, 22, 2.0)
    place(c, basket('DIRECT', False, 16), 800, 560, 0.8, 3)
    mani(c, t, 300 + 0 * f, 960, 'wow' if f > 0 else 'happy', 'both_up' if f > 0 else 'down', 0.34)
    if t > tg:
        place(c, label('MANI GRABS THE SHINY ONE', ORG), 400, 1210, 0.85 * pp(t, tg), -2)
    if t > tw:
        aandhai(c, t, 780, 1300, 'calm', 0.42 * pp(t, tw, 0.4, 1.5))
        place(c, qmark(ACC), 980, 1150 + math.sin(t * 7) * 12, 0.33 * pp(t, tw + 0.1), -6)
    if t > tq:
        p = pp(t, tq, 0.35, 1.5)
        place(c, card_box(560, 230, CREAM), 360, 1530, p, -3)
        if p > 0.6:
            place(c, text_img('fine print: plan, fees, TER %...', 'type', 28, GREY), 360, 1500, 1, -3)
            place(c, text_img('THE TINY LABEL', 'anton', 64, INK), 360, 1570, 1, -3)
        place(c, magnifier(90), 470 + math.sin(t * 3) * 40, 1500, 0.9 * p, 0)
    if t > tl:
        s_, a = slam(t, tl); place(c, stamp_c('READ IT', RED, 70, 6, 41), 840, 1690 - 70, s_, 0, a)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    if t - T0 < 0.3: c.alpha_composite(Image.new('RGBA', c.size, (255, 214, 51, int(200 * (1 - (t - T0) / 0.3)))))
    s_, a = slam(t, T0 + 0.08); place(c, stamp_c('THE TWIST', RED, 110, -6, 61), 540, 230, s_, 0, a)
    tc = at(i, 'small cut', -0.3); te = at(i, 'every single year', -0.3); tdk = at(i, 'direct basket', -0.3); tsk = at(i, 'skips', -0.2)
    place(c, basket('REGULAR', True, 16), 290, 600, 0.95, -2)
    place(c, basket('DIRECT', False, 16), 790, 600, 0.95, 2)
    if t < tc:
        mani(c, t, 300, 1150, 'wow', 'head', 0.34); aandhai(c, t, 780, 1150, 'calm', 0.36)
        place(c, qmark(RED), 540, 1100 + math.sin(t * 7) * 12, 0.4 * pp(t, T0 + 0.3), 6)
    place(c, pouch(), 290, 1060, 0.85 * pp(t, tc, 0.35, 1.5) if t > tc else 0.001)
    if t > tc:
        for k in range(6):
            tk = te + k * 0.42
            flying_nut(c, t, tk, (290, 640), (290, 1050), 0.5)
        # year tiles that tick as each nut leaves
        d = ImageDraw.Draw(c)
        for k in range(6):
            tk = te + k * 0.42
            if t < tk: continue
            x = 120 + k * 0; y = 0
        for k in range(6):
            tk = te + k * 0.42
            if t < tk: continue
            s2 = 1 + 0.3 * math.exp(-(t - tk) * 10); x = 170 + k * 148; y = 1330; w = 58 * s2
            d.rounded_rectangle((x - w, y - w, x + w, y + w), 14, fill=(255, 226, 222), outline=INK, width=5)
            place(c, text_img(f'Y{k + 1}', 'anton', 50, RED), x, y - 8, s2)
            place(c, nut_img(16), x + 30, y + 30, 0.8)
    if t > te:
        s_, a = slam(t, te); place(c, stamp_c('EVERY SINGLE YEAR', RED, 70, -3, 62), 540, 1480, s_, 0, a)
    if t > tsk:
        s_, a = slam(t, tsk); place(c, stamp_c("NO SELLER'S CUT", GRN, 62, 4, 63), 790, 1000, s_, 0, a)
    if t > tdk:
        sparkle(c, t, 980, 450, 18, 1.0)
    src(c, t, 'Regular plans pay a yearly distributor commission out of the fund.', te, 1640, GREY, 24)
    src(c, t, 'Direct plans have none, so their expense ratio is lower.', te, 1685, GREY, 24)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    SS.myth_fact(c, t, T0 + 0.1, ['Same fund,', 'same cost'], ['Regular plan', 'costs more,', 'every year'], y0=200, y1=1060)
    tr = at(i, 'real fund', -0.3); tb = at(i, 'biggest', -0.3)
    if t > tb:
        p = pp(t, tb, 0.4, 1.3); place(c, card_box(920, 280, YEL), 540, 1300, p, -1)
        if p > 0.6:
            place(c, text_img("ONE OF INDIA'S BIGGEST", 'osw5', 44, INK), 540, 1220)
            place(c, text_img('FLEXI CAP FUNDS', 'anton', 100, NAVY), 540, 1320)
    aandhai(c, t, 860, 1580, 'calm', 0.32 * pp(t, tr, 0.4, 1.5))
    place(c, magnifier(80), 650, 1560, 0.7 * pp(t, tr + 0.2, 0.3, 1.5), 0)
    if t > tb: src(c, t, 'Parag Parikh Flexi Cap Fund, AUM ₹1.47 lakh Cr (INDmoney, Nov 2026)', tb, 1650, GREY, 24)
    if t > tb: src(c, t, 'Used only as an example. Not a recommendation.', tb, 1695, GREY, 24)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    td = at(i, 'Direct plan', -0.3); tdv = at(i, 'zero point', -0.3); tr = at(i, 'Regular plan', -0.3); trv = at(i, 'one point three', -0.3)
    ts = at(i, 'Same fund', -0.2)
    words_line(c, t, [("EXPENSE", INK, T0 + 0.05), ("RATIO", ACC, T0 + 0.2), ("·", GREY, T0 + 0.3), ("A", INK, T0 + 0.35), ("YEAR", INK, T0 + 0.45)], 'anton', 100, 230, key='er')
    place_text(c, 'what the fund takes from your money, every year', 'mark', 42, NAVY, 540, 330, t, 'er2', T0 + 0.6, 'fade')
    if t > td:
        p = pp(t, td, 0.4, 1.3); place(c, card_box(940, 380, (232, 246, 232)), 540, 610, p, -1)
        if p > 0.6:
            place(c, text_img('DIRECT PLAN', 'osw5', 48, GREY), 540, 480)
            vv = SS.roll_number(t, tdv, 1.4, 0, 0.69) if t > tdv else 0
            place(c, text_img(f'{vv:.2f}%', 'anton', 170, GRN), 540, 640)
    if t > tr:
        p = pp(t, tr, 0.4, 1.3); place(c, card_box(940, 380, (255, 236, 230)), 540, 1060, p, 1)
        if p > 0.6:
            place(c, text_img('REGULAR PLAN', 'osw5', 48, GREY), 540, 930)
            vv = SS.roll_number(t, trv, 1.4, 0, 1.30) if t > trv else 0
            place(c, text_img(f'{vv:.2f}%', 'anton', 170, RED), 540, 1090)
    if t > ts:
        s_, a = slam(t, ts); place(c, stamp_c('SAME FUND · SAME STOCKS', NAVY, 64, -3, 71), 540, 1360, s_, 0, a)
    aandhai(c, t, 200, 1500, 'calm', 0.28)
    mani(c, t, 880, 1500, 'wow', 'head', 0.28)
    src(c, t, 'Source: INDmoney, Parag Parikh Flexi Cap Fund, Direct vs Regular', td, 1650, GREY, 25)
    src(c, t, 'growth plans, expense ratio as of 10-11 Dec 2026', td, 1695, GREY, 25)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    tg = at(i, 'six thousand', -0.3); tsh = at(i, 'it shows', -0.2); tr = at(i, 'regular plan', -0.3); td = at(i, 'Direct', -0.3)
    place_text(c, 'THE GAP', 'anton', 110, INK, 540, 220, t, 'gp', T0 + 0.05, 'pop')
    p = pp(t, T0 + 0.15, 0.3, 1.4)
    place(c, card_box(940, 150, SOFT), 540, 400, p, -1)
    place(c, text_img('1.30% − 0.69% = 0.61% a year', 'anton', 70, INK), 540, 400, p, -1)
    if t > tg:
        p2 = pp(t, tg, 0.4, 1.3); place(c, card_box(940, 260, YEL), 540, 640, p2, 1)
        if p2 > 0.6:
            vv = SS.roll_number(t, tg + 0.1, 1.6, 0, 6100)
            place(c, text_img(f'ABOUT ₹{int(vv):,} A YEAR', 'anton', 110, RED), 540, 610)
            place(c, text_img('on every ₹10 lakh invested', 'mark', 44, INK), 540, 700)
    if t > tsh:
        d = ImageDraw.Draw(c); d.line((180, 1480, 900, 1480), fill=INK, width=6)
        bar(c, t, tr, 360, 1480, 88.36, 96.55, RED, 260, 520, 1.2, 'REGULAR')
        bar(c, t, td, 720, 1480, 96.55, 96.55, GRN, 260, 520, 1.0, 'DIRECT')
        place(c, text_img('price (NAV) per unit today', 'osw5', 34, GREY), 540, 870, pp(t, tsh, 0.3, 1.4))
    src(c, t, 'Our maths: 0.61% of ₹10 lakh. NAVs: INDmoney, 9-11 Dec 2026.', T0 + 0.3, 1660, GREY, 24)
    src(c, t, 'Past data, not a prediction. Same fund, same start, different costs.', T0 + 0.3, 1705, GREY, 24)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    tl = at(i, 'read the label', -0.3); tb = at(i, 'pick the basket', -0.2); ta = at(i, 'If you pay', -0.3); tg = at(i, 'make sure', -0.2)
    tc = VO[i] + DURS[i] + 0.1
    if t < tc:
        thatha(c, t, 540, 1150, 'happy', 1 if t > tl else 0, 0.75)
        place(c, label('YAANAI THATHA', BLUE), 540, 1530, 1.2 * pp(t, T0 + 0.2), -2)
        if t > tl:
            p = pp(t, tl, 0.4, 1.3); place(c, card_box(940, 420, YEL), 540, 480, p, -1)
            if p > 0.6:
                place(c, text_img('Read the label', 'pf', 64, INK), 540, 360)
                if t > tb: place(c, text_img('before you pick the basket.', 'pfi', 50, GREY), 540, 440)
                if t > ta:
                    s_, a = slam(t, tg if t > tg else ta); place(c, stamp_c('PAY FOR ADVICE? GET ADVICE.', ACC, 56, -3, 91), 540, 590, s_, 0, a)
    else:
        SS.cheat_sheet(c, t, tc, 'KAADU BANK · EP 4', [
            ('SAME FUND', '2 PLANS', NAVY), ('DIRECT TER', '0.69% / YR', GRN), ('REGULAR TER', '1.30% / YR', RED),
            ('THE GAP', '₹6,100/YR PER ₹10L', ORG), ('RULE', 'READ THE LABEL', ACC)], y0=240)
        aandhai(c, t, 230, 1540, 'calm', 0.28); thatha(c, t, 830, 1560, 'happy', 1, 0.3)
        src(c, t, 'Source: INDmoney (Dec 2026); gap maths ours', tc + 0.4, 1710, GREY, 24)


def s10(c, t):
    i = 9; T0 = STARTS[i]
    SS.send_frame(c, t, T0 + 0.05, "your 'someone said so' friend", y=360)
    ts = at(i, 'Save this', -0.3)
    if t > ts:
        p = pp(t, ts, 0.4, 1.8); bob = math.sin((t - ts) * 7) * 8 * math.exp(-(t - ts) * 0.8)
        place(c, SS.bookmark_icon(100), 340, 640 + bob, p, -8)
        place(c, text_img('SAVE THIS', 'anton', 84, CREAM), 590, 640, p)
    tfo = at(i, 'follow', -0.2)
    if t > tfo:
        q = prog(t, tfo, 0.35); place(c, follow_btn(), 540, 800, 0.5 + 0.5 * eback(q), 0, clamp(q * 3))
    te = at(i, 'episode five', -0.3)
    if t > te:
        p = pp(t, te, 0.4, 1.3); place(c, card_box(800, 330, (255, 246, 214)), 600, 1170, p, 1.5)
        if p > 0.6:
            place(c, text_img('NEXT · EPISODE 5', 'osw5', 40, GREY), 640, 1060)
            place(c, text_img("MANI'S MARGIN CALL", 'anton', 72, RED), 640, 1150)
            place(c, text_img('(a leverage story)', 'mark', 40, ACC), 640, 1240, 1, -1)
        mani(c, t, 170, 1190, 'wow', 'head', 0.3 * p)
    for k, ln in enumerate(['Data: INDmoney (Dec 2026). Fund named only as an example.',
                            'Fictional characters. Real numbers; gap maths ours.',
                            'No buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 21, (210, 204, 192), 540, 1560 + k * 38, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

# camera move per scene: (kind, strength)
CAMS = ['crash', 'pullout', 'track', 'dutch', 'shake', 'tilt', 'crash', 'pushin', 'pushin', 'whip']


def SLAMS():
    return [0.0, at(0, 'two prices', -0.3), at(1, 'episode four', -0.25), at(2, 'two baskets', -0.2), at(2, 'very same nuts', -0.2), at(3, 'tiny label', -0.2),
            STARTS[4] + 0.08, at(4, 'every single year', -0.3), at(4, 'skips', -0.2), at(6, 'Same fund', -0.2), at(8, 'make sure', -0.2)] + [STARTS[k] + 0.05 for k in (1, 2, 5, 6, 7)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('KAADU BANK · EP 4', 'type', 30, ACC if not dark else YEL, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
