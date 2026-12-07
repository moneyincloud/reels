"""IPOs this week 8-11 Dec 2026: InCred Holdings, Veritas Finance, Milestone Gears (PCJ collage style, female VO)"""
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

SH = ROOT + _os.environ.get('LDIR', 'ipo1207') + '/'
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



# ---------------- data ----------------
# Sources: Chittorgarh IPO pages (6 Dec 2026), Outlook Money (6 Dec 2026), Univest (InCred, 6 Dec 2026),
# Free Press Journal (Veritas, 4 Dec 2026), Groww + Multibagg RHP notes (Milestone, 3-6 Dec 2026), YourStory (InCred FY26)
IPOS = {
    'IC': dict(name='INCRED HOLDINGS', size=1494, band='₹123–130', dates='9–11 DEC', lot='115 sh · ₹14,950', lists='16 DEC', col=PUR),
    'VF': dict(name='VERITAS FINANCE', size=1184, band='₹333–351', dates='9–11 DEC', lot='42 sh · ₹14,742', lists='16 DEC', col=TEAL),
    'MG': dict(name='MILESTONE GEARS', size=975, band='₹211–222', dates='8–10 DEC', lot='67 sh · ₹14,874', lists='15 DEC', col=ORG),
}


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


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    sc = 1.0 + 0.25 * math.exp(-t * 6); place(c, text_img('3 IPOs', 'anton', 240, PUR), 540, 310, sc, -3)
    place(c, label('OPEN THIS WEEK · 8–11 DEC 2026', INK), 540, 490, pp(t, 0.15), 2)
    tl = at(i, 'lend money', -0.25); tw = at(i, "won't guess", -0.2)
    for k, key in enumerate(('IC', 'VF', 'MG')):
        tk = 0.1 + 0.18 * k
        dy, a = drop(t, tk, 380)
        if a > 0:
            y = 720 + k * 250 + dy
            place(c, clip(0, IPOS[key]['name'], 'IPO THIS WEEK', 'BSE · NSE · MAINBOARD'), 540, y, 0.72, (-4, 3, -2)[k], a)
            if k < 2 and t > tl + 0.25 * k:
                s_, a_ = slam(t, tl + 0.25 * k); place(c, stamp_c('LENDER', RED, 64, 8, 5 + k), 860, y - 70, s_, 0, a_)
            if k == 2 and t > tw:
                place(c, text_img('?', 'anton', 230, RED), 900, y - 40, 1 + 0.08 * math.sin(t * 9), 12)
    tm = at(i, 'third one makes', -0.1)
    if t > tm:
        s_, a_ = slam(t, tm); place(c, stamp_c('WHAT DOES IT MAKE?', INK, 70, -4, 3), 540, 1530, s_, 0, a_)
    src(c, t, 'Dates & bands: Chittorgarh IPO pages + Outlook Money, 6 Dec 2026', 1.0, 1720)


