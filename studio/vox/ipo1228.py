"""IPOs this week 28-30 Dec 2026: Oswal Cables, Shriram Food Industry, Transline Technologies (PCJ collage style, male VO)"""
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
import defence as DF

SH = ROOT + _os.environ.get('LDIR', 'ipo1228') + '/'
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
PUR = (110, 60, 150); PINK = (225, 90, 140)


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


def clip(hp, head, top, sub):
    w, h = 880, 360
    im = torn_rect(w, h, (234, 228, 212), seed=7, jag=12)
    d = ImageDraw.Draw(im)
    mt = text_img(top, 'pf', 30, INK, 3); im.alpha_composite(mt, (w // 2 - mt.size[0] // 2, 14))
    d.line((40, 66, w - 40, 66), fill=INK, width=3); d.line((40, 72, w - 40, 72), fill=INK, width=1)
    st = text_img(sub, 'type', 22, (90, 85, 80), 2); im.alpha_composite(st, (w // 2 - st.size[0] // 2, 78))
    fs = min(104, int(100 * 780 / max(1, text_w(head, 'pf', 100))))
    hl = text_img(head, 'pf', fs, INK)
    hx, hy = w // 2 - hl.size[0] // 2, 112 + (104 - fs) // 2
    if hp > 0: highlight(im, hx + 14, hy + 46 * fs / 104, hx + hl.size[0] - 14, hy + hl.size[1] - 6, hp, seed=11, alpha=225)
    im.alpha_composite(hl, (hx, hy))
    r = random.Random(4)
    for col in range(3):
        x0 = 44 + col * 270
        for k in range(4):
            y = 272 + k * 18; ln = r.uniform(170, 240) if k < 3 else r.uniform(80, 150)
            d.line((x0, y, x0 + ln, y), fill=(160, 152, 140), width=7)
    return cutout(im, border=0, shadow=0.36, blur=10, off=(8, 14))


def lot_tag(c, t, t0, key):
    if t < t0: return
    I = IPOS[key]; q = pp(t, t0, 0.4)
    place(c, label('MIN. LOT: ' + I['lot'].replace(' sh', ' SHARES').upper(), INK), 540, 1100, q, -1.5)
    place(c, label('LISTS ' + I['lists'] + ' (TENTATIVE)', I['col'] if key != 'SW' else PUR), 540, 1220, pp(t, t0 + 0.4), 1.5)

# ---- regional map (India + Gulf) ----
RL0, RL1, RA0, RA1 = 50.0, 98.0, 5.0, 37.5
RW = 900; RH = int(RW * (RA1 - RA0) / (RL1 - RL0) * 1.08)


def rproj(lon, lat):
    return (lon - RL0) / (RL1 - RL0) * RW, (RA1 - lat) / (RA1 - RA0) * RH


@functools.lru_cache(maxsize=4)
def rmap(hi='India'):
    d = json.load(open(ROOT + 'tvs/world.geojson'))
    S_ = 2; im = Image.new('RGBA', (RW * S_, RH * S_), SOFT + (255,)); dr = ImageDraw.Draw(im)
    for f in d['features']:
        nm = f['properties']['NAME']; g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        lit = nm in hi.split('|')
        col = (255, 176, 90) if nm == 'India' else ((255, 214, 120) if lit else (222, 215, 200))
        for poly in polys:
            P = [tuple(v * S_ for v in rproj(x, y)) for x, y in poly[0]]
            if len(P) < 3: continue
            dr.polygon(P, fill=col); dr.line(P + [P[0]], fill=INK if (lit or nm == 'India') else (160, 150, 136), width=4 if (lit or nm == 'India') else 2)
    im = im.resize((RW, RH), Image.LANCZOS)
    return cutout(im, border=10, shadow=0.32)


def map_scene(c, t, t0, pins, cy=1080, hi='India', arc=None):
    """pins: [(label, lon, lat, colour, (dx,dy), t_pin)]"""
    if t < t0: return
    p = prog(t, t0, 0.45); oy = cy + (1 - eo(p)) * 500
    place(c, rmap(hi), 540, oy, 0.92, -0.8, clamp(p * 3))
    if p < 0.7: return
    d = ImageDraw.Draw(c); s = 0.92
    def xy(lon, lat):
        x, y = rproj(lon, lat); return 540 + (x - RW / 2) * s, oy + (y - RH / 2) * s
    if arc:
        (a_lon, a_lat), (b_lon, b_lat), ta, col = arc
        if t > ta:
            pts = DF.arc_pts(xy(a_lon, a_lat), xy(b_lon, b_lat))
            m = max(2, int(len(pts) * eio(prog(t, ta, 0.7)))); stroke(c, pts[:m], 6, col)
    for nm, lon, lat, col, off, tk in pins:
        if t < tk: continue
        x, y = xy(lon, lat); pr = eback(prog(t, tk, 0.3)); rr = 15 * pr
        pul = 1 + 0.2 * math.sin((t - tk) * 6)
        d.ellipse((x - rr * pul, y - rr * pul, x + rr * pul, y + rr * pul), fill=col, outline=INK, width=4)
        place(c, label(nm, col), x + off[0], y + off[1], 0.62 * pr, -2)

# ---- product icons (drawn, no logos) ----
@functools.lru_cache(None)
def icon(kind, col=None):
    S_ = 2; w = h = 200 * S_; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    L = 6 * S_
    if kind in ('diaper', 'adult'):
        k = 1.0 if kind == 'diaper' else 1.15
        body = [(40, 50), (160, 50), (150, 100), (125, 160), (75, 160), (50, 100)]
        P = [(100 + (x - 100) * k * S_ / S_ * 1, 100 + (y - 100) * k) for x, y in body]
        P = [(x * S_, y * S_) for x, y in P]
        d.polygon(P, fill=(250, 250, 255), outline=INK); d.line(P + [P[0]], fill=INK, width=L)
        tc = col or (120, 180, 240)
        for sx in (-1, 1):
            x0 = 100 + sx * 62 * k
            d.rounded_rectangle(((min(x0, x0 + sx * 26)) * S_, 52 * S_, (max(x0, x0 + sx * 26)) * S_, 74 * S_), 6 * S_, fill=tc, outline=INK, width=4 * S_)
        d.arc((70 * S_, 60 * S_, 130 * S_, 100 * S_), 20, 160, fill=tc, width=5 * S_)
    elif kind == 'pad':
        d.rounded_rectangle((70 * S_, 30 * S_, 130 * S_, 170 * S_), 30 * S_, fill=(255, 236, 244), outline=INK, width=L)
        d.rounded_rectangle((40 * S_, 80 * S_, 160 * S_, 120 * S_), 14 * S_, fill=(255, 236, 244), outline=INK, width=L)
        d.rounded_rectangle((76 * S_, 40 * S_, 124 * S_, 160 * S_), 24 * S_, fill=PINK)
    elif kind == 'tyre':
        d.ellipse((20 * S_, 20 * S_, 180 * S_, 180 * S_), fill=(40, 38, 36), outline=INK, width=L)
        for a in range(0, 360, 20):
            r0, r1 = 72, 80
            x0, y0 = 100 + r0 * math.cos(math.radians(a)), 100 + r0 * math.sin(math.radians(a))
            x1, y1 = 100 + r1 * math.cos(math.radians(a + 6)), 100 + r1 * math.sin(math.radians(a + 6))
            d.line((x0 * S_, y0 * S_, x1 * S_, y1 * S_), fill=(110, 104, 98), width=4 * S_)
        d.ellipse((62 * S_, 62 * S_, 138 * S_, 138 * S_), fill=(200, 196, 190), outline=INK, width=L)
        d.ellipse((90 * S_, 90 * S_, 110 * S_, 110 * S_), fill=INK)
    elif kind == 'tube':
        d.ellipse((20 * S_, 20 * S_, 180 * S_, 180 * S_), fill=(180, 40, 40), outline=INK, width=L)
        d.ellipse((52 * S_, 52 * S_, 148 * S_, 148 * S_), fill=(0, 0, 0, 0), outline=INK, width=L)
        d.arc((30 * S_, 30 * S_, 170 * S_, 170 * S_), 200, 260, fill=(240, 120, 110), width=6 * S_)
        d.rectangle((96 * S_, 150 * S_, 106 * S_, 186 * S_), fill=(150, 150, 150), outline=INK, width=3 * S_)
    elif kind == 'flap':
        d.arc((20 * S_, 20 * S_, 180 * S_, 180 * S_), 0, 360, fill=(230, 120, 30), width=30 * S_)
        d.ellipse((20 * S_, 20 * S_, 180 * S_, 180 * S_), outline=INK, width=L)
        d.ellipse((50 * S_, 50 * S_, 150 * S_, 150 * S_), outline=INK, width=L)
    elif kind == 'gear':
        cx = cy = 100
        for a in range(0, 360, 45):
            x, y = cx + 72 * math.cos(math.radians(a)), cy + 72 * math.sin(math.radians(a))
            d.ellipse(((x - 18) * S_, (y - 18) * S_, (x + 18) * S_, (y + 18) * S_), fill=(140, 150, 160), outline=INK, width=4 * S_)
        d.ellipse((36 * S_, 36 * S_, 164 * S_, 164 * S_), fill=(140, 150, 160), outline=INK, width=L)
        d.ellipse((76 * S_, 76 * S_, 124 * S_, 124 * S_), fill=SOFT, outline=INK, width=L)
    elif kind == 'wrench':
        d.line((50 * S_, 150 * S_, 135 * S_, 65 * S_), fill=(150, 156, 165), width=26 * S_)
        d.ellipse((110 * S_, 30 * S_, 175 * S_, 95 * S_), fill=(150, 156, 165), outline=INK, width=L)
        d.polygon([(150 * S_, 30 * S_), (175 * S_, 55 * S_), (160 * S_, 62 * S_), (138 * S_, 42 * S_)], fill=SOFT)
        d.ellipse((38 * S_, 138 * S_, 64 * S_, 164 * S_), fill=INK)
    elif kind == 'beam':
        P = [(30, 40), (170, 40), (170, 64), (112, 64), (112, 136), (170, 136), (170, 160), (30, 160), (30, 136), (88, 136), (88, 64), (30, 64)]
        P = [(x * S_, y * S_) for x, y in P]
        d.polygon(P, fill=(120, 130, 145)); d.line(P + [P[0]], fill=INK, width=L)
    elif kind == 'factory':
        d.polygon([(20 * S_, 170 * S_), (20 * S_, 90 * S_), (70 * S_, 120 * S_), (70 * S_, 90 * S_), (120 * S_, 120 * S_), (120 * S_, 60 * S_), (150 * S_, 60 * S_), (150 * S_, 30 * S_), (172 * S_, 30 * S_), (180 * S_, 170 * S_)],
                  fill=(200, 190, 175), outline=INK, width=L)
        for x in (40, 85, 135):
            d.rectangle((x * S_, 135 * S_, (x + 20) * S_, 155 * S_), fill=YEL, outline=INK, width=3 * S_)
    return im.resize((200, 200), Image.LANCZOS)


def icon_row(c, t, items, y, size=0.9, gap=260):
    """items: [(kind, caption, t_k)]"""
    n = len(items); x0 = 540 - gap * (n - 1) / 2
    for k, (kind, cap, tk) in enumerate(items):
        if t < tk: continue
        q = pp(t, tk, 0.35); bob = 6 * math.sin((t - tk) * 3 + k)
        x = x0 + k * gap
        place(c, SS._card(220, 270), x, y + 20, q, (-2, 1.5, -1)[k % 3])
        place(c, icon(kind), x, y - 10 + bob, size * q, math.sin((t + k) * 1.3) * 3)
        if q > 0.6: place(c, text_img(cap, 'osw5', 32, INK), x, y + 118)


def fact_card(c, t, t0, key, rows, y=640, w=900):
    """IPO receipt: rows [(left, right, colour, t_k)]"""
    if t < t0: return
    q = pp(t, t0, 0.4, 1.2)
    h = 90 + 84 * len(rows)
    place(c, SS._card(w, h), 540, y + h / 2, q, -0.6)
    if q < 0.6: return
    d = ImageDraw.Draw(c)
    for k, (l, r, col, tk) in enumerate(rows):
        if t < tk: continue
        yy = y + 50 + 84 * k; a = clamp((t - tk) / 0.2)
        c.alpha_composite(text_img(l, 'osw5', 40, GREY), (540 - w // 2 + 50, int(yy)))
        rt = r(t) if callable(r) else r
        v = text_img(rt, 'anton', 56, col); place(c, v, 540 + w // 2 - 50 - v.size[0] / 2, yy + 26, 0.8 + 0.2 * eback(a))
        if k < len(rows) - 1: d.line((540 - w // 2 + 50, yy + 74, 540 + w // 2 - 50, yy + 74), fill=(220, 214, 200), width=2)


def counter(t, t0, v1, dur=1.0, fmt='₹{:,.0f} CR'):
    return lambda tt: fmt.format(v1 * eo(prog(tt, t0, dur)))

def send_frame(c, t, t0, who, y):
    if t < t0: return
    p = eback(prog(t, t0, 0.4), 1.3)
    place(c, SS._card(940, 230, YEL), 540, y, p, -1.5)
    if p > 0.6:
        place(c, text_img('SEND THIS TO', 'anton', 60, INK), 540, y - 50)
        place(c, text_img(who, 'mark', 44, NAVY), 540, y + 35, 1, -1)
    q = prog(t, t0 + 0.3, 1.1)
    if 0 < q < 1:
        x = 80 + 920 * eio(q); yy = y - 200 - 160 * math.sin(math.pi * q)
        place(c, SS.plane_icon(110), x, yy, 1, 15 - 30 * q)



def lot_tag(c, t, t0, key, y=1110):
    if t < t0: return
    I = IPOS[key]; q = pp(t, t0, 0.4)
    place(c, label('MIN. LOT: ' + I['lot'].replace(' sh', ' SHARES').upper(), INK), 540, y, q, -1.5)
    place(c, label('LISTS ' + I['lists'] + ' (TENTATIVE)', I['col']), 540, y + 120, pp(t, t0 + 0.4), 1.5)


@functools.lru_cache(None)
def icon2(kind):
    S_ = 2; w = h = 200 * S_; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    L = 6 * S_
    def R(*v): return tuple(x * S_ for x in v)
    if kind == 'wallet':
        d.rounded_rectangle(R(25, 55, 175, 160), 16 * S_, fill=(150, 90, 50), outline=INK, width=L)
        d.rounded_rectangle(R(40, 35, 160, 75), 8 * S_, fill=(120, 200, 140), outline=INK, width=4 * S_)
        d.rounded_rectangle(R(120, 90, 182, 128), 10 * S_, fill=(190, 120, 70), outline=INK, width=L)
        d.ellipse(R(138, 102, 152, 116), fill=YEL)
    elif kind == 'cap':
        d.polygon([R(100, 40), R(185, 80), R(100, 120), R(15, 80)], fill=(40, 40, 60), outline=INK)
        d.line([R(100, 40), R(185, 80), R(100, 120), R(15, 80), R(100, 40)], fill=INK, width=L)
        d.rounded_rectangle(R(55, 100, 145, 150), 10 * S_, fill=(40, 40, 60), outline=INK, width=L)
        d.line([R(160, 88), R(160, 150)], fill=YEL, width=5 * S_); d.ellipse(R(150, 145, 170, 165), fill=YEL, outline=INK, width=3 * S_)
    elif kind == 'shop':
        d.rectangle(R(30, 80, 170, 175), fill=(240, 226, 200), outline=INK, width=L)
        for k in range(5):
            d.rectangle(R(20 + k * 32, 45, 52 + k * 32, 85), fill=RED if k % 2 == 0 else CREAM, outline=INK, width=4 * S_)
        d.rectangle(R(80, 115, 120, 175), fill=(120, 80, 50), outline=INK, width=4 * S_)
        d.rectangle(R(40, 100, 70, 130), fill=(170, 210, 240), outline=INK, width=3 * S_)
        d.rectangle(R(130, 100, 160, 130), fill=(170, 210, 240), outline=INK, width=3 * S_)
    elif kind == 'truck':
        d.rectangle(R(15, 60, 125, 140), fill=(230, 160, 40), outline=INK, width=L)
        d.polygon([R(125, 85), R(165, 85), R(185, 115), R(185, 140), R(125, 140)], fill=(70, 120, 200), outline=INK)
        d.line([R(125, 85), R(165, 85), R(185, 115), R(185, 140), R(125, 140), R(125, 85)], fill=INK, width=L)
        d.polygon([R(135, 93), R(160, 93), R(172, 112), R(135, 112)], fill=(200, 230, 250))
        for x in (45, 150):
            d.ellipse(R(x - 20, 125, x + 20, 165), fill=(40, 38, 36), outline=INK, width=4 * S_); d.ellipse(R(x - 7, 138, x + 7, 152), fill=(200, 196, 190))
    elif kind == 'tractor':
        d.ellipse(R(15, 85, 105, 175), fill=(40, 38, 36), outline=INK, width=L); d.ellipse(R(45, 115, 75, 145), fill=YEL, outline=INK, width=4 * S_)
        d.ellipse(R(140, 130, 185, 175), fill=(40, 38, 36), outline=INK, width=L); d.ellipse(R(155, 145, 170, 160), fill=YEL)
        d.rectangle(R(60, 75, 175, 135), fill=(40, 150, 70), outline=INK, width=L)
        d.rectangle(R(65, 25, 115, 80), fill=(200, 230, 250), outline=INK, width=L)
        d.rectangle(R(150, 40, 160, 75), fill=(80, 80, 80), outline=INK, width=3 * S_)
    elif kind == 'bolt':
        d.rounded_rectangle(R(50, 30, 150, 175), 14 * S_, fill=(80, 200, 120), outline=INK, width=L)
        d.rectangle(R(80, 15, 120, 32), fill=INK)
        d.polygon([R(108, 50), R(70, 110), R(98, 110), R(88, 160), R(130, 95), R(102, 95)], fill=YEL, outline=INK)
    elif kind == 'digger':
        d.rectangle(R(20, 120, 120, 160), fill=(60, 60, 60), outline=INK, width=L)
        d.rectangle(R(30, 70, 100, 122), fill=(240, 180, 30), outline=INK, width=L)
        d.line([R(95, 85), R(150, 40), R(180, 110)], fill=(240, 180, 30), width=14 * S_)
        d.polygon([R(165, 105), R(195, 105), R(185, 140), R(160, 130)], fill=(120, 120, 120), outline=INK)
    elif kind == 'bank':
        d.polygon([R(100, 20), R(185, 65), R(15, 65)], fill=(220, 210, 190), outline=INK)
        d.line([R(100, 20), R(185, 65), R(15, 65), R(100, 20)], fill=INK, width=L)
        for x in (35, 75, 115, 155):
            d.rectangle(R(x - 8, 72, x + 18, 150), fill=CREAM, outline=INK, width=4 * S_)
        d.rectangle(R(15, 150, 185, 175), fill=(220, 210, 190), outline=INK, width=L)
        ti = text_img('₹', 'anton', 60 * S_, GOLD); im.alpha_composite(ti, (100 * S_ - ti.size[0] // 2, 22 * S_))
    return im.resize((200, 200), Image.LANCZOS)


def ic(kind):
    try: return icon2(kind)
    except Exception: return icon(kind)


def icon_row2(c, t, items, y, size=0.9, gap=260):
    n = len(items); x0 = 540 - gap * (n - 1) / 2
    for k, (kind, cap, tk) in enumerate(items):
        if t < tk: continue
        q = pp(t, tk, 0.35); bob = 6 * math.sin((t - tk) * 3 + k)
        x = x0 + k * gap
        place(c, SS._card(220, 270), x, y + 20, q, (-2, 1.5, -1)[k % 3])
        place(c, icon2(kind) if kind != 'gear' else icon('gear'), x, y - 10 + bob, size * q, math.sin((t + k) * 1.3) * 3)
        if q > 0.6: place(c, text_img(cap, 'osw5', 32, INK), x, y + 118)


def gear_img(r_out=260, teeth=18, col=(150, 158, 168)):
    S_ = 2; R0 = r_out * S_; sz = 2 * R0 + 20
    im = Image.new('RGBA', (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = cy = sz / 2
    P = []
    for k in range(teeth * 4):
        a = 2 * math.pi * k / (teeth * 4); rr = R0 if (k % 4) in (1, 2) else R0 * 0.86
        P.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(P, fill=col); d.line(P + [P[0]], fill=INK, width=8 * S_)
    d.ellipse((cx - R0 * 0.62, cy - R0 * 0.62, cx + R0 * 0.62, cy + R0 * 0.62), outline=(110, 116, 124), width=6 * S_)
    d.ellipse((cx - R0 * 0.22, cy - R0 * 0.22, cx + R0 * 0.22, cy + R0 * 0.22), fill=(60, 60, 64), outline=INK, width=6 * S_)
    return im.resize((sz // S_, sz // S_), Image.LANCZOS)


_GEAR = None


def big_gear():
    global _GEAR
    if _GEAR is None: _GEAR = gear_img()
    return _GEAR


def split_bar(c, t, tf, to, fresh, ofs, y0=420, y1=600, lf='FRESH: COMPANY GETS IT', lo='OFS: SELLERS GET IT'):
    d = ImageDraw.Draw(c); x0, x1 = 90, 990; split = x0 + (x1 - x0) * fresh / (fresh + ofs)
    if t > tf:
        q = eo(prog(t, tf, 0.7)); d.rounded_rectangle((x0, y0, x0 + (split - x0) * q, y1), 14, fill=GRN, outline=INK, width=5)
        if q > 0.5:
            place(c, text_img(f'₹{fresh:,} CR', 'anton', 72, CREAM), (x0 + split) / 2, (y0 + y1) / 2)
            place(c, text_img(lf, 'osw5', 30, INK), (x0 + split) / 2, y1 + 40)
    if t > to:
        q = eo(prog(t, to, 0.7)); d.rounded_rectangle((split, y0, split + (x1 - split) * q, y1), 14, fill=RED, outline=INK, width=5)
        if q > 0.5:
            place(c, text_img(f'₹{ofs:,} CR', 'anton', 72, CREAM), (split + x1) / 2, (y0 + y1) / 2)
            place(c, text_img(lo, 'osw5', 30, INK), (split + x1) / 2, y1 + 85)





@functools.lru_cache(None)
def icon3(kind):
    S_ = 2; w = h = 200 * S_; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    L = 6 * S_
    def R(*v): return tuple(x * S_ for x in v)
    if kind == 'mug':
        d.rounded_rectangle(R(40, 55, 135, 180), 14 * S_, fill=AMBER, outline=INK, width=L)
        d.arc(R(110, 80, 175, 150), 270, 90, fill=INK, width=14 * S_)
        d.arc(R(110, 80, 175, 150), 270, 90, fill=(250, 245, 230), width=6 * S_)
        for x, y, r in ((50, 50, 22), (80, 40, 26), (115, 48, 22), (98, 60, 18)):
            d.ellipse(R(x - r, y - r, x + r, y + r), fill=(255, 252, 240), outline=INK, width=4 * S_)
        for x in (65, 95):
            d.line([R(x, 95), R(x, 160)], fill=(255, 210, 110), width=6 * S_)
    elif kind == 'bottle':
        d.rounded_rectangle(R(80, 15, 120, 70), 8 * S_, fill=(40, 120, 60), outline=INK, width=L)
        d.rounded_rectangle(R(55, 60, 145, 185), 22 * S_, fill=(40, 120, 60), outline=INK, width=L)
        d.rounded_rectangle(R(65, 100, 135, 150), 6 * S_, fill=CREAM, outline=INK, width=4 * S_)
        d.rectangle(R(76, 8, 124, 22), fill=GOLD, outline=INK, width=4 * S_)
    elif kind == 'glass':
        d.polygon([R(50, 30), R(150, 30), R(130, 175), R(70, 175)], fill=(250, 236, 180))
        d.polygon([R(56, 70), R(144, 70), R(130, 175), R(70, 175)], fill=(250, 220, 120))
        d.line([R(50, 30), R(150, 30), R(130, 175), R(70, 175), R(50, 30)], fill=INK, width=L)
        d.ellipse(R(80, 110, 92, 122), fill=(255, 250, 230)); d.ellipse(R(105, 140, 115, 150), fill=(255, 250, 230))
    elif kind == 'brewery':
        d.rectangle(R(20, 90, 120, 180), fill=(200, 190, 175), outline=INK, width=L)
        for x in (130, 160):
            d.rounded_rectangle(R(x - 14, 50, x + 14, 180), 14 * S_, fill=(190, 196, 205), outline=INK, width=4 * S_)
        d.rectangle(R(40, 40, 60, 92), fill=(150, 90, 60), outline=INK, width=4 * S_)
        for x in (35, 75):
            d.rectangle(R(x, 120, x + 25, 145), fill=YEL, outline=INK, width=3 * S_)
    elif kind == 'women':
        for k, (x, col) in enumerate(((60, PINK), (140, ORG), (100, PUR))):
            y = 70 if k < 2 else 85
            d.ellipse(R(x - 22, y - 40, x + 22, y + 4), fill=(200, 150, 110), outline=INK, width=4 * S_)
            d.pieslice(R(x - 40, y + 10, x + 40, y + 110), 180, 360, fill=col, outline=INK, width=4 * S_)
            d.rectangle(R(x - 40, y + 58, x + 40, y + 100), fill=col)
            d.line([R(x - 40, y + 60), R(x - 40, y + 100)], fill=INK, width=4 * S_); d.line([R(x + 40, y + 60), R(x + 40, y + 100)], fill=INK, width=4 * S_)
    elif kind == 'house':
        d.polygon([R(100, 25), R(180, 95), R(20, 95)], fill=RED, outline=INK)
        d.line([R(100, 25), R(180, 95), R(20, 95), R(100, 25)], fill=INK, width=L)
        d.rectangle(R(40, 95, 160, 175), fill=CREAM, outline=INK, width=L)
        d.rectangle(R(85, 120, 115, 175), fill=(120, 80, 50), outline=INK, width=4 * S_)
        d.rectangle(R(130, 110, 152, 132), fill=(170, 210, 240), outline=INK, width=3 * S_)
    elif kind == 'diamond':
        P = [R(40, 70), R(70, 35), R(130, 35), R(160, 70), R(100, 170)]
        d.polygon(P, fill=(190, 230, 250)); d.line(P + [P[0]], fill=INK, width=L)
        d.line([R(40, 70), R(160, 70)], fill=INK, width=4 * S_)
        for a, b in (((70, 35), (85, 70)), ((130, 35), (115, 70)), ((85, 70), (100, 170)), ((115, 70), (100, 170)), ((100, 35), (85, 70)), ((100, 35), (115, 70))):
            d.line([R(*a), R(*b)], fill=(90, 150, 190), width=3 * S_)
        d.polygon([R(72, 40), R(90, 40), R(80, 62)], fill=(255, 255, 255))
    elif kind == 'reactor':
        d.rounded_rectangle(R(30, 140, 170, 185), 8 * S_, fill=(120, 130, 145), outline=INK, width=L)
        d.chord(R(50, 20, 150, 200), 180, 360, fill=(220, 235, 245), outline=INK, width=L)
        d.rectangle(R(50, 108, 150, 142), fill=(220, 235, 245)); d.line([R(50, 110), R(50, 142)], fill=INK, width=L); d.line([R(150, 110), R(150, 142)], fill=INK, width=L)
        d.ellipse(R(75, 80, 125, 125), fill=(200, 120, 255))
        P = [R(88, 100), R(100, 88), R(112, 100), R(100, 120)]; d.polygon(P, fill=(190, 230, 250), outline=INK)
        for x in (50, 100, 150): d.ellipse(R(x - 6, 155, x + 6, 167), fill=YEL)
    elif kind == 'ring':
        d.ellipse(R(35, 70, 165, 185), outline=GOLD, width=16 * S_)
        d.ellipse(R(35, 70, 165, 185), outline=INK, width=3 * S_); d.ellipse(R(51, 86, 149, 169), outline=INK, width=3 * S_)
        P = [R(70, 45), R(85, 25), R(115, 25), R(130, 45), R(100, 80)]
        d.polygon(P, fill=(190, 230, 250)); d.line(P + [P[0]], fill=INK, width=4 * S_)
    return im.resize((200, 200), Image.LANCZOS)


def icon_row3(c, t, items, y, size=0.9, gap=300):
    n = len(items); x0 = 540 - gap * (n - 1) / 2
    for k, (kind, cap, tk) in enumerate(items):
        if t < tk: continue
        q = pp(t, tk, 0.35); bob = 6 * math.sin((t - tk) * 3 + k)
        x = x0 + k * gap
        place(c, SS._card(250, 280), x, y + 20, q, (-2, 1.5, -1)[k % 3])
        place(c, icon3(kind), x, y - 10 + bob, size * q, math.sin((t + k) * 1.3) * 3)
        if q > 0.6: place(c, text_img(cap, 'osw5', 32, INK), x, y + 122)


# ---- world map (Anjali: 23 countries) ----
WL0, WL1, WA0, WA1 = -170.0, 180.0, -56.0, 78.0
WW = 960; WH = int(WW * (WA1 - WA0) / (WL1 - WL0))


def wproj(lon, lat):
    return (lon - WL0) / (WL1 - WL0) * WW, (WA1 - lat) / (WA1 - WA0) * WH


@functools.lru_cache(maxsize=2)
def wmap():
    d = json.load(open(ROOT + 'tvs/world.geojson'))
    S_ = 2; im = Image.new('RGBA', (WW * S_, WH * S_), (226, 236, 240, 255)); dr = ImageDraw.Draw(im)
    for f in d['features']:
        nm = f['properties']['NAME']; g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for poly in polys:
            P = [tuple(v * S_ for v in wproj(x, y)) for x, y in poly[0]]
            if len(P) < 3: continue
            dr.polygon(P, fill=(255, 176, 90) if nm == 'India' else (222, 215, 200))
            dr.line(P + [P[0]], fill=INK if nm == 'India' else (170, 160, 146), width=3 if nm == 'India' else 1)
    im = im.resize((WW, WH), Image.LANCZOS)
    return cutout(im, border=10, shadow=0.32)


def world_scene(c, t, t0, cy=820):
    if t < t0: return
    p = prog(t, t0, 0.45); oy = cy + (1 - eo(p)) * 400
    place(c, wmap(), 540, oy, 1.0, 0.6, clamp(p * 3))
    if p < 0.7: return
    x, y = wproj(72.83, 21.17); x += 540 - WW / 2; y += oy - WH / 2
    d = ImageDraw.Draw(c)
    for k in range(3):
        ph = ((t - t0) * 0.8 + k / 3) % 1
        rr = 20 + 260 * ph
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=BLUE + (int(255 * (1 - ph)),), width=5)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RED, outline=INK, width=4)
    place(c, label('SURAT', RED), x - 30, y - 70, 0.7, -2)


def oneliner(c, t, t0, txt, y, col=INK, size=50):
    if t > t0: place_text(c, txt, 'mark', size, col, 540, y, t, None, t0, 'slide', rot=-2)


def hbar(c, t, t0, y, lab, fresh, ofs, col):
    """one IPO's fresh vs OFS bar (dark scene)"""
    if t < t0: return
    d = ImageDraw.Draw(c); x0, x1 = 90, 990; tot = fresh + ofs; q = eo(prog(t, t0, 0.8))
    c.alpha_composite(text_img(lab, 'anton', 46, col), (x0, int(y - 70)))
    split = x0 + (x1 - x0) * fresh / tot
    if fresh > 0:
        d.rounded_rectangle((x0, y, x0 + (split - x0) * q, y + 90), 12, fill=GRN, outline=CREAM, width=4)
    d.rounded_rectangle((split, y, split + (x1 - split) * q, y + 90), 12, fill=RED, outline=CREAM, width=4)
    if q > 0.6:
        if fresh > 0: place(c, text_img(f'FRESH ₹{fresh:,} CR', 'anton', 40, CREAM), (x0 + split) / 2, y + 45)
        if x1 - split < 230:
            ti = text_img(f'OFS ₹{ofs:,} CR', 'anton', 36, (255, 140, 120)); c.alpha_composite(ti, (int(x1 - ti.size[0]), int(y - 62)))
        else:
            place(c, text_img('OFS 100%' if fresh == 0 else f'OFS ₹{ofs:,} CR', 'anton', 40, CREAM), (split + x1) / 2, y + 45)


# ---------------- data ----------------
# Sources: Business Today 22 Dec 2026 + 5paisa 22 Dec 2026 + Univest 24 Dec 2026 (Oswal Cables); Ventura 24 Dec 2026 +
# Paytm Money 22 Dec 2026 (Transline); news24 24 Dec 2026 + multibagg.ai 22 Dec 2026 + ipocentral RHP review (Shriram);
# NiftyTrader 26 Dec 2026 (week calendar). Combined: OFS 135 + 29.64 + 429.07 = 593.71 of 1,014.50 Cr = 58.5%.
AMBER = (240, 170, 40)
IPOS = {
    'OC': dict(name='OSWAL CABLES', band='₹100–106', lot='141 sh · ₹14,946', lists='4 JAN', col=NAVY),
    'SF': dict(name='SHRIRAM FOOD INDUSTRY', band='₹52–57', lot='260 sh · ₹14,820', lists='4 JAN', col=GRN),
    'TT': dict(name='TRANSLINE TECHNOLOGIES', band='₹252–265', lot='56 sh · ₹14,840', lists='4 JAN', col=PUR),
}


@functools.lru_cache(None)
def icon4(kind):
    S_ = 2; w = h = 200 * S_; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    L = 6 * S_
    def R(*v): return tuple(x * S_ for x in v)
    if kind == 'boat':      # unmanned surface vessel
        d.polygon([R(15, 110), R(185, 110), R(160, 150), R(40, 150)], fill=(90, 110, 130), outline=INK)
        d.line([R(15, 110), R(185, 110), R(160, 150), R(40, 150), R(15, 110)], fill=INK, width=L)
        d.rounded_rectangle(R(70, 75, 135, 112), 6 * S_, fill=(200, 205, 210), outline=INK, width=4 * S_)
        d.line([R(110, 75), R(110, 40)], fill=INK, width=5 * S_); d.ellipse(R(100, 30, 120, 50), fill=RED, outline=INK, width=3 * S_)
        for x in (20, 70, 120, 170): d.arc(R(x - 22, 150, x + 22, 180), 200, 340, fill=(60, 130, 200), width=5 * S_)
    elif kind == 'sub':     # underwater vehicle
        d.rounded_rectangle(R(20, 80, 170, 130), 25 * S_, fill=(240, 190, 40), outline=INK, width=L)
        d.polygon([R(170, 105), R(195, 80), R(195, 130)], fill=(60, 60, 64), outline=INK)
        d.ellipse(R(28, 90, 58, 120), fill=(170, 210, 240), outline=INK, width=4 * S_)
        d.rectangle(R(95, 60, 120, 82), fill=(240, 190, 40), outline=INK, width=4 * S_)
        for x, y in ((80, 45), (65, 25), (100, 20)): d.ellipse(R(x - 7, y - 7, x + 7, y + 7), outline=(60, 130, 200), width=3 * S_)
    elif kind == 'drone':
        d.rounded_rectangle(R(70, 85, 130, 120), 10 * S_, fill=(70, 80, 90), outline=INK, width=L)
        for x, y in ((35, 55), (165, 55), (35, 150), (165, 150)):
            d.line([R(100, 102), R(x, y)], fill=INK, width=8 * S_)
            d.ellipse(R(x - 30, y - 8, x + 30, y + 8), fill=(200, 205, 210), outline=INK, width=3 * S_)
        d.ellipse(R(92, 112, 108, 128), fill=RED)
    elif kind == 'robot':   # ground robot
        d.rounded_rectangle(R(30, 110, 170, 165), 26 * S_, fill=(60, 60, 64), outline=INK, width=L)
        for x in (55, 100, 145): d.ellipse(R(x - 15, 122, x + 15, 152), fill=(150, 150, 150), outline=INK, width=3 * S_)
        d.rectangle(R(55, 75, 145, 112), fill=(110, 140, 90), outline=INK, width=L)
        d.line([R(120, 78), R(150, 40), R(180, 55)], fill=(110, 140, 90), width=10 * S_)
        d.ellipse(R(68, 84, 88, 104), fill=(170, 210, 240), outline=INK, width=3 * S_)
    elif kind == 'flask':
        d.rectangle(R(82, 20, 118, 70), fill=(230, 240, 245), outline=INK, width=L)
        d.polygon([R(82, 70), R(118, 70), R(170, 175), R(30, 175)], fill=(230, 240, 245), outline=INK)
        d.polygon([R(62, 115), R(138, 115), R(165, 170), R(35, 170)], fill=(60, 190, 170))
        d.line([R(82, 70), R(30, 175), R(170, 175), R(118, 70)], fill=INK, width=L)
        for x, y in ((80, 140), (110, 150), (95, 128)): d.ellipse(R(x - 6, y - 6, x + 6, y + 6), fill=(230, 250, 245))
    elif kind == 'shirt':
        P = [R(60, 30), R(85, 40), R(115, 40), R(140, 30), R(185, 65), R(160, 95), R(145, 85), R(145, 175), R(55, 175), R(55, 85), R(40, 95), R(15, 65)]
        d.polygon(P, fill=(220, 80, 110)); d.line(P + [P[0]], fill=INK, width=L)
        d.arc(R(82, 22, 118, 58), 20, 160, fill=INK, width=5 * S_)
        for y in (110, 140): d.line([R(60, y), R(140, y)], fill=(250, 200, 120), width=6 * S_)
    elif kind == 'pill':
        d.rounded_rectangle(R(30, 75, 170, 125), 25 * S_, fill=CREAM, outline=INK, width=L)
        d.pieslice(R(30, 75, 80, 125), 90, 270, fill=(70, 130, 220)); d.rectangle(R(55, 75, 100, 125), fill=(70, 130, 220))
        d.rounded_rectangle(R(30, 75, 170, 125), 25 * S_, outline=INK, width=L); d.line([R(100, 75), R(100, 125)], fill=INK, width=4 * S_)
        d.ellipse(R(115, 135, 165, 185), fill=(250, 230, 120), outline=INK, width=4 * S_); d.line([R(120, 160), R(160, 160)], fill=INK, width=3 * S_)
    elif kind == 'lotion':
        d.rectangle(R(88, 20, 112, 50), fill=(60, 60, 64), outline=INK, width=4 * S_); d.line([R(112, 30), R(140, 30)], fill=INK, width=6 * S_)
        d.rounded_rectangle(R(55, 50, 145, 180), 26 * S_, fill=(250, 210, 225), outline=INK, width=L)
        d.rounded_rectangle(R(72, 95, 128, 140), 8 * S_, fill=CREAM, outline=INK, width=3 * S_)
        d.ellipse(R(92, 108, 108, 124), fill=(60, 190, 170))
    elif kind == 'hospital':
        d.rectangle(R(25, 55, 175, 180), fill=(240, 240, 245), outline=INK, width=L)
        d.rectangle(R(84, 70, 116, 140), fill=RED); d.rectangle(R(65, 89, 135, 121), fill=RED)
        d.rectangle(R(85, 150, 115, 180), fill=(170, 210, 240), outline=INK, width=4 * S_)
        for x in (40, 145): d.rectangle(R(x, 75, x + 18, 93), fill=(170, 210, 240), outline=INK, width=3 * S_)
    elif kind == 'crane':
        d.line([R(60, 180), R(60, 25)], fill=AMBER, width=14 * S_); d.line([R(30, 30), R(185, 30)], fill=AMBER, width=12 * S_)
        d.line([R(160, 30), R(160, 100)], fill=INK, width=3 * S_); d.rectangle(R(145, 100, 175, 125), fill=(150, 150, 150), outline=INK, width=4 * S_)
        d.rectangle(R(30, 40, 52, 60), fill=(80, 80, 80), outline=INK, width=3 * S_)
        d.rectangle(R(95, 120, 175, 180), fill=(200, 190, 175), outline=INK, width=L)
        for x in (105, 140): d.rectangle(R(x, 135, x + 20, 155), fill=YEL, outline=INK, width=3 * S_)
    return im.resize((200, 200), Image.LANCZOS)


def icon_any(kind):
    for f in (icon4, icon3, icon):
        im = f(kind)
        if im.getbbox(): return im
    return icon4(kind)


def icon_row4(c, t, items, y, size=0.85, gap=240, cw=210):
    n = len(items); x0 = 540 - gap * (n - 1) / 2
    for k, (kind, cap, tk) in enumerate(items):
        if t < tk: continue
        q = pp(t, tk, 0.35); bob = 6 * math.sin((t - tk) * 3 + k)
        x = x0 + k * gap
        place(c, SS._card(cw, 270), x, y + 20, q, (-2, 1.5, -1, 2)[k % 4])
        place(c, icon_any(kind), x, y - 10 + bob, size * q, math.sin((t + k) * 1.3) * 3)
        if q > 0.6: place(c, text_img(cap, 'osw5', 28, INK), x, y + 118)


def world_scene2(c, t, t0, cy=820, lon=72.93, lat=20.37, name='VAPI', extra=()):
    """world map with ripple from an Indian city; extra = [(label, lon, lat, col, t_k)]"""
    if t < t0: return
    p = prog(t, t0, 0.45); oy = cy + (1 - eo(p)) * 400
    place(c, wmap(), 540, oy, 1.0, 0.6, clamp(p * 3))
    if p < 0.7: return
    def xy(lo, la):
        x, y = wproj(lo, la); return x + 540 - WW / 2, y + oy - WH / 2
    x, y = xy(lon, lat)
    d = ImageDraw.Draw(c)
    for k in range(3):
        ph = ((t - t0) * 0.8 + k / 3) % 1
        rr = 16 + 130 * ph
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=TEAL + (int(255 * (1 - ph)),), width=5)
    for nm, lo, la, col, tk in extra:
        if t < tk: continue
        ex, ey = xy(lo, la)
        pts = DF.arc_pts((x, y), (ex, ey)); m = max(2, int(len(pts) * eio(prog(t, tk, 0.6)))); stroke(c, pts[:m], 5, col)
        if t > tk + 0.5:
            d.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=col, outline=INK, width=4)
            place(c, label(nm, col), ex + 10, ey - 60, 0.6 * pp(t, tk + 0.5), 2)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RED, outline=INK, width=4)
    place(c, label(name, RED), x - 40, y + 60, 0.7, -2)


def donut(c, t, t0, cx, cy, r, pct, col, txt_col=INK, ring=(222, 215, 200), sub='', inner=SOFT, dur=1.2):
    d = ImageDraw.Draw(c)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ring, outline=INK, width=6)
    v = pct * eo(prog(t, t0, dur)) if t > t0 else 0
    if v > 0: d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * v / 100, fill=col, outline=INK, width=6)
    ri = r * 0.55
    d.ellipse((cx - ri, cy - ri, cx + ri, cy + ri), fill=inner, outline=INK, width=6)
    place(c, text_img(f'{v:.0f}%', 'anton', int(r * 0.42), txt_col), cx, cy - 6)
    if sub: place(c, text_img(sub, 'osw5', 30, txt_col), cx, cy + r + 42)


def cust_bar(c, t, t0, y, lab, pct, col, note):
    if t < t0: return
    d = ImageDraw.Draw(c); x0, x1 = 90, 990; q = eo(prog(t, t0, 0.8))
    c.alpha_composite(text_img(lab, 'anton', 44, col), (x0, int(y - 66)))
    d.rounded_rectangle((x0, y, x1, y + 80), 12, fill=(60, 56, 52), outline=CREAM, width=3)
    d.rounded_rectangle((x0, y, x0 + (x1 - x0) * pct / 100 * q, y + 80), 12, fill=col, outline=CREAM, width=4)
    if q > 0.5: place(c, text_img(f'{pct * q:.2f}%', 'anton', 44, CREAM), x0 + 110, y + 40)
    if q > 0.8: place(c, text_img(note, 'type', 24, (200, 194, 182), 1), 540, y + 112)



@functools.lru_cache(None)
def icon5(kind):
    S_ = 2; w = h = 200 * S_; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    L = 6 * S_
    def R(*v): return tuple(x * S_ for x in v)
    if kind == 'pylon':
        for a, b in (((100, 15), (40, 185)), ((100, 15), (160, 185)), ((62, 120), (138, 120)), ((75, 80), (125, 80)), ((55, 140), (145, 185)), ((145, 140), (55, 185))):
            d.line([R(*a), R(*b)], fill=(110, 116, 124), width=7 * S_)
        for y, hw in ((55, 80), (95, 70)):
            d.line([R(100 - hw, y), R(100 + hw, y)], fill=(110, 116, 124), width=8 * S_)
            for x in (100 - hw, 100 + hw): d.line([R(x, y), R(x, y + 18)], fill=INK, width=4 * S_); d.ellipse(R(x - 6, y + 16, x + 6, y + 28), fill=YEL, outline=INK, width=2 * S_)
        d.arc(R(-60, 40, 40, 140), 280, 360, fill=ORG, width=5 * S_); d.arc(R(160, 40, 260, 140), 180, 260, fill=ORG, width=5 * S_)
    elif kind == 'solar':
        P = [R(25, 120), R(150, 120), R(180, 70), R(55, 70)]
        d.polygon(P, fill=(50, 90, 170)); d.line(P + [P[0]], fill=INK, width=L)
        for k in (1, 2, 3): d.line([R(25 + 125 * k / 4 + 30 * (1 - 0) * 0, 120), R(55 + 125 * k / 4, 70)], fill=(170, 200, 240), width=3 * S_)
        d.line([R(40, 95), R(165, 95)], fill=(170, 200, 240), width=3 * S_)
        d.line([R(100, 120), R(100, 175)], fill=INK, width=8 * S_); d.line([R(70, 178), R(130, 178)], fill=INK, width=8 * S_)
        d.ellipse(R(140, 10, 185, 55), fill=YEL, outline=INK, width=4 * S_)
    elif kind == 'train':
        d.rounded_rectangle(R(30, 35, 170, 150), 26 * S_, fill=(200, 60, 50), outline=INK, width=L)
        d.rectangle(R(50, 55, 150, 95), fill=(200, 230, 250), outline=INK, width=4 * S_); d.line([R(100, 55), R(100, 95)], fill=INK, width=4 * S_)
        for x in (60, 140): d.ellipse(R(x - 11, 112, x + 11, 134), fill=YEL, outline=INK, width=3 * S_)
        d.line([R(55, 150), R(35, 185)], fill=INK, width=6 * S_); d.line([R(145, 150), R(165, 185)], fill=INK, width=6 * S_)
        d.line([R(20, 185), R(180, 185)], fill=(110, 104, 98), width=6 * S_)
    elif kind == 'drum':   # cable drum
        d.ellipse(R(20, 20, 180, 180), fill=(190, 140, 80), outline=INK, width=L)
        d.ellipse(R(48, 48, 152, 152), fill=(40, 40, 44), outline=INK, width=4 * S_)
        for r in (44, 36, 28): d.ellipse(R(100 - r, 100 - r, 100 + r, 100 + r), outline=ORG, width=4 * S_)
        d.ellipse(R(88, 88, 112, 112), fill=(190, 140, 80), outline=INK, width=4 * S_)
        d.line([R(140, 130), R(195, 170)], fill=ORG, width=8 * S_)
    elif kind == 'bowl':
        for x, y in ((70, 70), (95, 55), (120, 68), (85, 85), (110, 82), (135, 88), (60, 92), (100, 70)):
            d.ellipse(R(x - 9, y - 5, x + 9, y + 5), fill=(250, 240, 200), outline=INK, width=2 * S_)
        d.chord(R(25, 30, 175, 170), 0, 180, fill=(70, 130, 200), outline=INK, width=L)
        d.line([R(25, 100), R(175, 100)], fill=INK, width=L)
        d.rectangle(R(75, 165, 125, 180), fill=(70, 130, 200), outline=INK, width=4 * S_)
    elif kind == 'sack':
        P = [R(55, 55), R(145, 55), R(170, 170), R(30, 170)]
        d.polygon(P, fill=(230, 210, 160)); d.line(P + [P[0]], fill=INK, width=L)
        d.polygon([R(60, 55), R(80, 25), R(120, 25), R(140, 55)], fill=(230, 210, 160), outline=INK)
        d.line([R(65, 55), R(135, 55)], fill=(150, 90, 50), width=7 * S_)
        ti = text_img('RICE', 'anton', 34 * S_, (150, 90, 50)); im.alpha_composite(ti, (100 * S_ - ti.size[0] // 2, 100 * S_))
    elif kind == 'grain':
        for k, (x, y, a) in enumerate(((60, 60, 30), (110, 45, -20), (150, 80, 50), (70, 120, -40), (120, 115, 10), (95, 160, 60), (155, 150, -30))):
            ex = 26; ey = 11
            g = Image.new('RGBA', (ex * 4 * S_, ey * 4 * S_), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
            gd.ellipse((ex * S_, ey * S_, ex * 3 * S_, ey * 3 * S_), fill=(245, 230, 190), outline=INK, width=3 * S_)
            if k % 2: gd.line((ex * 2 * S_, ey * S_, ex * 2 * S_, ey * 3 * S_), fill=INK, width=3 * S_)
            g = g.rotate(a, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(g, (int(x * S_ - g.size[0] / 2), int(y * S_ - g.size[1] / 2)))
    elif kind == 'cctv':
        d.polygon([R(20, 60), R(140, 40), R(155, 90), R(35, 110)], fill=(235, 235, 240), outline=INK)
        d.line([R(20, 60), R(140, 40), R(155, 90), R(35, 110), R(20, 60)], fill=INK, width=L)
        d.ellipse(R(130, 52, 162, 84), fill=(40, 40, 44), outline=INK, width=4 * S_); d.ellipse(R(141, 63, 151, 73), fill=(120, 200, 255))
        d.line([R(85, 100), R(95, 150)], fill=INK, width=8 * S_); d.rectangle(R(60, 150, 130, 168), fill=(150, 150, 150), outline=INK, width=4 * S_)
        d.ellipse(R(40, 68, 52, 80), fill=RED)
    elif kind == 'finger':
        for k, r in enumerate((80, 64, 48, 32, 16)):
            d.arc(R(100 - r * 0.8, 100 - r, 100 + r * 0.8, 100 + r), 200 if k % 2 else 180, 340 + (k * 7), fill=PUR, width=7 * S_)
            d.arc(R(100 - r * 0.8, 100 - r, 100 + r * 0.8, 100 + r), 10, 150 - k * 10, fill=PUR, width=7 * S_)
        d.rounded_rectangle(R(15, 15, 185, 185), 20 * S_, outline=INK, width=4 * S_)
    elif kind == 'server':
        for k in range(3):
            y = 25 + k * 52
            d.rounded_rectangle(R(35, y, 165, y + 44), 8 * S_, fill=(70, 76, 90), outline=INK, width=L)
            d.ellipse(R(48, y + 15, 62, y + 29), fill=(90, 220, 120)); d.ellipse(R(68, y + 15, 82, y + 29), fill=YEL)
            for x in (110, 125, 140): d.line([R(x, y + 12), R(x, y + 32)], fill=(150, 156, 165), width=4 * S_)
    return im.resize((200, 200), Image.LANCZOS)


def icon_any(kind):
    for f in (icon5, icon4, icon3, icon):
        im = f(kind)
        if im.getbbox(): return im
    return icon5(kind)


def world_arcs(c, t, t0, lon, lat, name, extra, cy=640, ring=TEAL):
    """world map, ripple from an Indian city, arcs to regions; extra = [(label, lon, lat, col, t_k, (dx,dy))]"""
    if t < t0: return
    p = prog(t, t0, 0.45); oy = cy + (1 - eo(p)) * 400
    place(c, wmap(), 540, oy, 1.0, 0.6, clamp(p * 3))
    if p < 0.7: return
    def xy(lo, la):
        x, y = wproj(lo, la); return x + 540 - WW / 2, y + oy - WH / 2
    x, y = xy(lon, lat); d = ImageDraw.Draw(c)
    for k in range(3):
        ph = ((t - t0) * 0.8 + k / 3) % 1; rr = 16 + 110 * ph
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=ring + (int(255 * (1 - ph)),), width=5)
    for nm, lo, la, col, tk, off in extra:
        if t < tk: continue
        ex, ey = xy(lo, la)
        pts = DF.arc_pts((x, y), (ex, ey)); m = max(2, int(len(pts) * eio(prog(t, tk, 0.6)))); stroke(c, pts[:m], 5, col)
        if t > tk + 0.5:
            d.ellipse((ex - 12, ey - 12, ex + 12, ey + 12), fill=col, outline=INK, width=4)
            place(c, label(nm, col), ex + off[0], ey + off[1], 0.55 * pp(t, tk + 0.5), 2)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RED, outline=INK, width=4)
    place(c, label(name, RED), x - 10, y + 62, 0.6, -2)


def bigx(c, x, y, s, col=RED):
    d = ImageDraw.Draw(c)
    d.line((x - s, y - s, x + s, y + s), fill=col, width=14); d.line((x - s, y + s, x + s, y - s), fill=col, width=14)


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    v = 58.5 * eo(prog(t, 0.0, 1.1))
    sc = 1.0 + 0.25 * math.exp(-t * 5)
    place(c, text_img(f'{v:.1f}%', 'anton', 270, RED), 540, 330, sc * (1 + 0.03 * math.sin(t * 7)), -3 + 2 * math.sin(t * 3))
    if t > 0.9: place(c, text_img('OF THIS WEEK\'S ₹1,014 CR IPO MONEY', 'anton', 58, INK), 540, 510, pp(t, 0.9))
    dy, a = drop(t, 0.3, 380)
    if a > 0: place(c, clip(eo(prog(t, 0.9, 0.5)), '3 IPOs OPEN TODAY', 'IPO WEEK · MON 28 – WED 30 DEC', 'MAINBOARD · BSE/NSE'), 540, 790 + dy, 0.85, 3, a)
    place(c, icon2('wallet'), 540, 1570 + 12 * math.sin(t * 3), 1.0, -8 + 6 * math.sin(t * 2))
    t1 = 1.25
    if t > t1:
        s_, a_ = slam(t, t1); place(c, stamp_c('NOT FOR THE COMPANY', RED, 92, -6, 3), 540, 1170, s_, 0, a_)
    tn = at(i, 'You think', 0.0)
    place_text(c, 'you think your money funds them?', 'mark', 50, NAVY, 540, 1420, t, 'nb', tn, 'slide', rot=-2)
    src(c, t, 'Business Today, Ventura, news24 (22–24 Dec 2026) · OFS %: our maths', 1.2, 1720)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    tf = at(i, 'First', -0.2)
    if t < tf:
        place_text(c, '3 MAINBOARD IPOs', 'anton', 140, NAVY, 540, 560, t, '3b', T0 + 0.05, 'pop')
        place_text(c, 'open Mon 28 – Wed 30 Dec', 'mark', 56, INK, 540, 730, t, '3w', T0 + 0.3, 'slide', rot=-2)
        for k, nm in enumerate(('CABLES', 'RICE EXPORTS', 'SURVEILLANCE TECH')):
            place(c, label(nm, (NAVY, GRN, PUR)[k]), 540, 960 + 130 * k, pp(t, T0 + 0.5 + 0.25 * k), (-2, 2, -1)[k])
        src(c, t, 'IPO calendar via NiftyTrader, 26 Dec 2026 (NSE/BSE mainboard)', T0 + 0.6, 1720)
        return
    place(c, label('1/3', NAVY), 540, 200, pp(t, tf), -2)
    dy, a = drop(t, tf + 0.05, 300)
    if a > 0: place(c, clip(eo(prog(t, tf + 0.5, 0.5)), 'OSWAL CABLES', 'IPO THIS WEEK', 'JAIPUR · BSE/NSE'), 540, 400 + dy, 0.9, -2, a)
    t1 = at(i, 'Four hundred', -0.3); tb = at(i, 'priced', -0.2)
    rows = [('ISSUE SIZE', counter(t, t1, 435), NAVY, t1), ('FRESH / OFS', '₹300 CR / ₹135 CR', INK, t1 + 0.7),
            ('PRICE BAND', IPOS['OC']['band'], INK, tb), ('OPEN', 'MON 28 – WED 30 DEC', INK, tb + 0.6)]
    fact_card(c, t, t1 - 0.1, 'oc', rows, y=620)
    lot_tag(c, t, tb + 0.9, 'OC', y=1150)
    src(c, t, 'Business Today + 5paisa 22 Dec 2026 · lot: Univest 24 Dec 2026', tf + 0.5, 1720)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    te = at(i, 'Sixty seven', -0.3)
    if t < te:
        place_text(c, 'WHAT IT MAKES', 'anton', 96, INK, 540, 230, t, 'wm', T0 + 0.05, 'pop')
        place(c, icon5('drum'), 540, 500 + 8 * math.sin(t * 3), 1.5 * pp(t, T0 + 0.1), (t * 40) % 360)
        place_text(c, 'conductors + cables, up to 765 kV', 'mark', 50, NAVY, 540, 700, t, 'cc', T0 + 0.4, 'slide', rot=-2)
        icon_row4(c, t, [('pylon', 'POWER LINES', at(i, 'transmission', -0.2)), ('solar', 'RENEWABLES', at(i, 'renewables', -0.2)),
                         ('train', 'RAILWAYS', at(i, 'railways', -0.2))], 1000, gap=300, cw=260)
        if t > at(i, 'railways', 0.4):
            place(c, text_img('2 plants: Bagru (Jaipur) + Medak (Telangana)', 'type', 26, INK, 1), 540, 1290, pp(t, at(i, 'railways', 0.4)))
        src(c, t, 'Chittorgarh (DRHP data) · Business Today 22 Dec 2026', T0 + 0.6, 1720)
    else:
        place_text(c, 'WHERE IT SELLS', 'anton', 96, INK, 540, 230, t, 'ws', te, 'pop')
        tn = te + 0.6; tna = at(i, 'North America', -0.4)
        world_arcs(c, t, te, 75.79, 26.91, 'JAIPUR', [('NORTH AMERICA', -100.0, 40.0, NAVY, tn, (0, -62)),
                                                      ('MIDDLE EAST', 50.0, 25.0, ORG, tn + 0.3, (-150, -20)), ('AFRICA', 30.0, -10.0, GRN, tn + 0.5, (-20, 60))])
        donut(c, t, te + 0.2, 540, 1250, 150, 67, NAVY, sub='EXPORTS = 67% OF SALES, APR–SEP 2026')
        if t > tna:
            place(c, label('NEARLY HALF OF H1 SALES: NORTH AMERICA', NAVY), 540, 1530, pp(t, tna), 1)
        src(c, t, 'Business Today 22 Dec 2026 · Univest 24 Dec 2026 · regions: HDFC Sky', te + 0.5, 1720)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'BUT WAIT…', 'anton', 150, RED, 540, 300, t, 'bw', T0 + 0.05, 'pop')
    tw = at(i, 'If not', -0.2)
    if t > tw:
        q = pp(t, tw, 0.4)
        place(c, SS._card(420, 460, (230, 224, 210)), 540, 720, q, -2)
        if q > 0.6:
            d = ImageDraw.Draw(c)
            d.ellipse((540 - 80, 560, 540 + 80, 720), fill=(60, 56, 52))
            d.pieslice((540 - 150, 720, 540 + 150, 980), 180, 360, fill=(60, 56, 52))
            place(c, text_img('₹?', 'anton', 180, YEL), 540, 690, 1 + 0.08 * math.sin(t * 9), 8)
    tq = at(i, 'who gets', -0.2)
    if t > tq:
        sc, a = slam(t, tq); place(c, stamp_c('WHO GETS THE MONEY?', RED, 84, 4, 9), 540, 1060, sc, 0, a)
    tc = at(i, 'which IPO', -0.2)
    if t > tc:
        place_text(c, 'which IPO gives its company ₹0?', 'mark', 54, NAVY, 540, 1210, t, 'gn', tc, 'slide', rot=-2)
        SS.countdown_ring(c, t, tc + 0.3, 2, 540, 1440, 100)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    tx = at(i, 'It exports', -0.2)
    if t < tx:
        place(c, label('2/3', GRN), 540, 200, pp(t, T0 + 0.05), -2)
        dy, a = drop(t, T0 + 0.1, 300)
        if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'SHRIRAM FOOD INDUSTRY', 'IPO THIS WEEK', 'NAGPUR + KACHCHH · BSE/NSE'), 540, 400 + dy, 0.9, 2, a)
        t1 = at(i, 'One hundred fifty', -0.3); tb = at(i, 'priced', -0.2)
        rows = [('ISSUE SIZE', counter(t, t1, 150.43, fmt='₹{:,.2f} CR'), GRN, t1), ('FRESH / OFS', '₹120.79 CR / ₹29.64 CR', INK, t1 + 0.7),
                ('PRICE BAND', IPOS['SF']['band'], INK, tb), ('LOT', '260 SH · ₹14,820', INK, tb + 0.5)]
        fact_card(c, t, t1 - 0.1, 'sf', rows, y=620)
        if t > tb + 0.9: place(c, label('LISTS 4 JAN (TENTATIVE)', GRN), 540, 1170, pp(t, tb + 0.9), 1.5)
        src(c, t, 'multibagg.ai 22 Dec 2026 · news24 24 Dec 2026', T0 + 0.8, 1720)
    else:
        place_text(c, 'WHAT IT SELLS', 'anton', 96, INK, 540, 230, t, 'wr', tx, 'pop')
        icon_row4(c, t, [('bowl', 'PARBOILED', tx + 0.1), ('sack', 'WHITE', tx + 0.35), ('grain', 'BROKEN', tx + 0.6)], 560, gap=300, cw=260)
        if t > tx + 0.8:
            place(c, text_img('FY26 revenue: 71.46% · 13.61% · 9.53%', 'osw5', 40, INK), 540, 800, pp(t, tx + 0.8))
        if t > tx + 1.0:
            sc_, a_ = slam(t, tx + 1.0); place(c, stamp_c('B2B · BULK BUYERS ABROAD', GRN, 72, -4, 13), 540, 1000, sc_, 0, a_)
            place(c, text_img('mostly under buyers\' own labels', 'mark', 44, NAVY), 540, 1150, pp(t, tx + 1.3), -1)
        src(c, t, 'Shriram Food RHP via ipocentral + multibagg.ai (Dec 2026)', tx + 0.4, 1720)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place_text(c, 'WHERE IT SELLS', 'anton', 96, INK, 540, 230, t, 'ws2', T0 + 0.05, 'pop')
    tc = at(i, 'twenty one', -0.3); tch = at(i, 'China', -0.3)
    world_arcs(c, t, T0 + 0.1, 79.09, 21.15, 'NAGPUR', [('SINGAPORE', 103.8, 1.35, GRN, tc + 0.1, (40, 56)), ('DUBAI', 55.3, 25.2, ORG, tc + 0.3, (-60, -56)),
                                                        ('AFRICA', 20.0, 5.0, TEAL, tc + 0.5, (-30, 58)), ('RUSSIA', 60.0, 58.0, NAVY, tc + 0.7, (0, -56)),
                                                        ('CHINA', 104.0, 35.0, RED, tch, (60, -56))], ring=GRN)
    if t > tch + 0.6:
        x, y = wproj(104.0, 35.0); bigx(c, x + 540 - WW / 2, y + 640 - WH / 2, 26 * pp(t, tch + 0.6))
    if t < tch:
        donut(c, t, at(i, 'Eighty seven', 0.0), 540, 1250, 150, 87, GRN, sub='EXPORTS = 87% OF FY26 REVENUE')
        if t > tc:
            sc_, a_ = slam(t, tc); place(c, stamp_c('21 COUNTRIES (FY26)', GRN, 70, -4, 21), 540, 1530, sc_, 0, a_)
    else:
        sc_, a_ = slam(t, tch); place(c, stamp_c('CHINA: 16.59% OF FY26 REVENUE', RED, 70, -3, 9), 540, 1120, sc_, 0, a_)
        ts = at(i, 'suspended', -0.3)
        if t > ts:
            sc2, a2 = slam(t, ts); place(c, stamp_c('REGISTRATION SUSPENDED · MAR 2026', INK, 62, 3, 17), 540, 1310, sc2, 0, a2)
            place(c, text_img('Q1 FY27 China revenue: negative (sales returns)', 'type', 26, INK, 1), 540, 1460, pp(t, ts + 0.5))
    src(c, t, 'Shriram Food RHP via ipocentral; news24 24 Dec 2026 (87% exports, FY26)', T0 + 0.6, 1720)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place(c, label('3/3', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    tcc = at(i, 'C C T V', -0.3)
    if t < tcc:
        dy, a = drop(t, T0 + 0.1, 300)
        if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'TRANSLINE TECHNOLOGIES', 'IPO THIS WEEK', 'NEW DELHI · BSE/NSE'), 540, 400 + dy, 0.9, -2, a)
        t1 = at(i, 'Four hundred', -0.3); tb = at(i, 'priced', -0.2)
        rows = [('ISSUE SIZE', counter(t, t1, 429.07, fmt='₹{:,.2f} CR'), PUR, t1), ('FRESH / OFS', '? / ?', RED, t1 + 0.7),
                ('PRICE BAND', IPOS['TT']['band'], INK, tb), ('LOT', '56 SH · ₹14,840', INK, tb + 0.5)]
        fact_card(c, t, t1 - 0.1, 'tt', rows, y=620)
        if t > tb + 0.9: place(c, label('LISTS 4 JAN (TENTATIVE)', PUR), 540, 1170, pp(t, tb + 0.9), 1.5)
        src(c, t, 'Ventura 24 Dec 2026 · Paytm Money 22 Dec 2026', T0 + 0.8, 1720)
    else:
        icon_row4(c, t, [('cctv', 'VIDEO 31%', tcc + 0.1), ('finger', 'BIOMETRICS 21%', at(i, 'biometrics', -0.2)), ('server', 'IT INFRA 26%', at(i, 'biometrics', 0.2))], 380, gap=300, cw=270)
        tg = at(i, 'government', -0.3)
        if t < tg:
            map_scene(c, t, tcc + 0.3, [('NEW DELHI', 77.2, 28.6, PUR, (60, -50), tcc + 0.7)], cy=1080)
            if t > tcc + 1.0: place(c, label('CCTV AT 151 RAILWAY STATIONS · 8+ STATES', INK), 540, 1480, pp(t, tcc + 1.0), 1)
        else:
            donut(c, t, tg, 540, 960, 220, 93.34, PUR, sub='GOVT SHARE OF ORDER BOOK (30 JUN 2026)')
            if t > tg + 1.0:
                place(c, text_img('but only 27.47% of FY26 revenue · top 10 clients = 71.19%', 'type', 25, INK, 1), 540, 1300, pp(t, tg + 1.0))
        src(c, t, 'Ventura 24 Dec 2026 (FY26 mix) · Paytm Money 22 Dec 2026', tcc + 0.4, 1720)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    if t > T0 + 0.1:
        p = prog(t, T0 + 0.1, 0.3)
        place(c, text_img('THE ANSWER', 'osw', 64, YEL, 2), 540, 210, 0.6 + 0.4 * eback(p), 0, clamp(p * 3))
    ts = at(i, 'selling', -0.3)
    if t > ts:
        sc_, a_ = slam(t, ts); place(c, stamp_c('SELLING SHAREHOLDERS', YEL, 86, -3, 5), 540, 370, sc_, 0, a_)
    to = at(i, 'offer for sale', -0.2)
    hbar(c, t, to, 580, 'OSWAL CABLES', 300, 135, (150, 190, 255))
    hbar(c, t, to + 0.4, 780, 'SHRIRAM FOOD', 120.79, 29.64, (120, 230, 150))
    hbar(c, t, to + 0.8, 980, 'TRANSLINE TECH', 0, 429.07, (210, 170, 255))
    t0 = at(i, 'company gets zero', -0.3)
    if t > t0:
        sc_, a_ = slam(t, t0); place(c, stamp_c('TRANSLINE: ₹0 TO THE COMPANY', RED, 72, -3, 11), 540, 1170, sc_, 0, a_)
    if t > t0 + 0.8:
        place(c, text_img('ALL 3: OFS ₹593.71 CR of ₹1,014.50 CR = 58.5%', 'anton', 44, CREAM), 540, 1300, pp(t, t0 + 0.8))
    tk = at(i, 'Check fresh', -0.2)
    if t > tk:
        sc_, a_ = slam(t, tk); place(c, stamp_c('RHP CHECK: FRESH vs OFS', YEL, 76, -4, 31), 540, 1440, sc_, 0, a_)
        place(c, text_img('fresh = money to the company · OFS = money to sellers', 'type', 26, (200, 194, 182), 1), 540, 1560, pp(t, tk + 0.4))
    typed(c, 'Business Today, news24, Ventura, Dec 2026 · Not advice.', 'type', 24, (200, 194, 182), 1650, t, T0 + 1.5, T0 + 3.0)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(980, 960), 540, 650, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPOs 28–30 DEC · CHEAT SHEET', 'anton', 54, INK), 540, 240)
        d = ImageDraw.Draw(c); d.line((80, 282, 1000, 282), fill=INK, width=4)
        lines = {'OC': ('₹435 Cr (₹300 fresh) · band ₹100–106', 'lot 141 · lists 4 Jan (tentative)', 'exports 67% of Apr–Sep 2026 sales'),
                 'SF': ('₹150.43 Cr (₹120.79 fresh) · band ₹52–57', 'lot 260 · lists 4 Jan (tentative)', 'exports 87% · China suspended Mar 2026'),
                 'TT': ('₹429.07 Cr · 100% OFS · band ₹252–265', 'lot 56 · lists 4 Jan (tentative)', 'company gets ₹0 · govt 93% of order book')}
        for k, key in enumerate(('OC', 'SF', 'TT')):
            I = IPOS[key]; tk = T0 + 0.3 + 0.25 * k
            if t < tk: continue
            y = 300 + k * 268; a_, b_, n_ = lines[key]
            c.alpha_composite(text_img(I['name'], 'anton', 50, I['col']), (90, y))
            c.alpha_composite(text_img(a_, 'osw5', 38, INK), (90, y + 78))
            c.alpha_composite(text_img(b_, 'osw5', 32, GREY), (90, y + 132))
            c.alpha_composite(text_img(n_, 'mark', 38, RED), (90, y + 180))
            if k < 2: d.line((90, y + 250, 990, y + 250), fill=(220, 214, 200), width=2)
        SS.save_pulse(c, t, T0 + 1.2, 540, 1205, 'SAVE THIS')
    send_frame(c, t, at(i, 'Send this', -0.2), 'the friend who applies to every IPO', y=1400)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1590, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Sources: Business Today, news24, Ventura, Univest, RHP notes; 22–26 Dec 2026',
                            'Not a recommendation to apply for any IPO. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1690 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {7}


def slam_times():
    return [0.02, 1.25, at(3, 'who gets', -0.2), at(5, 'China', -0.3), at(5, 'suspended', -0.3),
            at(7, 'selling', -0.3), at(7, 'company gets zero', -0.3), at(7, 'Check fresh', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 8)]

def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('IPO THIS WEEK · 28–30 DEC', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(NAVY, YEL), (YEL, INK), (RED, YEL), (TEAL, CREAM), (YEL, RED), (ORG, INK), (RED, YEL), (NAVY, YEL)]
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
