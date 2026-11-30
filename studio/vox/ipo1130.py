"""IPOs this week 1-4 Dec 2026: Swara Baby Products, Monomark Engineering, Matangi Rubber (PCJ collage style, female VO)"""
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

SH = ROOT + _os.environ.get('LDIR', 'ipo1130') + '/'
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


# ---------------- scenes ----------------
# Sources: Chittorgarh IPO pages (RHP data, updated 27-29 Nov 2026); Groww (25 Nov 2026); Multibagg RHP notes (23 Nov 2026)
IPOS = {
    'SW': dict(name='SWARA BABY PRODUCTS', size=800, band='₹105–111', dates='2–4 DEC', lot='135 sh · ₹14,985', lists='9 DEC', col=PINK),
    'MO': dict(name='MONOMARK ENGINEERING', size=175.5, band='₹60–65', dates='2–4 DEC', lot='225 sh · ₹14,625', lists='9 DEC', col=TEAL),
    'MA': dict(name='MATANGI RUBBER', size=125, band='₹163–172', dates='1–3 DEC', lot='87 sh · ₹14,964', lists='8 DEC', col=ORG),
}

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


def s1(c, t):
    i = 0
    # frame 0: big "3 IPOs" already slamming in
    sc = 1.0 + 0.25 * math.exp(-t * 6); place(c, text_img('3 IPOs', 'anton', 260, PUR), 540, 330, sc, -3)
    place(c, label('OPEN THIS WEEK · 1–4 DEC 2026', INK), 540, 520, pp(t, 0.15), 2)
    for k, key in enumerate(('SW', 'MO', 'MA')):
        tk = 0.15 + 0.2 * k
        dy, a = drop(t, tk, 380)
        if a > 0:
            q = eo(prog(t, tk + 0.5, 0.5)) if k == 2 else 0
            place(c, clip(q, IPOS[key]['name'], 'IPO THIS WEEK', 'BSE · NSE · MAINBOARD'), 540 + (k - 1) * 40, 760 + k * 190 + dy, 0.78, (-4, 3, -2)[k], a)
    tw = at(i, "won't guess", -0.2)
    if t > tw:
        place(c, text_img('?', 'anton', 260, RED), 880, 760, 1 + 0.08 * math.sin(t * 9), 12)
    to = at(i, 'one customer', -0.2)
    if t > to:
        sc2, a2 = slam(t, to); place(c, stamp_c('1 CUSTOMER?', RED, 120, -6, 3), 540, 1420, sc2, 0, a2)
    src(c, t, 'Dates & bands: Chittorgarh IPO pages (RHP data), 27–29 Nov 2026', 1.0, 1720)