def s2(c, t):
    i = 1; T0 = STARTS[i]; I = IPOS['IC']
    place(c, label('1/3 · BIGGEST', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    dy, a = drop(t, T0 + 0.1, 300)
    if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'INCRED HOLDINGS', 'IPO THIS WEEK', 'LENDING · BSE/NSE'), 540, 400 + dy, 0.9, -2, a)
    t1 = at(i, 'fourteen hundred', -0.3); tb = at(i, 'price band', -0.2); td = at(i, 'ninth', -0.3)
    rows = [('ISSUE SIZE', counter(t, t1, 1494), PUR, t1), ('PRICE BAND', I['band'], INK, tb), ('OPEN', 'WED 9 – FRI 11 DEC', INK, td)]
    tp = at(i, 'Personal', -0.3)
    if t < tp:
        fact_card(c, t, t1 - 0.1, 'ic', rows, y=640)
        lot_tag(c, t, tb + 1.0, 'IC')
    else:
        icon_row2(c, t, [('wallet', 'PERSONAL', tp), ('cap', 'STUDENT', at(i, 'student', -0.2)), ('shop', 'BUSINESS', at(i, 'small business', -0.2))], 700)
        tm = at(i, 'one fifty eight', -0.3)
        map_scene(c, t, tm, [('158 BRANCHES · 19 STATES/UTs', 78.5, 22.0, PUR, (0, -60), tm + 0.4)], cy=1250)
    src(c, t, 'Chittorgarh 6 Dec 26 · branches: Univest (RHP, Dec 2025)', T0 + 1.0, 1720)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    words_line(c, t, [("WHERE", INK, T0 + 0.05), ("₹1,494 CR", PUR, T0 + 0.25), ("GOES", INK, T0 + 0.45)], 'anton', 104, 250, key='wg')
    tf = at(i, 'Seven fifty', -0.3); to = at(i, 'seven forty four', -0.3)
    split_bar(c, t, tf, to, 750, 744)
    tk = at(i, 'K K R', -0.3)
    if t > tk:
        place(c, receipt(), 540, 1060, 0.75 * pp(t, tk, 0.4, 1.2), -1.5)
        if t > tk + 0.3:
            place(c, text_img('OFS SELLERS INCLUDE', 'type', 34, GREY, 2), 540, 880)
            place(c, text_img('KKR', 'anton', 110, INK), 540, 980)
            place_text(c, 'selling part of its stake', 'mark', 46, NAVY, 540, 1090, t, 'kk', tk + 0.4, 'slide', rot=-2)
    ts = at(i, 'who are selling', 0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('FY26 PROFIT ₹415.7 CR (+11.4%)', INK, 62, -4, 21), 540, 1420, sc, 0, a)
        place_text(c, 'context, not a forecast', 'mark', 40, GREY, 540, 1540, t, 'cx', ts + 0.4, 'fade', rot=-2)
    src(c, t, 'Univest 6 Dec 26 (₹750 Cr fresh / ₹744 Cr OFS) · Inc42 (KKR) · YourStory (FY26)', T0 + 1.0, 1720)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'BUT WAIT…', 'anton', 150, RED, 540, 300, t, 'bw', T0 + 0.05, 'pop')
    tl = at(i, 'lender too', -0.3)
    if t > tl:
        place(c, icon2('bank'), 540, 720, 1.8 * pp(t, tl, 0.35), -4)
        sc, a = slam(t, tl + 0.3); place(c, stamp_c('LENDER #2', TEAL, 100, 5, 9), 540, 1000, sc, 0, a)
    tv = at(i, 'very different', -0.3)
    if t > tv:
        place_text(c, 'different borrowers?', 'mark', 60, NAVY, 540, 1160, t, 'db', tv, 'slide', rot=-2)
        SS.countdown_ring(c, t, tv + 0.2, 2, 540, 1420, 100)


def s5(c, t):
    i = 4; T0 = STARTS[i]; I = IPOS['VF']
    place(c, label('2/3', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    dy, a = drop(t, T0 + 0.1, 300)
    if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'VERITAS FINANCE', 'IPO THIS WEEK', 'MSME LENDING · BSE/NSE'), 540, 400 + dy, 0.9, 2, a)
    t1 = at(i, 'eleven eighty', -0.3); tb = at(i, 'price band', -0.2); td = at(i, 'same dates', -0.3)
    rows = [('ISSUE SIZE', counter(t, t1, 1184), TEAL, t1), ('FRESH / OFS', '₹900 CR / ₹284 CR', INK, t1 + 0.7), ('PRICE BAND', I['band'], INK, tb), ('OPEN', 'WED 9 – FRI 11 DEC', INK, td)]
    ts = at(i, 'Small business', -0.3)
    if t < ts:
        fact_card(c, t, t1 - 0.1, 'vf', rows, y=620)
        lot_tag(c, t, tb + 0.8, 'VF', y=1150)
    else:
        icon_row2(c, t, [('shop', 'SMALL BIZ', ts), ('truck', 'USED TRUCKS', at(i, 'used truck', -0.2))], 700, gap=300)
        tm = at(i, 'four hundred forty', -0.3)
        pins = [('TAMIL NADU', 78.6, 11.1, TEAL, (-150, 20), tm + 0.4), ('KARNATAKA', 75.7, 14.8, TEAL, (-150, -20), tm + 0.6),
                ('ANDHRA', 79.9, 15.6, TEAL, (140, 30), tm + 0.8), ('TELANGANA', 79.0, 18.0, TEAL, (-160, -40), tm + 1.0),
                ('WEST BENGAL', 87.9, 23.0, TEAL, (-40, -60), at(i, 'West Bengal', -0.2))]
        map_scene(c, t, tm, pins, cy=1250)
        if t > tm + 0.3: place(c, label('444 BRANCHES · 10 STATES + 1 UT', INK), 540, 1610, pp(t, tm + 0.3), 1)
    src(c, t, 'Chittorgarh 6 Dec 26 · branches, states: FPJ 4 Dec 26 (Mar 2026)', T0 + 1.0, 1720)


