"""Kaadu Bank Ep 5 (Animal Friday) - Mani's Margin Call: leverage in F&O (SEBI FY26 study, Aug 2026). Paper Vox v2 + camera moves."""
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
SH = ROOT + os.environ.get('LDIR', 'kaadu5') + '/'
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
ACC = (140, 28, 50)  # theme maroon (HK.THEME_ACCENT['maroon'])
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




# ---------------- Ep 5 helpers ----------------
def arrow(c, x, y0, y1, col, w=26, head=70):
    """vertical arrow from y0 to y1 (up if y1<y0)"""
    d = ImageDraw.Draw(c); s = -1 if y1 < y0 else 1
    d.line((x, y0, x, y1 - s * head * 0.6), fill=INK, width=w + 12); d.line((x, y0, x, y1 - s * head * 0.6), fill=col, width=w)
    d.polygon([(x - head * 0.8, y1 - s * head), (x + head * 0.8, y1 - s * head), (x, y1)], fill=col, outline=INK, width=6)


@functools.lru_cache(None)
def stall_sign(txt='10× NUT DEAL', sub='put down 10 · play with 100'):
    w, h = 820, 300; im = Image.new('RGBA', (w + 20, h + 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in (120, w - 120): d.line((x, h, x, h + 130), fill=INK, width=16); d.line((x, h, x, h + 130), fill=BARK, width=8)
    d.rounded_rectangle((14, 14, w + 14, h + 14), 30, fill=INK)
    d.rounded_rectangle((0, 0, w, h), 30, fill=(255, 214, 80), outline=INK, width=8)
    a = text_img(txt, 'anton', 120, ACC); im.alpha_composite(a, (w // 2 - a.size[0] // 2, 40))
    b = text_img(sub, 'mark', 46, INK); im.alpha_composite(b, (w // 2 - b.size[0] // 2, 200))
    return im


def awning(c, y=330):
    d = ImageDraw.Draw(c)
    for k in range(9):
        col = ACC if k % 2 == 0 else CREAM
        d.polygon([(60 + k * 107, y), (167 + k * 107, y), (167 + k * 107, y + 70), (60 + k * 107, y + 70)], fill=col, outline=INK)
        d.chord((60 + k * 107, y + 30, 167 + k * 107, y + 110), 0, 180, fill=col, outline=INK, width=5)
    d.line((60, y, 1023, y), fill=INK, width=8)


def nut_count(c, t, x, y, n, col=INK, size=90, lab='NUTS'):
    place(c, text_img(f'{int(round(n))}', 'anton', size, col), x, y)
    place(c, text_img(lab, 'osw5', 36, GREY), x, y + size * 0.75)


def ring(c, t, t0, x, y):
    """phone-style alarm rings"""
    if t < t0: return
    q = ((t - t0) * 1.6) % 1; d = ImageDraw.Draw(c)
    for k in range(3):
        r = 60 + 140 * q + k * 34
        d.arc((x - r, y - r, x + r, y + r), 200, 340, fill=RED, width=9)
        d.arc((x - r, y - r, x + r, y + r), 20, 160, fill=RED, width=9)


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    tb = at(i, 'borrow', -0.2); td = at(i, 'small dip', -0.3); tw = at(i, 'wiped out', -0.2); tm = at(i, 'Mani', -0.2)
    s0, a0 = slam(t, 0.0)
    place(c, text_img('NEVER BORROW', 'anton', 118, INK), 540, 240, s0, -2, a0)
    place(c, text_img('TO BET', 'anton', 118, ACC), 540, 385, s0, 2, a0)
    # moving chart from frame 0: price falls 10%
    axes(c, 140, 520, 940, 940)
    pts = [(140 + k * 80, 600 + (0 if k < 5 else (k - 4) * 55) + 18 * math.sin(k * 1.7)) for k in range(11)]
    tip = price_line(c, t + 0.5, 0.0, max(0.8, td + 1.1), pts, RED, 12)
    pct = SS.roll_number(t, 0.0, max(0.6, td + 0.4), 2, 10)
    place(c, card_box(300, 140, (255, 236, 230)), 790, 560, pp(t, 0.0, 0.3, 1.5), 4)
    place(c, text_img(f'−{pct:.0f}%', 'anton', 96, RED), 790, 560, pp(t, 0.0, 0.3, 1.5), 4)
    place(c, text_img('price (illustration)', 'type', 24, GREY), 540, 975)
    # Mani + his nut pile that vanishes
    n = 10 if t < tw else max(0, 10 - (t - tw) * 18)
    mani(c, t, 300, 1290, 'happy' if t < td else ('cry' if t > tw else 'wow'), 'head' if t > td else 'both_up', 0.42)
    if n >= 1: place(c, nut_pile(int(n), 360), 760, 1310, 0.8)
    if t > tw:
        s_, a = slam(t, tw); place(c, stamp_c('WIPED OUT', RED, 120, -6, 12), 700, 1250, s_, 0, a)
    if t > tm:
        place(c, label('KAADU BANK · EPISODE 5', ACC), 540, 1700, 0.9 * pp(t, tm), 1)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, K.bank(), 540, 560, 0.85 * pp(t, T0, 0.45, 1.3))
    te = at(i, 'episode five', -0.25)
    if t > te:
        s_, a = slam(t, te); place(c, stamp_c('EPISODE 5', ACC, 90, -7, 21), 790, 300, s_, 0, a)
    tl = at(i, 'Last week', -0.3); tg = at(i, 'grow faster', -0.4)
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
            place(c, basket('REGULAR', True, 10), 300, 1190, 0.5, -3)
            place(c, basket('DIRECT', False, 10), 780, 1190, 0.5, 3)
            aandhai(c, t, 560, 1360, 'calm', 0.3)
            place(c, magnifier(70), 700 + math.sin(t * 3) * 30, 1330, 0.7)
            mani(c, t, 330, 1400, 'wow', 'head', 0.26)
            place(c, label('EP 4 · AANDHAI READ THE LABEL', NAVY), 540, 1580, 0.8 * pp(t, tl + 0.6), -1)
    else:
        mani(c, t, 380, 1300, 'happy', 'both_up', 0.42)
        place(c, nut_pile(10, 360), 780, 1330, 0.8 * pp(t, tg, 0.3, 1.5))
        g = SS.roll_number(t, tg, 0.8, 0, 1)
        d = ImageDraw.Draw(c); ah = 360 * g
        d.line((780, 1180, 780, 1180 - ah), fill=INK, width=26); d.line((780, 1180, 780, 1180 - ah), fill=ORG, width=14)
        if g > 0.9: d.polygon([(730, 1180 - ah + 10), (830, 1180 - ah + 10), (780, 1180 - ah - 70)], fill=ORG, outline=INK)
        place(c, label('NOW: GROW FASTER?', ORG), 540, 1600, 0.9 * pp(t, tg + 0.1), -1)
        place(c, qmark(ORG), 960, 1000 + math.sin(t * 7) * 12, 0.3 * pp(t, tg + 0.2), 8)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    ts = at(i, 'new stall', -0.2); tdl = at(i, 'deal', -0.2); tp = at(i, 'Put down', -0.2); tpl = at(i, 'play with', -0.2)
    awning(c, 200)
    place(c, stall_sign(), 540, 560, pp(t, ts, 0.45, 1.4), math.sin(t * 2) * 1.5)
    if t > tdl:
        s_, a = slam(t, tdl); place(c, stamp_c('NEW!', RED, 80, 10, 31), 900, 400, s_, 0, a)
    # 10 own nuts -> 100 nuts to play with
    if t > tp:
        p = pp(t, tp, 0.35, 1.5)
        place(c, card_box(380, 420, (232, 246, 232)), 250, 1130, p, -2)
        if p > 0.6:
            place(c, nut_pile(10, 300), 250, 1080, 0.8)
            nut_count(c, t, 250, 1250, 10, GRN, 80, "MANI'S OWN")
    if t > tpl:
        p = pp(t, tpl, 0.35, 1.5)
        arrow_x = 540; d = ImageDraw.Draw(c)
        d.line((450, 1130, 450 + 160 * p, 1130), fill=INK, width=20)
        d.polygon([(450 + 160 * p, 1095), (450 + 160 * p, 1165), (500 + 160 * p, 1130)], fill=INK)
        place(c, card_box(400, 420, (255, 236, 230)), 830, 1130, p, 2)
        if p > 0.6:
            v = SS.roll_number(t, tpl, 0.8, 10, 100)
            place(c, nut_pile(min(40, int(v / 2.5)), 360), 830, 1060, 0.85)
            nut_count(c, t, 830, 1250, v, RED, 80, 'IN PLAY')
        s_, a = slam(t, tpl + 0.6); place(c, stamp_c('10× LEVERAGE', ACC, 90, -3, 32), 540, 1470, s_, 0, a) if t > tpl + 0.6 else None
    mani(c, t, 130, 1610, 'wow', 'down', 0.22)
    src(c, t, 'Illustration: 10 nuts of margin controls 100 nuts of position.', T0 + 0.3, 1690, GREY, 24)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    tp = at(i, 'Ten times the profit', -0.2); tk = at(i, 'Kili', -0.2)
    words_line(c, t, [("10×", ACC, T0 + 0.05), ("NUTS", INK, T0 + 0.25)], 'anton', 130, 250, key='tn')
    if t > tp:
        words_line(c, t, [("10×", GRN, tp), ("PROFIT?!", GRN, tp + 0.2)], 'anton', 130, 400, key='tp')
    # dream bubble with a giant pile
    if t > tp:
        p = pp(t, tp + 0.2, 0.4, 1.4); d = ImageDraw.Draw(c)
        for k, (x, y, r) in enumerate([(420, 1000, 16), (460, 930, 26)]):
            d.ellipse((x - r * p, y - r * p, x + r * p, y + r * p), fill=SOFT, outline=INK, width=5)
        place(c, card_box(620, 360, SOFT), 660, 700, p, 0)
        if p > 0.6:
            place(c, nut_pile(40, 520), 660, 650, 0.6)
            place(c, text_img('1,000 NUTS?!', 'anton', 64, GRN), 660, 820)
    mani(c, t, 300, 1210, 'happy', 'both_up', 0.4)
    if t > tk:
        kili(c, t, 800, 1260, 'happy', True, 0.4 * pp(t, tk, 0.35, 1.5))
        place(c, bubble('GO GO GO!', 420, 140, RED), 790, 970, pp(t, tk + 0.15, 0.3, 1.6))
    place(c, label('MANI DREAMS BIG', ORG), 540, 1600, 0.85 * pp(t, T0 + 0.3), -2)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    if t - T0 < 0.3: c.alpha_composite(Image.new('RGBA', c.size, (255, 214, 51, int(200 * (1 - (t - T0) / 0.3)))))
    s_, a = slam(t, T0 + 0.08); place(c, stamp_c('BUT WAIT', RED, 110, -6, 51), 540, 230, s_, 0, a)
    tf = at(i, 'fine print', -0.3); tb = at(i, 'both ways', -0.4)
    aandhai(c, t, 260, 1350, 'calm', 0.45)
    p = pp(t, min(tf, T0 + 0.6), 0.35, 1.5)
    place(c, card_box(620, 420, CREAM), 640, 640, p, -2)
    if p > 0.6:
        place(c, text_img('THE FINE PRINT', 'anton', 64, INK), 640, 500, 1, -2)
        for k, ln in enumerate(['Your 10 nuts are the margin.', 'Price up 10%:  +10 nuts', 'Price down 10%:  -10 nuts', 'Margin falls short? Pay in,', 'or we sell your position.']):
            place(c, text_img(ln, 'type', 30, RED if 'down' in ln or 'sell' in ln else GREY), 640, 575 + k * 48, 1, -2)
    place(c, magnifier(80), 900 + math.sin(t * 3) * 40, 880, 0.9 * pp(t, tf + 0.2, 0.3, 1.5), 0)
    if t > tb:
        q = eo(clamp((t - tb) / 0.6))
        arrow(c, 620, 1400, 1400 - 300 * q, GRN); arrow(c, 860, 1100, 1100 + 300 * q, RED)
        place(c, text_img('×10', 'anton', 70, GRN), 620, 1460); place(c, text_img('×10', 'anton', 70, RED), 860, 1040)
        s_, a = slam(t, tb + 0.2); place(c, stamp_c('WORKS BOTH WAYS', ACC, 70, -4, 52), 640, 1600, s_, 0, a)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    td = at(i, 'dips', -0.3); tg = at(i, 'ten nuts gone', -0.3); to = at(i, "Mani's own", -0.3)
    tm = at(i, 'Margin call', -0.25); tpay = at(i, 'Pay more', -0.2); ts = at(i, 'sells him out', -0.3)
    place_text(c, 'NEXT MORNING', 'anton', 90, INK, 540, 210, t, 'nm', T0 + 0.05, 'pop')
    if t < tm:
        axes(c, 140, 330, 940, 760)
        pts = [(140 + k * 100, 420 + 10 * math.sin(k * 2.1)) for k in range(4)] + [(140 + k * 100, 420 + (k - 3) * 85) for k in range(4, 9)]
        tip = price_line(c, t, td, 1.4, pts, RED, 12)
        v = SS.roll_number(t, td, 1.4, 0, 10) if t > td else 0
        place(c, card_box(260, 120, (255, 236, 230)), 800, 400, pp(t, td, 0.3, 1.5), 4)
        place(c, text_img(f'−{v:.0f}%', 'anton', 84, RED), 800, 400, pp(t, td, 0.3, 1.5), 4)
        place(c, text_img('nut price (illustration)', 'type', 24, GREY), 540, 795)
        if t > tg:
            p = pp(t, tg, 0.35, 1.4); place(c, card_box(940, 150, YEL), 540, 950, p, -1)
            place(c, text_img('100 nuts × 10% = 10 nuts gone', 'anton', 66, INK), 540, 950, p, -1)
        # Mani's own nut stack drains
        own = 10 if t < to else max(0, 10 - (t - to) * 12)
        mani(c, t, 280, 1330, 'wow' if t > td else 'happy', 'head' if t > to else 'down', 0.38)
        if own >= 1: place(c, nut_pile(int(own), 340), 760, 1300, 0.8)
        nut_count(c, t, 760, 1470, own, GRN if own > 5 else RED, 80, "MANI'S OWN NUTS")
        if t > to:
            for k in range(6): flying_nut(c, t, to + k * 0.12, (760, 1300), (1100, 1000), 0.5)
    else:
        if t - tm < 0.25: c.alpha_composite(Image.new('RGBA', c.size, (220, 40, 50, int(150 * (1 - (t - tm) / 0.25)))))
        ring(c, t, tm, 540, 620)
        s_, a = slam(t, tm); place(c, stamp_c('MARGIN CALL!', RED, 130, -5, 61), 540, 620, s_, 0, a)
        mani(c, t + 0.1 * math.sin(t * 40), 540, 1050, 'cry', 'head', 0.42)
        if t > tpay:
            place(c, tag_card('OPTION 1', 'PAY IN', ORG, 420, 260, (255, 244, 220)), 290, 1450, pp(t, tpay, 0.35, 1.5), -4)
        if t > ts:
            place(c, tag_card('OPTION 2', 'SOLD', RED, 420, 260, (255, 236, 230)), 790, 1450, pp(t, ts, 0.35, 1.5), 4)
        src(c, t, 'Illustration of a margin call, not real prices.', tm, 1690, GREY, 24)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    tj = at(i, 'jungle story', -0.3); tsb = at(i, 'SEBI', -0.2); te = at(i, 'every futures', -0.2); ty = at(i, 'year to March', -0.3)
    words_line(c, t, [("ONLY", INK, T0 + 0.05), ("A", INK, T0 + 0.15), ("JUNGLE", GRN, T0 + 0.25), ("STORY?", INK, tj)], 'anton', 110, 240, key='js')
    place(c, qmark(ACC), 900, 470 + math.sin(t * 7) * 12, 0.35 * pp(t, tj), 8)
    mani(c, t, 200, 560, 'sad', 'down', 0.22)
    if t > tsb:
        p = pp(t, tsb, 0.45, 1.3); place(c, card_box(860, 820, SOFT), 540, 1130, p, -1.5)
        if p > 0.6:
            place(c, text_img('SEBI STUDY', 'anton', 110, NAVY), 540, 820, 1, -1.5)
            place(c, text_img('individual traders in', 'mark', 48, INK), 540, 930, 1, -1.5)
            place(c, text_img('equity futures & options', 'mark', 48, INK), 540, 990, 1, -1.5)
            d = ImageDraw.Draw(c)
            for k in range(5): d.line((200, 1080 + k * 40, 880 - (k % 2) * 140, 1080 + k * 40), fill=(210, 204, 192), width=8)
    if t > te:
        s_, a = slam(t, te); place(c, stamp_c('EVERY TRADER', RED, 80, -6, 71), 540, 1330, s_, 0, a)
    if t > ty:
        place(c, label('FY26 · APR 2025 – MAR 2026', ACC), 540, 1470, 0.9 * pp(t, ty), 1)
    src(c, t, 'Source: SEBI study on equity derivatives traders, FY26, released Aug 2026', tsb, 1660, GREY, 24)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    t88 = T0 + 0.1; t91 = at(i, 'Ninety one', -0.3); tfu = at(i, 'Even in futures', -0.3); tl = at(i, 'under one lakh', -0.3); t70 = at(i, 'seventy percent', -0.3)
    p = pp(t, t88, 0.35, 1.4); place(c, card_box(940, 280, (255, 236, 230)), 540, 330, p, -1)
    if p > 0.6:
        v = SS.roll_number(t, t88, 1.4, 0, 87.7)
        place(c, text_img(f'{v:.1f}%', 'anton', 150, RED), 360, 320)
        place(c, text_img('LOST', 'anton', 70, INK), 770, 290); place(c, text_img('MONEY', 'anton', 70, INK), 770, 360)
    if t > t91:
        p = pp(t, t91, 0.35, 1.4); place(c, card_box(940, 200, YEL), 540, 600, p, 1)
        if p > 0.6:
            v = SS.roll_number(t, t91, 1.6, 0, 91685)
            place(c, text_img(f'₹{int(v):,} CRORE LOST', 'anton', 84, INK), 540, 600)
    if t > tfu:
        place(c, text_img('FUTURES TRADERS', 'osw5', 44, GREY), 540, 780, pp(t, tfu, 0.3, 1.4))
        for k in range(3):
            tk = tfu + 0.2 + k * 0.18
            if t > tk: place(c, person(RED if k < 2 else GRN), 230 + k * 140, 920, pp(t, tk, 0.3, 1.8))
        if t > tfu + 0.8: place(c, text_img('ABOUT 2 IN 3 LOST', 'anton', 60, RED), 770, 920, pp(t, tfu + 0.8, 0.3, 1.5), -3)
    if t > tl:
        p = pp(t, tl, 0.35, 1.4); place(c, card_box(940, 420, SOFT), 540, 1300, p, -1)
        if p > 0.6:
            place(c, text_img('TRADERS WITH UNDER ₹1 LAKH IN STOCKS', 'osw5', 40, INK), 540, 1140)
            q = eo(clamp((t - t70) / 1.2)) if t > t70 else 0
            d = ImageDraw.Draw(c); x0, x1 = 130, 950
            d.rectangle((x0, 1220, x1, 1320), fill=(232, 226, 214), outline=INK, width=6)
            if q > 0: d.rectangle((x0, 1220, x0 + (x1 - x0) * 0.70 * q, 1320), fill=RED, outline=INK, width=6)
            place(c, text_img(f'{int(70 * q)}% OF ALL LOSSES', 'anton', 72, RED), 540, 1400)
    src(c, t, 'Source: SEBI FY26 equity derivatives study, via Business Today, 21 Aug 2026.', T0 + 0.3, 1640, GREY, 23)
    src(c, t, 'Individual traders, Apr 2025 – Mar 2026. Past data, not a prediction.', T0 + 0.3, 1685, GREY, 23)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    tn = at(i, 'never bet', -0.3); th = at(i, "don't have", -0.2); tbn = at(i, 'Borrowed nuts', -0.3); tbig = at(i, 'falls big', -0.2)
    tc = VO[i] + DURS[i] + 0.1
    if t < tc:
        thatha(c, t, 540, 1150, 'happy', 1 if t > tn else 0, 0.75)
        place(c, label('YAANAI THATHA', BLUE), 540, 1530, 1.2 * pp(t, T0 + 0.2), -2)
        if t > tn:
            p = pp(t, tn, 0.4, 1.3); place(c, card_box(940, 420, YEL), 540, 480, p, -1)
            if p > 0.6:
                place(c, text_img('Never bet nuts', 'pf', 70, INK), 540, 360)
                if t > th: place(c, text_img("you don't have.", 'pfi', 58, GREY), 540, 445)
                if t > tbn:
                    s_, a = slam(t, tbig if t > tbig else tbn); place(c, stamp_c('BORROWED = SMALL FALLS GET BIG', ACC, 50, -3, 91), 540, 590, s_, 0, a)
    else:
        SS.cheat_sheet(c, t, tc, 'KAADU BANK · EP 5', [
            ('YOUR NUTS', '10', GRN), ('IN PLAY (10×)', '100', ORG), ('10% DIP', 'ALL 10 GONE', RED),
            ('SEBI FY26 F&O', '87.7% LOST', NAVY), ('RULE', 'NEVER BORROW TO BET', ACC)], y0=240)
        mani(c, t, 230, 1540, 'sad', 'down', 0.26); thatha(c, t, 830, 1560, 'happy', 1, 0.3)
        src(c, t, 'Leverage maths: illustration. Data: SEBI FY26 study (Aug 2026)', tc + 0.4, 1710, GREY, 24)


def s10(c, t):
    i = 9; T0 = STARTS[i]
    SS.send_frame(c, t, T0 + 0.05, "your 'lakh by Friday' friend", y=360)
    ts = at(i, 'Save this', -0.3)
    if t > ts:
        p = pp(t, ts, 0.4, 1.8); bob = math.sin((t - ts) * 7) * 8 * math.exp(-(t - ts) * 0.8)
        place(c, SS.bookmark_icon(100), 340, 640 + bob, p, -8)
        place(c, text_img('SAVE THIS', 'anton', 84, CREAM), 590, 640, p)
    tfo = at(i, 'follow', -0.2)
    if t > tfo:
        q = prog(t, tfo, 0.35); place(c, follow_btn(), 540, 800, 0.5 + 0.5 * eback(q), 0, clamp(q * 3))
    te = at(i, 'episode six', -0.3)
    if t > te:
        p = pp(t, te, 0.4, 1.3); place(c, card_box(800, 330, (255, 246, 214)), 600, 1170, p, 1.5)
        if p > 0.6:
            place(c, text_img('NEXT · EPISODE 6', 'osw5', 40, GREY), 640, 1060)
            place(c, text_img("THE PEACOCK'S", 'anton', 66, ACC), 640, 1140)
            place(c, text_img('EMI FEATHERS', 'anton', 66, ACC), 640, 1215)
        mani(c, t, 170, 1190, 'wow', 'head', 0.3 * p)
    for k, ln in enumerate(['Data: SEBI FY26 F&O study (Aug 2026). Leverage maths: illustration.',
                            'Fictional characters. Real numbers.',
                            'No buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 21, (210, 204, 192), 540, 1560 + k * 38, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

# camera move per scene: (kind, strength)
CAMS = ['crash', 'pullout', 'track', 'pushin', 'dutch', 'shake', 'tilt', 'crash', 'pushin', 'whip']


def SLAMS():
    return [0.0, at(0, 'wiped out', -0.2), at(1, 'episode five', -0.25), at(2, 'deal', -0.2), at(2, 'play with', 0.4),
            STARTS[4] + 0.08, at(4, 'both ways', -0.2), at(5, 'Margin call', -0.25), at(6, 'every futures', -0.2), at(8, 'falls big', -0.2)] + [STARTS[k] + 0.05 for k in (1, 2, 5, 6, 7)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('KAADU BANK · EP 5', 'type', 30, ACC if not dark else YEL, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