def s2(c, t):
    i = 1; T0 = STARTS[i]; I = IPOS['SW']
    place(c, label('1/3 · BIGGEST', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    dy, a = drop(t, T0 + 0.1, 300)
    if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'SWARA BABY PRODUCTS', 'IPO THIS WEEK', 'HYGIENE · BSE/NSE'), 540, 400 + dy, 0.9, -2, a)
    t8 = at(i, 'eight hundred', -0.3); tb = at(i, 'one oh five', -0.3)
    rows = [('ISSUE SIZE', counter(t, t8, 800), PUR, t8), ('PRICE BAND', I['band'], INK, tb), ('OPENS', 'WED 2 – FRI 4 DEC', INK, tb + 0.6)]
    tp = at(i, 'baby diapers', -0.3)
    if t < tp:
        fact_card(c, t, t8 - 0.1, 'sw', rows, y=640)
        lot_tag(c, t, tb + 1.2, 'SW')
    else:
        icon_row(c, t, [('diaper', 'BABY DIAPERS', tp), ('adult', 'ADULT DIAPERS', at(i, 'adult', -0.2)), ('pad', 'SANITARY PADS', at(i, 'sanitary', -0.2))], 700)
        tm = at(i, 'four plants', -0.3)
        map_scene(c, t, tm, [('4 PLANTS · MADHYA PRADESH', 75.7, 22.6, PINK, (0, -60), tm + 0.5)], cy=1250)
    src(c, t, 'Chittorgarh (RHP data, 27 Nov 2026): ₹799.88 Cr at upper band', T0 + 1.0, 1720)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    words_line(c, t, [("WHERE", INK, T0 + 0.05), ("₹800 CR", PUR, T0 + 0.25), ("GOES", INK, T0 + 0.45)], 'anton', 110, 250, key='wg')
    d = ImageDraw.Draw(c)
    tf = at(i, 'Five hundred', -0.3); to = at(i, 'Three hundred', -0.3)
    x0, x1, y0, y1 = 90, 990, 420, 600; split = x0 + (x1 - x0) * 500 / 800
    if t > tf:
        q = eo(prog(t, tf, 0.7)); d.rounded_rectangle((x0, y0, x0 + (split - x0) * q, y1), 14, fill=GRN, outline=INK, width=5)
        if q > 0.5:
            place(c, text_img('₹500 CR', 'anton', 72, CREAM), (x0 + split) / 2, 490)
            place(c, text_img('FRESH: COMPANY GETS IT', 'osw5', 30, INK), (x0 + split) / 2, 640)
    if t > to:
        q = eo(prog(t, to, 0.7)); d.rounded_rectangle((split, y0, split + (x1 - split) * q, y1), 14, fill=RED, outline=INK, width=5)
        if q > 0.5:
            place(c, text_img('₹300 CR', 'anton', 66, CREAM), (split + x1) / 2, 490)
            place(c, text_img('OFS: SELLERS GET IT', 'osw5', 30, INK), (split + x1) / 2, 680)
    tbb = at(i, 'Brainbees', -0.3)
    if t > tbb:
        place(c, receipt(), 540, 1080, 0.85 * pp(t, tbb, 0.4, 1.2), -1.5)
        if t > tbb + 0.3:
            place(c, text_img('SELLING ₹150 CR EACH', 'type', 34, GREY, 2), 540, 860)
            place(c, text_img('BRAINBEES SOLUTIONS', 'anton', 64, INK), 540, 940)
            place_text(c, '= the company behind FirstCry', 'mark', 46, NAVY, 540, 1020, t, 'fc', at(i, 'company behind', -0.2), 'slide', rot=-2)
            place(c, text_img('ANADYA BON MERCHARI LLP', 'anton', 48, INK), 540, 1110)
    tbc = at(i, 'biggest customer', -0.3)
    if t > tbc:
        sc, a = slam(t, tbc); place(c, stamp_c('BIGGEST CUSTOMER: 22.6%', RED, 74, -5, 21), 540, 1290, sc, 0, a)
        place_text(c, 'of FY26 revenue · seller AND buyer', 'mark', 44, INK, 540, 1420, t, 'sb', tbc + 0.5, 'slide', rot=-2)
    src(c, t, 'Chittorgarh (27 Nov 2026) · 22.64%: ipoji RHP summary (27 Nov 2026)', T0 + 1.0, 1720)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'BUT WAIT…', 'anton', 150, RED, 540, 300, t, 'bw', T0 + 0.05, 'pop')
    tdm = at(i, 'diaper maker', -0.3)
    if t > tdm:
        place(c, icon('diaper'), 540, 760, 1.9 * pp(t, tdm, 0.35), -4)
        tn = at(i, 'is not', -0.1)
        if t > tn:
            p = eo(prog(t, tn, 0.3)); d = ImageDraw.Draw(c)
            d.line((360, 580, 360 + 360 * p, 580 + 360 * p), fill=RED, width=26)
            if p > 0.5: d.line((720, 580, 720 - 360 * (p - 0.5) * 2, 580 + 360 * (p - 0.5) * 2), fill=RED, width=26)
    to = at(i, 'one customer problem', -0.3)
    if t > to:
        sc, a = slam(t, to); place(c, stamp_c('NOT THE ANSWER', INK, 96, 4, 9), 540, 1130, sc, 0, a)
        SS.countdown_ring(c, t, to + 0.2, 2, 540, 1420, 100)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('2/3', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    dy, a = drop(t, T0 + 0.1, 300)
    if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'MONOMARK ENGINEERING', 'IPO THIS WEEK', 'INDUSTRIAL SERVICES · BSE/NSE'), 540, 400 + dy, 0.9, 2, a)
    t1 = at(i, 'one seventy five', -0.3); tb = at(i, 'price band sixty', -0.3)
    rows = [('ISSUE SIZE', counter(t, t1, 175.5, fmt='₹{:,.1f} CR'), TEAL, t1), ('OFFER FOR SALE', 'NONE · 100% FRESH', GRN, at(i, 'all fresh', -0.3)), ('PRICE BAND', '₹60–65', INK, tb)]
    tr = at(i, 'runs and repairs', -0.3)
    if t < tr:
        fact_card(c, t, t1 - 0.1, 'mo', rows, y=640)
        lot_tag(c, t, tb + 1.0, 'MO')
    else:
        icon_row(c, t, [('gear', 'PLANT O&M', tr), ('wrench', 'REPAIRS', tr + 0.3), ('beam', 'STEEL WORK', tr + 0.6)], 700)
        tm = at(i, 'Rajasthan', -0.3)
        map_scene(c, t, tm, [('RAJASTHAN: 75% OF SALES', 74.6, 24.9, TEAL, (-30, -60), tm + 0.3), ('UAE: 1.3%', 56.3, 25.1, GOLD, (0, 60), at(i, 'UAE', -0.3))],
                  cy=1250, hi='India|United Arab Emirates', arc=((74.6, 24.9), (56.3, 25.1), at(i, 'UAE', -0.5), TEAL))
    src(c, t, 'Chittorgarh (27 Nov 26) · FY26 split: Multibagg RHP note (23 Nov 26)', T0 + 1.0, 1720)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place_text(c, 'ONE CLIENT', 'anton', 130, INK, 540, 260, t, 'oc', T0 + 0.05, 'pop')
    th = at(i, 'Hindustan Zinc', -0.2)
    if t > th:
        place(c, label('HINDUSTAN ZINC', TEAL), 540, 420, pp(t, th), -2)
    tp = at(i, 'thirty five', -0.4)
    cx, cy, r = 540, 860, 300
    if t > T0 + 0.2:
        d = ImageDraw.Draw(c)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(222, 215, 200), outline=INK, width=6)
        if t > tp:
            v = 35.35 * eo(prog(t, tp, 1.0))
            d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * v / 100, fill=TEAL, outline=INK, width=6)
            d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=SOFT, outline=INK, width=6)
            place(c, text_img(f'{v:.1f}%', 'anton', 88, TEAL), cx, cy - 14)
            place(c, text_img("OF FY26 REVENUE", 'osw5', 30, GREY), cx, cy + 70)
    tn = at(i, 'not the answer', -0.3)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('BIG. NOT THE ANSWER.', RED, 80, -4, 13), 540, 1320, sc, 0, a)
        place(c, text_img('?', 'anton', 200, RED), 900, 1180, 1 + 0.1 * math.sin(t * 9), -10)
    src(c, t, 'Multibagg RHP note (23 Nov 2026): HZL 35.35% of FY26 revenue', T0 + 1.0, 1720)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place(c, label('3/3', PUR), 540, 200, pp(t, T0 + 0.05), -2)
    dy, a = drop(t, T0 + 0.1, 300)
    if a > 0: place(c, clip(eo(prog(t, T0 + 0.6, 0.5)), 'MATANGI RUBBER', 'IPO THIS WEEK', 'TYRES & TUBES · BSE/NSE'), 540, 400 + dy, 0.9, -2, a)
    t1 = at(i, 'one twenty five', -0.3); tb = at(i, 'price band', -0.3)
    rows = [('ISSUE SIZE', counter(t, t1, 125.16, fmt='₹{:,.0f} CR'), ORG, t1), ('FRESH / OFS', '₹99 CR / ₹26 CR', INK, t1 + 0.6), ('PRICE BAND', '₹163–172', INK, tb)]
    tf = at(i, 'Tyre flaps', -0.3)
    if t < tf:
        fact_card(c, t, t1 - 0.1, 'ma', rows, y=640)
        lot_tag(c, t, tb + 1.0, 'MA')
    else:
        icon_row(c, t, [('flap', 'TYRE FLAPS', tf), ('tube', 'TUBES', at(i, 'tubes', -0.2)), ('tyre', 'BIKE TYRES', at(i, 'bike', -0.2))], 700)
        tm = at(i, 'five plants', -0.3)
        map_scene(c, t, tm, [('DEHRADUN (2)', 78.0, 30.3, ORG, (110, -20), tm + 0.2), ('BHIND (2)', 78.8, 26.6, ORG, (110, 10), tm + 0.5),
                             ('CHENNAI', 80.1, 13.4, ORG, (-110, 0), at(i, 'Chennai', -0.2))], cy=1250)
    src(c, t, 'Chittorgarh (RHP data, 29 Nov 2026) · Groww (25 Nov 2026)', T0 + 1.0, 1720)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    if t > T0 + 0.1:
        p = prog(t, T0 + 0.1, 0.3)
        place(c, text_img('THE ANSWER', 'osw', 64, YEL, 2), 540, 250, 0.6 + 0.4 * eback(p), 0, clamp(p * 3))
    tm = at(i, 'June quarter', -0.3)
    if t > tm:
        place(c, text_img('MATANGI RUBBER', 'anton', 110, CREAM), 540, 400, pp(t, tm))
    tj = at(i, 'J K Tyre', -0.3); te = at(i, 'eighty nine', -0.4)
    cx, cy, r = 540, 840, 280
    if t > tj:
        place(c, label('JK TYRE', RED), 540, 560, pp(t, tj), 2)
    if t > te:
        d = ImageDraw.Draw(c); v = 88.67 * eo(prog(t, te, 1.2))
        d.ellipse((cx - r, cy - r + 60, cx + r, cy + r + 60), fill=(80, 76, 72), outline=CREAM, width=5)
        d.pieslice((cx - r, cy - r + 60, cx + r, cy + r + 60), -90, -90 + 360 * v / 100, fill=RED, outline=CREAM, width=5)
        d.ellipse((cx - 140, cy - 80, cx + 140, cy + 200), fill=(40, 38, 36), outline=CREAM, width=5)
        place(c, text_img(f'{v:.2f}%', 'anton', 92, YEL), cx, cy + 50)
        place(c, text_img('OF REVENUE · APR–JUN 2026', 'type', 28, (200, 194, 182), 1), 540, 1240, pp(t, te + 0.4))
    tw = at(i, 'whole business', -0.6)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('1 CUSTOMER = ALMOST ALL SALES', YEL, 66, -4, 17), 540, 1380, sc, 0, a)
    typed(c, 'Top 10 customers: 96% of FY26 revenue · RHP via Groww', 'type', 26, (200, 194, 182), 1520, t, T0 + 1.5, T0 + 3.0)
    typed(c, 'Not investment advice.', 'type', 28, (200, 194, 182), 1580, t, tw + 0.2, tw + 0.8)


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


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(980, 960), 540, 650, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPOs THIS WEEK · CHEAT SHEET', 'anton', 54, INK), 540, 240)
        d = ImageDraw.Draw(c); d.line((80, 282, 1000, 282), fill=INK, width=4)
        for k, key in enumerate(('SW', 'MO', 'MA')):
            I = IPOS[key]; tk = T0 + 0.3 + 0.25 * k
            if t < tk: continue
            y = 300 + k * 268
            c.alpha_composite(text_img(I['name'], 'anton', 50, I['col'] if key != 'SW' else PUR), (90, y))
            sz = f"₹{I['size']:,.1f} CR" if key == 'MO' else f"₹{I['size']:,.0f} CR"
            c.alpha_composite(text_img(f"{sz} · band {I['band']}", 'osw5', 38, INK), (90, y + 78))
            c.alpha_composite(text_img(f"open {I['dates']} · lot {I['lot']} · lists {I['lists']}", 'osw5', 32, GREY), (90, y + 132))
            cust = {'SW': 'top customer 22.6% (FY26)', 'MO': 'top customer 35.4% (FY26)', 'MA': 'top customer 88.7% (Apr–Jun 26)'}[key]
            c.alpha_composite(text_img(cust, 'mark', 38, RED), (90, y + 180))
            if k < 2: d.line((90, y + 250, 990, y + 250), fill=(220, 214, 200), width=2)
        SS.save_pulse(c, t, T0 + 1.2, 540, 1205, 'SAVE THIS')
    send_frame(c, t, at(i, 'Send this', -0.2), 'the friend who applies to every IPO', y=1400)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1590, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Chittorgarh IPO pages (RHP data) 27–29 Nov 2026 · Groww 25 Nov · Multibagg 23 Nov',
                            'Not a recommendation to apply for any IPO. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1690 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {7}


def slam_times():
    return [0.02, at(0, 'one customer', -0.2), at(2, 'biggest customer', -0.3), at(3, 'one customer problem', -0.3), at(5, 'not the answer', -0.3), at(7, 'whole business', -0.6)] + [STARTS[k] + 0.05 for k in range(1, 8)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('IPO THIS WEEK · 1–4 DEC', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