def s6(c, t):
    i = 5; T0 = STARTS[i]; I = IPOS['MG']
    place(c, label('3/3', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    dy, a = drop(t, T0 + 0.1, 300)
    if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'MILESTONE GEARS', 'IPO THIS WEEK', 'AUTO PARTS · BSE/NSE'), 540, 400 + dy, 0.9, -2, a)
    t1 = at(i, 'nine seventy five', -0.3); tb = at(i, 'price band', -0.2); td = at(i, 'eighth', -0.3)
    rows = [('ISSUE SIZE', counter(t, t1, 975), ORG, t1), ('FRESH / OFS', '₹800 CR / ₹175 CR', INK, t1 + 0.7), ('PRICE BAND', I['band'], INK, tb), ('OPEN', 'TUE 8 – THU 10 DEC', INK, td)]
    tp = at(i, 'Nine plants', -0.3)
    if t < tp:
        fact_card(c, t, t1 - 0.1, 'mg', rows, y=620)
        lot_tag(c, t, tb + 0.8, 'MG', y=1150)
    else:
        pins = [('PUNJAB', 75.3, 31.0, ORG, (-140, 10), tp + 0.3), ('HARYANA', 76.3, 29.2, ORG, (40, 55), tp + 0.5), ('HIMACHAL (7)', 77.2, 31.9, ORG, (150, -40), tp + 0.7)]
        map_scene(c, t, tp, pins, cy=1000)
        te = at(i, 'exports', -0.3)
        if t > te:
            sc, a = slam(t, te); place(c, stamp_c('EXPORTS TO 10 COUNTRIES', RED, 76, -4, 17), 540, 1560, sc, 0, a)
    src(c, t, 'Chittorgarh 6 Dec 26 · plants, exports: Groww (RHP data)', T0 + 1.0, 1720)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place_text(c, 'WHERE ITS SALES GO', 'anton', 96, INK, 540, 250, t, 'ws', T0 + 0.05, 'pop')
    tk = at(i, 'ten customers', -0.3)
    rows = [('tractor', 'TRACTORS', 74.20, ORG, at(i, 'Tractors', -0.2)), ('bolt', 'ELECTRIC VEHICLES', 14.03, GRN, at(i, 'electric', -0.2)),
            ('digger', 'CONSTRUCTION', 9.24, GOLD, at(i, 'fourteen', 0.2)), (None, 'WINDMILLS & OTHER', 2.52, GREY, at(i, 'fourteen', 0.5))]
    if t < tk:
        d = ImageDraw.Draw(c)
        for k, (kind, lab, v, col, tt) in enumerate(rows):
            if t < tt: continue
            y = 420 + k * 230; q = eo(prog(t, tt, 0.8)); wbar = 560 * v / 74.2 * q
            if kind: place(c, icon2(kind), 150, y + 40, 0.6 * pp(t, tt), 0)
            d.rounded_rectangle((260, y + 10, 260 + max(20, wbar), y + 90), 12, fill=col, outline=INK, width=5)
            place(c, text_img(f'{v * q:.1f}%', 'anton', 58, INK), 260 + max(20, wbar) + 90, y + 50)
            c.alpha_composite(text_img(lab, 'osw5', 34, GREY), (262, int(y + 100)))
        src(c, t, 'Multibagg RHP note, 3 Dec 2026: FY26 product sales ₹674.45 Cr', T0 + 0.8, 1720)
    else:
        cx, cy, r = 540, 860, 300; d = ImageDraw.Draw(c)
        place(c, label('TOP 10 CUSTOMERS', RED), 540, 420, pp(t, tk), -2)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(222, 215, 200), outline=INK, width=6)
        v = 92.43 * eo(prog(t, tk + 0.2, 1.0))
        d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * v / 100, fill=RED, outline=INK, width=6)
        d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=SOFT, outline=INK, width=6)
        place(c, text_img(f'{v:.1f}%', 'anton', 88, RED), cx, cy - 14)
        place(c, text_img('OF FY26 PRODUCT SALES', 'osw5', 26, GREY), cx, cy + 66)
        tr = at(i, "That's the risk", -0.2)
        if t > tr:
            sc, a = slam(t, tr); place(c, stamp_c('THE RISK', RED, 110, -5, 13), 540, 1310, sc, 0, a)
            place_text(c, 'largest single customer: 17%', 'mark', 44, INK, 540, 1450, t, 'lc', tr + 0.4, 'slide', rot=-2)
        src(c, t, 'Multibagg RHP note, 3 Dec 2026 (FY26)', T0 + 0.8, 1720)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    if t > T0 + 0.1:
        p = prog(t, T0 + 0.1, 0.3)
        place(c, text_img('THE ANSWER', 'osw', 64, YEL, 2), 540, 230, 0.6 + 0.4 * eback(p), 0, clamp(p * 3))
    tb = at(i, 'The bull gear', -0.3)
    if t > tb:
        place(c, text_img('THE BULL GEAR', 'anton', 120, CREAM), 540, 380, pp(t, tb))
        g = big_gear(); place(c, g, 540, 820, 0.95 * pp(t, tb, 0.45, 1.3), (t - tb) * 40)
    tr = at(i, 'rear wheels', -0.4)
    if t > tr:
        place_text(c, "turns a tractor's rear wheels", 'mark', 50, YEL, 540, 1150, t, 'rw', tr, 'slide', rot=-2)
    t37 = at(i, 'thirty seven', -0.4)
    if t > t37:
        v = 37 * eo(prog(t, t37, 1.0)); sc, a = slam(t, t37)
        place(c, text_img(f'{v:.0f}%', 'anton', 220, YEL), 540, 1330, sc, -3, a)
        place(c, text_img("OF INDIA'S TRACTOR BULL GEARS · FY26, BY VOLUME", 'type', 26, (200, 194, 182), 1), 540, 1480, pp(t, t37 + 0.4))
    typed(c, 'Source: 1Lattice report in RHP, via Groww (6 Dec 2026)', 'type', 24, (200, 194, 182), 1570, t, T0 + 1.5, T0 + 3.0)
    typed(c, 'Not investment advice.', 'type', 28, (200, 194, 182), 1630, t, t37 + 0.6, t37 + 1.2)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(980, 960), 540, 650, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPOs THIS WEEK · CHEAT SHEET', 'anton', 54, INK), 540, 240)
        d = ImageDraw.Draw(c); d.line((80, 282, 1000, 282), fill=INK, width=4)
        for k, key in enumerate(('IC', 'VF', 'MG')):
            I = IPOS[key]; tk = T0 + 0.3 + 0.25 * k
            if t < tk: continue
            y = 300 + k * 268
            c.alpha_composite(text_img(I['name'], 'anton', 50, I['col']), (90, y))
            c.alpha_composite(text_img(f"₹{I['size']:,} CR · band {I['band']}", 'osw5', 38, INK), (90, y + 78))
            c.alpha_composite(text_img(f"open {I['dates']} · lot {I['lot']} · lists {I['lists']}", 'osw5', 32, GREY), (90, y + 132))
            note = {'IC': 'lender · 158 branches · FY26 PAT ₹415.7 Cr', 'VF': 'MSME lender · 444 branches · AUM ₹9,134 Cr', 'MG': 'tractor gears · top 10 clients 92.4%'}[key]
            c.alpha_composite(text_img(note, 'mark', 38, RED), (90, y + 180))
            if k < 2: d.line((90, y + 250, 990, y + 250), fill=(220, 214, 200), width=2)
        SS.save_pulse(c, t, T0 + 1.2, 540, 1205, 'SAVE THIS')
    send_frame(c, t, at(i, 'Send this', -0.2), 'the friend who applies to every IPO', y=1400)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1590, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Sources: Chittorgarh, Outlook Money, Univest, Groww (6 Dec), FPJ, Multibagg',
                            'Not a recommendation to apply for any IPO. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1690 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {7}


def slam_times():
    return [0.02, at(0, 'lend money', -0.25), at(0, 'third one makes', -0.1), at(2, 'who are selling', 0.2), at(3, 'lender too', 0.0),
            at(5, 'exports', -0.3), at(6, "That's the risk", -0.2), at(7, 'thirty seven', -0.4)] + [STARTS[k] + 0.05 for k in range(1, 8)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('IPO THIS WEEK · 8–11 DEC', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(PUR, YEL), (YEL, INK), (RED, YEL), (TEAL, CREAM), (YEL, RED), (ORG, INK), (RED, YEL), (PUR, YEL)]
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
