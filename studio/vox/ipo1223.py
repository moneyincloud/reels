"""IPO listing report 23 Dec 2026: OYO (Oravel Stays), Fibe (Social Worth), InCred Holdings, Atomberg scoreboard. PCJ paper collage (male VO)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, typed, drop, warn_icon, receipt
from fridge import follow_btn
import saveshare as SS
import defence as DF

SH = ROOT + _os.environ.get('LDIR', 'ipo1223') + '/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
B = STARTS[1:]
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 112, 104); TEAL = (20, 140, 130); ORG = (230, 120, 30); GOLD = (214, 160, 40)
SOFT = (252, 250, 244)


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def src(c, t, txt, t0, y=1720, col=GREY):
    if t <= t0: return
    parts = txt.split(' · ')
    if len(parts) > 1 and text_img(txt, 'type', 24, col, 1).size[0] > 980:
        k = len(parts) // 2
        place_text(c, ' · '.join(parts[:k]), 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)
        place_text(c, ' · '.join(parts[k:]), 'type', 24, col, 540, y + 34, t, None, t0, 'fade', track=1)
    else:
        place_text(c, txt, 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)


# ---------------- assets ----------------
@functools.lru_cache(16)
def clipping(hp, head='IRFC', top='THE MARKET PAGE', sub='RAILWAY FINANCE · NSE: IRFC'):
    w, h = 880, 360
    im = torn_rect(w, h, (234, 228, 212), seed=7, jag=12)
    d = ImageDraw.Draw(im)
    mt = text_img(top, 'pf', 30, INK, 3); im.alpha_composite(mt, (w // 2 - mt.size[0] // 2, 14))
    d.line((40, 66, w - 40, 66), fill=INK, width=3); d.line((40, 72, w - 40, 72), fill=INK, width=1)
    st = text_img(sub, 'type', 22, (90, 85, 80), 2); im.alpha_composite(st, (w // 2 - st.size[0] // 2, 78))
    hl = text_img(head, 'pf', 104 if len(head) < 14 else 84, INK)
    hx, hy = w // 2 - hl.size[0] // 2, 112
    if hp > 0: highlight(im, hx + 14, hy + 46, hx + hl.size[0] - 14, hy + hl.size[1] - 6, hp, seed=11, alpha=225)
    im.alpha_composite(hl, (hx, hy))
    r = random.Random(4)
    for col in range(3):
        x0 = 44 + col * 270
        for k in range(4):
            y = 272 + k * 18; ln = r.uniform(170, 240) if k < 3 else r.uniform(80, 150)
            d.line((x0, y, x0 + ln, y), fill=(160, 152, 140), width=7)
    return cutout(im, border=0, shadow=0.36, blur=10, off=(8, 14))


@functools.lru_cache(None)
def qtag(txt, col):
    t = text_img(txt, 'anton', 84, CREAM)
    w, h = t.size[0] + 60, t.size[1] + 16
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=20, fill=col)
    im.alpha_composite(t, (30, 8))
    return cutout(im, border=10, shadow=0.5)


@functools.lru_cache(None)
def ticket(state, line2):
    w, h = 820, 170
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246))
    for y in range(10, h - 10, 18): d.ellipse((150 - 5, y, 150 + 5, y + 10), fill=(225, 218, 204))
    ic = text_img('STEP', 'type', 22, GREY, 2); im.alpha_composite(ic, (75 - ic.size[0] // 2, 30))
    d.rectangle((40, 90, 110, 140), fill=INK); d.polygon([(40, 90), (63, 70), (63, 90), (86, 70), (86, 90), (110, 70), (110, 90)], fill=INK)
    d.rectangle((92, 50, 104, 80), fill=INK)
    a = text_img(state, 'anton', 70, INK); im.alpha_composite(a, (185, 20))
    b = text_img(line2, 'type', 26, GREY, 1); im.alpha_composite(b, (190, 112))
    return cutout(im, border=10, shadow=0.4)


def turbine(c, cx, cy, s, t, col=INK, rpm=1.6):
    d = ImageDraw.Draw(c)
    d.polygon([(cx - 10 * s, cy + 300 * s), (cx + 10 * s, cy + 300 * s), (cx + 4 * s, cy), (cx - 4 * s, cy)], fill=col)
    a0 = t * rpm * 2 * math.pi
    for k in range(3):
        a = a0 + k * 2 * math.pi / 3
        tip = (cx + math.cos(a) * 170 * s, cy + math.sin(a) * 170 * s)
        side = (cx + math.cos(a + 0.12) * 60 * s, cy + math.sin(a + 0.12) * 60 * s)
        side2 = (cx + math.cos(a - 0.05) * 50 * s, cy + math.sin(a - 0.05) * 50 * s)
        d.polygon([(cx, cy), side, tip, side2], fill=col)
    d.ellipse((cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s), fill=RED, outline=col, width=max(2, int(4 * s)))


# grid sheet chart
def grid_sheet(w, h):
    im = Image.new('RGBA', (w, h), (252, 250, 244, 255)); d = ImageDraw.Draw(im)
    for x in range(0, w, 30): d.line((x, 0, x, h), fill=(205, 218, 228), width=1)
    for y in range(0, h, 30): d.line((0, y, w, y), fill=(205, 218, 228), width=1)
    return im


@functools.lru_cache(4)
def sheet_cut(w, h): return cutout(grid_sheet(w, h), border=0, shadow=0.3)


def hand_chart(c, t, ox, oy, w, h, vals, labels, vmin, vmax, f, col=INK, fill=YEL):
    """f in 0..1 reveal; returns tip point"""
    n = len(vals)
    def P(i, v): return (ox + 90 + (w - 160) * i / (n - 1), oy + h - 70 - (v - vmin) / (vmax - vmin) * (h - 140))
    d = ImageDraw.Draw(c)
    d.line((ox + 80, oy + h - 70, ox + w - 50, oy + h - 70), fill=INK, width=4)
    for i, lb in enumerate(labels):
        if lb:
            li = text_img(lb, 'type', 24, (90, 85, 80), 1); x, _ = P(i, vmin); c.alpha_composite(li, (int(x - li.size[0] / 2), int(oy + h - 58)))
    pts = []
    for k in range(int(f * (n - 1) * 20) + 1):
        u = k / 20; i = min(int(u), n - 2); s = u - i
        v = vals[i] + (vals[i + 1] - vals[i]) * (s * s * (3 - 2 * s)) + math.sin(k * 1.7) * (vmax - vmin) * 0.006
        pts.append(P(i + s, v))
    if len(pts) > 1:
        poly_fill(c, pts + [(pts[-1][0], oy + h - 70), (pts[0][0], oy + h - 70)], fill, 140)
        stroke(c, pts, 9, col)
        tx, ty = pts[-1]; d.ellipse((tx - 13, ty - 13, tx + 13, ty + 13), fill=RED, outline=INK, width=4)
        return pts[-1]
    return None


# ---------------- IREDA assets ----------------
def sun(c, cx, cy, s, t, col=GOLD):
    d = ImageDraw.Draw(c)
    for k in range(12):
        a = t * 0.8 + k * math.pi / 6
        d.line((cx + math.cos(a) * 70 * s, cy + math.sin(a) * 70 * s, cx + math.cos(a) * 110 * s, cy + math.sin(a) * 110 * s), fill=col, width=max(3, int(10 * s)))
    d.ellipse((cx - 55 * s, cy - 55 * s, cx + 55 * s, cy + 55 * s), fill=YEL, outline=INK, width=max(2, int(5 * s)))


def panel(c, cx, cy, s, col=NAVY):
    d = ImageDraw.Draw(c)
    w, h = 180 * s, 110 * s
    d.polygon([(cx - w / 2, cy), (cx + w / 2, cy), (cx + w / 2 - 30 * s, cy - h), (cx - w / 2 + 30 * s, cy - h)], fill=col, outline=INK)
    for k in range(1, 4):
        x0 = cx - w / 2 + k * w / 4; x1 = cx - w / 2 + 30 * s + k * (w - 60 * s) / 4
        d.line((x0, cy, x1, cy - h), fill=(170, 200, 240), width=max(1, int(3 * s)))
    d.line((cx - w / 2 + 15 * s, cy - h / 2, cx + w / 2 - 15 * s, cy - h / 2), fill=(170, 200, 240), width=max(1, int(3 * s)))
    d.rectangle((cx - 6 * s, cy, cx + 6 * s, cy + 60 * s), fill=INK)


@functools.lru_cache(None)
def step_ticket(num, title, line2, col):
    w, h = 900, 150
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246))
    for y in range(10, h - 10, 18): d.ellipse((140 - 5, y, 140 + 5, y + 10), fill=(225, 218, 204))
    d.ellipse((30, 30, 110, 110), fill=col, outline=INK, width=4)
    nn = text_img(num, 'anton', 56, CREAM); im.alpha_composite(nn, (70 - nn.size[0] // 2, 70 - nn.size[1] // 2))
    a = text_img(title, 'anton', 60, INK); im.alpha_composite(a, (175, 14))
    b = text_img(line2, 'type', 26, GREY, 1); im.alpha_composite(b, (180, 96))
    return cutout(im, border=10, shadow=0.4)


@functools.lru_cache(None)
def risk_card(title, big, sub, col):
    w, h = 900, 230
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246))
    d.rectangle((0, 0, 22, h - 1), fill=col)
    a = text_img(title, 'type', 28, GREY, 2); im.alpha_composite(a, (50, 20))
    b = text_img(big, 'anton', 84, col); im.alpha_composite(b, (50, 60))
    s_ = text_img(sub, 'osw5', 32, INK); im.alpha_composite(s_, (50, 172))
    return cutout(im, border=10, shadow=0.4)


# ---------------- IPO 25 Nov assets ----------------
PURP = (110, 50, 150)


def fill_meter(c, t, t0, cx, cy, w, frac, col, label, sub):
    """quota meter: box = 100% of the quota; fills to frac (can exceed 1 visually capped)"""
    q = eo(prog(t, t0, 1.1)); d = ImageDraw.Draw(c)
    x0, y0, x1, y1 = cx - w // 2, cy - 55, cx + w // 2, cy + 55
    d.rounded_rectangle((x0 + 8, y0 + 10, x1 + 8, y1 + 10), 18, fill=(200, 192, 178))
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=(254, 252, 246), outline=INK, width=6)
    fw = int((w - 20) * min(frac, 1.0) * q)
    if fw > 6: d.rounded_rectangle((x0 + 10, y0 + 10, x0 + 10 + fw, y1 - 10), 12, fill=col)
    pct = text_img(f'{frac * 100 * q:.0f}%', 'anton', 78, INK); c.alpha_composite(pct, (int(x1 - pct.size[0] - 24), int(cy - pct.size[1] / 2)))
    lb = text_img(label, 'osw5', 34, INK); c.alpha_composite(lb, (int(x0), int(y0 - 56)))
    sb = text_img(sub, 'type', 24, GREY, 1); c.alpha_composite(sb, (int(x0), int(y1 + 18)))


def coal_cart(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); bob = math.sin(t * 6) * 3 * s
    r = random.Random(3)
    for k in range(14):
        x = cx + r.uniform(-120, 120) * s; y = cy - 70 * s + r.uniform(-30, 10) * s + bob
        rr = r.uniform(22, 38) * s
        d.polygon([(x - rr, y), (x - rr * 0.3, y - rr), (x + rr * 0.8, y - rr * 0.6), (x + rr, y + rr * 0.3), (x, y + rr * 0.6)], fill=(40, 38, 36), outline=INK)
    d.polygon([(cx - 170 * s, cy - 60 * s + bob), (cx + 170 * s, cy - 60 * s + bob), (cx + 130 * s, cy + 70 * s + bob), (cx - 130 * s, cy + 70 * s + bob)], fill=ORG, outline=INK, width=max(2, int(6 * s)))
    for wx in (-85, 85):
        a = t * 4
        x, y = cx + wx * s, cy + 90 * s
        d.ellipse((x - 34 * s, y - 34 * s, x + 34 * s, y + 34 * s), fill=INK)
        d.line((x, y, x + math.cos(a) * 26 * s, y + math.sin(a) * 26 * s), fill=CREAM, width=max(2, int(5 * s)))
    d.line((cx - 260 * s, cy + 128 * s, cx + 260 * s, cy + 128 * s), fill=INK, width=max(2, int(8 * s)))


def leaf(c, cx, cy, s, rot, col=GRN):
    d = ImageDraw.Draw(c); pts = []
    for k in range(25):
        u = k / 24; x = (u - 0.5) * 160 * s; y = math.sin(u * math.pi) * 45 * s
        pts.append((x, -y))
    pts += [((0.5 - k / 24) * 160 * s, math.sin((1 - k / 24) * math.pi) * 45 * s) for k in range(25)]
    ca, sa = math.cos(rot), math.sin(rot)
    P = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    d.polygon(P, fill=col, outline=INK)
    d.line((cx - 80 * s * ca, cy - 80 * s * sa, cx + 80 * s * ca, cy + 80 * s * sa), fill=INK, width=max(2, int(4 * s)))


def sprayer(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((cx - 60 * s, cy - 90 * s, cx + 60 * s, cy + 110 * s), int(26 * s), fill=TEAL, outline=INK, width=max(2, int(6 * s)))
    d.rectangle((cx - 20 * s, cy - 130 * s, cx + 20 * s, cy - 90 * s), fill=INK)
    d.line((cx + 20 * s, cy - 120 * s, cx + 110 * s, cy - 150 * s), fill=INK, width=max(2, int(10 * s)))
    r = random.Random(int(t * 12))
    for k in range(18):
        a = r.uniform(-0.5, 0.4); L = r.uniform(30, 150) * s
        x, y = cx + 115 * s + math.cos(a) * L, cy - 152 * s + math.sin(a) * L
        d.ellipse((x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s), fill=(120, 190, 230))
    lb = text_img('CROP', 'anton', int(40 * s) + 1, CREAM); c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(cy - 10 * s)))


def sub_bars(c, t, rows, base, x0, gap, maxv, hmax, t_list, onex=True):
    """rows: (label, value, colour); bar heights scale by value (capped), 1x line drawn"""
    d = ImageDraw.Draw(c)
    if onex:
        y1 = base - hmax / maxv * 1.0 if maxv else base
        for xx in range(x0 - 130, x0 + gap * (len(rows) - 1) + 130, 34): d.line((xx, y1, xx + 18, y1), fill=INK, width=4)
        tl = text_img('1x', 'anton', 34, INK); c.alpha_composite(tl, (x0 - 130, int(y1 - 44)))
        lg = text_img('dashed line = 1x, fully booked', 'type', 24, GREY, 1); c.alpha_composite(lg, (540 - lg.size[0] // 2, int(base + 70)))
    for k, (lab, v, col) in enumerate(rows):
        tk = t_list[k]
        if t < tk: continue
        ph = eo(prog(t, tk, 0.7)); hg = int(max(10, min(v, maxv) / maxv * hmax) * ph); x = x0 + k * gap
        d.rounded_rectangle((x - 90, base - hg, x + 90, base), 14, fill=col, outline=INK, width=5)
        vv = v * ph
        ly = base - hg - 46
        if onex and v < 1.0: ly = min(ly, base - hmax / maxv - 46)
        place(c, text_img(f'{vv:.2f}x', 'anton', 58, INK), x, ly)
        place(c, text_img(lab, 'osw5', 32, INK), x, base + 34)


@functools.lru_cache(None)
def score_row(lab, sub, col):
    w, h = 940, 150
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=(28, 30, 34), outline=col, width=6)
    a = text_img(lab, 'anton', 52, CREAM); im.alpha_composite(a, (34, 18))
    b = text_img(sub, 'type', 24, (190, 184, 172), 1); im.alpha_composite(b, (36, 96))
    return cutout(im, border=6, shadow=0.45)


def score_line(c, t, t0, y, lab, sub, price, pct, col, v0=None):
    q = pp(t, t0, 0.35, 1.3)
    if q <= 0: return
    jx, jy, jr = jit(('sr', lab), t, 1.0, 0.2)
    place(c, score_row(lab, sub, col), 540 + jx, y + jy, q, jr * 0.5)
    if q < 0.6: return
    v = roll_number(t, t0 + 0.1, 0.8, v0 if v0 is not None else price * 0.9, price)
    pi = text_img(f'₹{v:,.2f}', 'anton', 60, YEL); c.alpha_composite(pi, (int(440 + jx), int(y - pi.size[1] / 2 + jy)))
    if pct is not None:
        pc = text_img(pct, 'anton', 60, col); c.alpha_composite(pc, (int(985 - pc.size[0] + jx), int(y - pc.size[1] / 2 + jy)))


def roll_number(t, t0, dur, v0, v1): return v0 + (v1 - v0) * eo(prog(t, t0, dur))


# ---------------- 9 Dec 2026 icons ----------------
def tyre(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); a0 = t * 2.4
    R = 150 * s
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(38, 36, 34), outline=INK, width=max(2, int(6 * s)))
    for k in range(20):
        a = a0 + k * math.pi / 10
        x0, y0 = cx + math.cos(a) * R * 0.86, cy + math.sin(a) * R * 0.86
        x1, y1 = cx + math.cos(a + 0.12) * R * 0.98, cy + math.sin(a + 0.12) * R * 0.98
        d.line((x0, y0, x1, y1), fill=(90, 86, 80), width=max(2, int(8 * s)))
    r2 = R * 0.55
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=(200, 196, 188), outline=INK, width=max(2, int(5 * s)))
    for k in range(5):
        a = a0 + k * 2 * math.pi / 5
        d.line((cx, cy, cx + math.cos(a) * r2 * 0.9, cy + math.sin(a) * r2 * 0.9), fill=INK, width=max(2, int(8 * s)))
    d.ellipse((cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s), fill=RED, outline=INK, width=3)


def tube_icon(c, cx, cy, s, t):
    """cream tube + squeeze blob"""
    d = ImageDraw.Draw(c); wob = math.sin(t * 4) * 4 * s
    d.polygon([(cx - 70 * s, cy - 150 * s), (cx + 70 * s, cy - 150 * s), (cx + 50 * s, cy + 110 * s), (cx - 50 * s, cy + 110 * s)],
              fill=(250, 248, 240), outline=INK)
    d.line((cx - 70 * s, cy - 150 * s, cx + 70 * s, cy - 150 * s), fill=INK, width=max(2, int(10 * s)))
    d.rectangle((cx - 60 * s, cy - 60 * s, cx + 55 * s, cy + 10 * s), fill=TEAL)
    d.rectangle((cx - 26 * s, cy + 110 * s, cx + 26 * s, cy + 160 * s), fill=INK)
    bl = 20 * s + 10 * s * (0.5 + 0.5 * math.sin(t * 3))
    d.ellipse((cx - bl, cy + 170 * s + wob, cx + bl, cy + 170 * s + 1.6 * bl + wob), fill=(245, 245, 250), outline=INK, width=3)
    lb = text_img('CREAM', 'anton', int(36 * s) + 1, CREAM); c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(cy - 50 * s)))


def transformer_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rectangle((cx - 120 * s, cy - 90 * s, cx + 120 * s, cy + 110 * s), fill=(110, 120, 130), outline=INK, width=max(2, int(6 * s)))
    for k in range(7):
        x = cx - 105 * s + k * 35 * s
        d.rectangle((x, cy - 70 * s, x + 14 * s, cy + 90 * s), fill=(150, 160, 170), outline=INK)
    for k, x in enumerate((-70, 0, 70)):
        xx = cx + x * s
        d.rectangle((xx - 14 * s, cy - 170 * s, xx + 14 * s, cy - 90 * s), fill=(230, 226, 214), outline=INK, width=3)
        for j in range(4): d.line((xx - 22 * s, cy - 160 * s + j * 18 * s, xx + 22 * s, cy - 160 * s + j * 18 * s), fill=INK, width=3)
    # spark
    if int(t * 6) % 3 == 0:
        d.polygon([(cx + 150 * s, cy - 180 * s), (cx + 120 * s, cy - 120 * s), (cx + 150 * s, cy - 125 * s), (cx + 125 * s, cy - 60 * s), (cx + 185 * s, cy - 140 * s), (cx + 152 * s, cy - 135 * s)], fill=YEL, outline=INK)
    # rail track
    d.line((cx - 260 * s, cy + 150 * s, cx + 260 * s, cy + 150 * s), fill=INK, width=max(2, int(8 * s)))
    for k in range(-6, 7):
        x = cx + k * 40 * s - (t * 60 * s) % (40 * s)
        d.line((x, cy + 140 * s, x, cy + 165 * s), fill=(120, 90, 60), width=max(2, int(8 * s)))


def hotel_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rectangle((cx - 110 * s, cy - 160 * s, cx + 110 * s, cy + 130 * s), fill=NAVY, outline=INK, width=max(2, int(6 * s)))
    for r_ in range(5):
        for k in range(4):
            x = cx - 85 * s + k * 48 * s; y = cy - 140 * s + r_ * 48 * s
            lit = (int(t * 2 + r_ * 3 + k * 7) % 5) != 0
            d.rectangle((x, y, x + 26 * s, y + 30 * s), fill=YEL if lit else (60, 70, 100))
    d.rectangle((cx - 30 * s, cy + 70 * s, cx + 30 * s, cy + 130 * s), fill=(240, 236, 226), outline=INK, width=3)
    sg = text_img('HOTEL', 'anton', int(34 * s) + 1, INK)
    d.rectangle((cx - sg.size[0] / 2 - 12, cy - 210 * s, cx + sg.size[0] / 2 + 12, cy - 165 * s), fill=CREAM, outline=INK, width=3)
    c.alpha_composite(sg, (int(cx - sg.size[0] / 2), int(cy - 210 * s)))
    # phone with booking tick
    px, py = cx + 190 * s, cy + 20 * s + math.sin(t * 3) * 6 * s
    d.rounded_rectangle((px - 50 * s, py - 90 * s, px + 50 * s, py + 90 * s), int(14 * s), fill=INK)
    d.rectangle((px - 40 * s, py - 70 * s, px + 40 * s, py + 65 * s), fill=(250, 248, 240))
    d.line((px - 20 * s, py, px - 4 * s, py + 18 * s, px + 24 * s, py - 22 * s), fill=GRN, width=max(2, int(9 * s)))




def diaper_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); bob = math.sin(t * 3) * 5 * s
    P = [(-130, -90), (130, -90), (110, 0), (60, 110), (-60, 110), (-110, 0)]
    P = [(cx + x * s, cy + y * s + bob) for x, y in P]
    d.polygon(P, fill=(250, 250, 255), outline=INK); d.line(P + [P[0]], fill=INK, width=max(2, int(8 * s)))
    for sx in (-1, 1):
        x0 = cx + sx * 115 * s
        d.rounded_rectangle((min(x0, x0 + sx * 50 * s), cy - 88 * s + bob, max(x0, x0 + sx * 50 * s), cy - 50 * s + bob), int(8 * s), fill=(120, 180, 240), outline=INK, width=4)
    d.arc((cx - 60 * s, cy - 70 * s + bob, cx + 60 * s, cy + 10 * s + bob), 20, 160, fill=(120, 180, 240), width=max(2, int(8 * s)))
    for k in range(4):
        a = t * 1.5 + k * 1.6
        x, y = cx + math.cos(a) * 170 * s, cy - 120 * s + math.sin(a * 1.3) * 30 * s - k * 10 * s
        d.ellipse((x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s), outline=(120, 180, 240), width=max(2, int(4 * s)))


# ---------------- 23 Dec 2026 data ----------------
# NSE daily OHLC via INDmoney (retrieved 23 Dec 2026 06:44 IST). Listing opens cross-checked:
# OYO: Groww / HDFC Sky (18 Dec) NSE ₹13.50; Fibe: Groww (17 Dec) NSE ₹177.95; InCred: Groww / Univest (16 Dec) NSE ₹129.80;
# Atomberg: Angel One / Kotak Neo (18 Dec) NSE ₹166.
DATA = {
    'OYO': dict(issue=13, open=13.50, close=14.68, now=15.11, sub=1.89),
    'FIBE': dict(issue=179, open=177.95, close=193.24, now=198.50, sub=2.79),
    'INCRED': dict(issue=130, open=129.80, close=141.09, now=141.91, sub=4.41),
    'ATOM': dict(issue=127, open=166.0, close=178.07, now=168.42, sub=132.55),
}


def pct(a, b): return f'{(a / b - 1) * 100:+.1f}%'


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


@functools.lru_cache(None)
def rank_tag(n, name, col):
    w, h = 900, 130
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246), outline=INK, width=5)
    d.ellipse((18, 12, 124, 118), fill=col, outline=INK, width=5)
    a = text_img(n, 'anton', 72 if len(n) < 2 else 52, CREAM); im.alpha_composite(a, (71 - a.size[0] // 2, 65 - a.size[1] // 2))
    b = text_img(name, 'anton', 64 if len(name) < 18 else 52, INK); im.alpha_composite(b, (150, 65 - b.size[1] // 2))
    return cutout(im, border=8, shadow=0.4)


def side_facts(c, t, x, y0, rows):
    for k, (txt, t0, big) in enumerate(rows):
        if t > t0:
            place(c, text_img(txt, 'osw5' if big else 'type', 36 if big else 28, INK if big else GREY, 0 if big else 1), x, y0 + k * 52, pp(t, t0))


# ---------------- icons (drawn, no logos) ----------------
def loan_phone(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); bob = math.sin(t * 3) * 6 * s
    py = cy + bob
    d.rounded_rectangle((cx - 95 * s, py - 170 * s, cx + 95 * s, py + 170 * s), int(26 * s), fill=INK)
    d.rectangle((cx - 80 * s, py - 140 * s, cx + 80 * s, py + 130 * s), fill=(250, 248, 240))
    d.rounded_rectangle((cx - 64 * s, py - 120 * s, cx + 64 * s, py - 40 * s), int(10 * s), fill=TEAL)
    rs = text_img('₹', 'anton', max(8, int(64 * s)), CREAM); c.alpha_composite(rs, (int(cx - rs.size[0] / 2), int(py - 80 * s - rs.size[1] / 2)))
    for k in range(3):
        y = py - 15 * s + k * 34 * s
        d.rounded_rectangle((cx - 64 * s, y, cx + (64 - 40 * k) * s, y + 16 * s), int(6 * s), fill=(205, 198, 186))
    # approve button pulses
    q = 0.5 + 0.5 * math.sin(t * 4)
    d.rounded_rectangle((cx - 60 * s, py + 80 * s, cx + 60 * s, py + 118 * s), int(12 * s), fill=GRN if q > 0.3 else (90, 170, 110))
    # coins flying out
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1.0
        x = cx + 120 * s + ph * 60 * s; y = py - 60 * s - ph * 120 * s + k * 50 * s
        r = 22 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD, outline=INK, width=max(2, int(4 * s)))


def bank_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.polygon([(cx - 170 * s, cy - 70 * s), (cx, cy - 170 * s), (cx + 170 * s, cy - 70 * s)], fill=(214, 206, 190), outline=INK)
    d.line([(cx - 170 * s, cy - 70 * s), (cx, cy - 170 * s), (cx + 170 * s, cy - 70 * s), (cx - 170 * s, cy - 70 * s)], fill=INK, width=max(2, int(6 * s)))
    for k in range(4):
        x = cx - 120 * s + k * 80 * s
        d.rectangle((x - 18 * s, cy - 55 * s, x + 18 * s, cy + 90 * s), fill=(240, 236, 226), outline=INK, width=max(2, int(4 * s)))
    d.rectangle((cx - 185 * s, cy + 90 * s, cx + 185 * s, cy + 125 * s), fill=(214, 206, 190), outline=INK, width=max(2, int(5 * s)))
    rs = text_img('₹', 'anton', max(8, int(60 * s)), RED); c.alpha_composite(rs, (int(cx - rs.size[0] / 2), int(cy - 125 * s)))
    # coin stack growing
    n = 3 + int((t * 2) % 4)
    for k in range(n):
        y = cy + 110 * s - k * 22 * s
        d.ellipse((cx + 200 * s, y - 14 * s, cx + 290 * s, y + 14 * s), fill=GOLD, outline=INK, width=max(2, int(3 * s)))


def fan_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rectangle((cx - 8 * s, cy - 190 * s, cx + 8 * s, cy - 40 * s), fill=INK)
    d.rounded_rectangle((cx - 50 * s, cy - 200 * s, cx + 50 * s, cy - 180 * s), int(6 * s), fill=INK)
    a0 = t * 5.0
    for k in range(3):
        a = a0 + k * 2 * math.pi / 3
        tip = (cx + math.cos(a) * 230 * s, cy + math.sin(a) * 60 * s)
        p1 = (cx + math.cos(a + 0.25) * 60 * s, cy + math.sin(a + 0.25) * 18 * s)
        p2 = (cx + math.cos(a - 0.25) * 60 * s, cy + math.sin(a - 0.25) * 18 * s)
        t1 = (cx + math.cos(a + 0.08) * 230 * s, cy + math.sin(a + 0.08) * 60 * s)
        d.polygon([p1, t1, tip, p2], fill=(236, 232, 222), outline=INK)
    d.ellipse((cx - 52 * s, cy - 30 * s, cx + 52 * s, cy + 30 * s), fill=ORG, outline=INK, width=max(2, int(5 * s)))
    # breeze lines
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1.0
        y = cy + 80 * s + k * 40 * s + ph * 40 * s
        d.arc((cx - 120 * s, y - 20 * s, cx + 120 * s, y + 20 * s), 20, 160, fill=BLUE, width=max(2, int(5 * s)))
    lb = text_img('BLDC', 'anton', max(8, int(34 * s)), INK)
    d.rounded_rectangle((cx + 110 * s, cy - 150 * s, cx + 110 * s + lb.size[0] + 24, cy - 150 * s + lb.size[1] + 10), 8, fill=YEL, outline=INK, width=3)
    c.alpha_composite(lb, (int(cx + 110 * s + 12), int(cy - 150 * s + 4)))


# ---------------- scenes ----------------
def s1(c, t):
    i = 0; D = DATA['FIBE']
    words_line(c, t, [("OPENED", RED, 0.05), ("BELOW", RED, 0.2), ("ISSUE", INK, 0.35)], 'anton', 104, 260, key='h1')
    jx, jy, jr = jit('bigw', t, 1.5, 0.3)
    v1 = roll_number(t, 0.0, 1.2, -0.6, 10.9)
    place(c, text_img(f'{v1:+.1f}%', 'anton', 230, GRN if v1 > 0 else RED), 540 + jx, 560 + jy, 1.0 + 0.04 * math.sin(t * 5), -3 + jr)
    place(c, text_img('FIBE · issue ₹179, now ₹198.50 (22 Dec)', 'osw5', 40, INK), 540, 730, pp(t, 0.5))
    if t > 0.6:
        place(c, score_row('NSE OPEN ₹177.95', 'listing day 17 Dec 2026 · below the ₹179 issue price', RED), 540, 900, pp(t, 0.6, 0.35, 1.3), -1)
    tv = at(i, 'verdict', -0.25)
    if t > tv:
        sc, a2 = slam(t, tv); place(c, stamp_c('LISTING-DAY VERDICT: WRONG?', RED, 60, -5, 11), 540, 1160, sc, 0, a2)
        place(c, text_img('?', 'anton', 220, RED), 880, 1380, 1.0 + 0.06 * math.sin(t * 9), 6 * math.sin(t * 3))
        place(c, qtag('4 IPOs', INK), 380, 1380, pp(t, tv + 0.2, 0.35, 1.3) * 0.7, -4)
    src(c, t, 'NSE prices via INDmoney (22 Dec 2026 close) · open: Groww (17 Dec 2026)', 1.2, 1560)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    dy, a = drop(t, T0 + 0.05, 300)
    if a > 0:
        hp = round(prog(t, T0 + 0.6, 0.5) * 20) / 20
        place(c, clipping(hp, 'SCOREBOARD', 'IPO LISTING REPORT', 'MAINBOARD LISTINGS · 16-18 DEC 2026 · NSE'), 540, 390 + dy, 0.82, -2, a)
    tc = at(i, 'issue price', -0.1)
    for k, (lab, col) in enumerate((('ISSUE', GREY), ('LISTING DAY', YEL), ('22 DEC', GRN))):
        tk = tc + 0.35 * k
        if t > tk:
            place(c, qtag(lab, INK if k != 1 else RED), 200 + k * 340 if k != 1 else 530, 680, pp(t, tk, 0.35, 1.3) * 0.62, (-3, 2, -2)[k])
            if k < 2: place(c, text_img('>', 'anton', 80, INK), 360 + k * 340, 680, pp(t, tk + 0.15))
    tn = at(i, 'First', -0.2)
    if t > tn:
        jx, jy, jr = jit('r4', t, 1.0, 0.2)
        place(c, rank_tag('1', 'OYO (ORAVEL STAYS)', NAVY), 540 + jx, 860 + jy, pp(t, tn, 0.35, 1.3), -1.5 + jr)
    td = at(i, 'hotel', -0.2)
    if t > td:
        q = eo(prog(t, td, 0.5)); hotel_icon(c, 270, 1220, 0.95 * q + 0.01, t)
        side_facts(c, t, 760, 1080, [('hotel booking platform', td + 0.1, True), ('OYO Rooms, Townhouse...', td + 0.4, False),
                                     ('₹3,350 Cr IPO, all fresh', td + 0.7, False), ('listed 18 Dec 2026', td + 1.0, False)])
    tr = at(i, 'thirteen rupees', -0.1)
    if t > tr:
        sc, a2 = slam(t, tr); place(c, stamp_c('ISSUE ₹13', RED, 80, 6, 21), 780, 1400, sc, 0, a2)
    src(c, t, 'Business + size: Chittorgarh (RHP data), HDFC Sky (18 Dec 2026)', T0 + 1.0, 1560)


def s3(c, t):
    i = 2; T0 = STARTS[i]; D = DATA['OYO']
    words_line(c, t, [("OYO", NAVY, T0 + 0.05), ("SCORE", INK, T0 + 0.2)], 'anton', 110, 260, key='oy')
    tb = at(i, 'Booked', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 1.89x', BLUE, 62, -4, 31), 540, 400, sc, 0, a2)
    score_line(c, t, T0 + 0.3, 560, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 740, 'NSE OPEN', 'listing day, 18 Dec 2026', D['open'], pct(D['open'], D['issue']), YEL, D['issue'])
    score_line(c, t, at(i, 'closed day', -0.2), 920, 'DAY-1 CLOSE', 'NSE, 18 Dec 2026', D['close'], pct(D['close'], D['issue']), ORG, D['open'])
    score_line(c, t, at(i, 'now', -0.2), 1100, 'NOW (22 DEC)', 'NSE close, 22 Dec 2026', D['now'], pct(D['now'], D['issue']), GRN, D['close'])
    td = at(i, 'Up sixteen', -0.1)
    if t > td:
        sc, a2 = slam(t, td); place(c, stamp_c('+16.2% vs ISSUE', GRN, 96, -6, 33), 540, 1340, sc, 0, a2)
    src(c, t, 'Subscription 1.89x (QIB 1.71x, NII 1.58x, retail 2.88x): Chittorgarh, HDFC Sky · prices: NSE via INDmoney', T0 + 1.0, 1560)


def s4(c, t):
    i = 3; T0 = STARTS[i]; D = DATA['FIBE']
    tw = at(i, 'strange', -0.2)
    words_line(c, t, [("THE", INK, T0 + 0.05), ("STRANGE", RED, tw), ("PART", INK, tw + 0.15)], 'anton', 110, 260, key='st')
    tn = at(i, 'Fibe', -0.2)
    if t > tn:
        jx, jy, jr = jit('r2', t, 1.0, 0.2)
        place(c, rank_tag('2', 'FIBE (SOCIAL WORTH)', TEAL), 540 + jx, 420 + jy, pp(t, tn, 0.35, 1.3), 1.2 + jr)
        q = eo(prog(t, tn + 0.2, 0.6)); loan_phone(c, 250, 740, 0.85 * q + 0.01, t)
        side_facts(c, t, 740, 620, [('app-based personal loans', at(i, 'loan app', 0.0), True), ('AUM ₹10,854 Cr (Sep 2026)', at(i, 'loan app', 0.4), False),
                                    ('₹1,418.81 Cr IPO', at(i, 'loan app', 0.8), False), ('listed 17 Dec 2026', at(i, 'loan app', 1.2), False)])
    score_line(c, t, at(i, 'issue price', -0.2), 1060, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'seventy seven', -0.4), 1240, 'NSE OPEN', 'listing day, 17 Dec 2026', D['open'], pct(D['open'], D['issue']), RED, D['issue'])
    tb = at(i, 'below', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('OPENED BELOW ISSUE', RED, 64, -5, 41), 540, 1440, sc, 0, a2)
    src(c, t, 'Business, size + open: Groww (17 Dec 2026) · AUM: company RHP via Groww', T0 + 1.0, 1590)


def s5(c, t):
    i = 4; T0 = STARTS[i]; D = DATA['FIBE']
    words_line(c, t, [("FIBE", TEAL, T0 + 0.05), ("AFTER", INK, T0 + 0.2), ("DAY 1", INK, T0 + 0.35)], 'anton', 100, 260, key='fa')
    place(c, sheet_cut(940, 620), 540, 720, pp(t, T0 + 0.1, 0.35, 1.2))
    vals = [D['issue'], D['open'], D['close'], 191.24, 197.74, D['now']]
    labs = ['IPO', 'OPEN', '17 DEC', '18 DEC', '21 DEC', '22 DEC']
    f = eo(prog(t, T0 + 0.4, max(0.5, at(i, 'Now', 0.3) - T0 - 0.4)))
    hand_chart(c, t, 70, 410, 940, 620, vals, labs, 170, 205, f, TEAL, (190, 235, 225))
    d = ImageDraw.Draw(c); y179 = 410 + 620 - 70 - (179 - 170) / 35 * (620 - 140)
    for xx in range(150, 990, 34): d.line((xx, y179, xx + 18, y179), fill=RED, width=3)
    place(c, text_img('issue ₹179', 'type', 26, RED, 1), 900, y179 + 26, pp(t, T0 + 0.6))
    tc = at(i, 'ninety three', -0.3)
    if t > tc:
        place(c, score_row('DAY-1 CLOSE ₹193.24', 'NSE, 17 Dec 2026 · +8.0% vs issue', ORG), 540, 1150, pp(t, tc, 0.35, 1.3), -0.6)
    tn = at(i, 'Up eleven', -0.1)
    if t > tn:
        sc, a2 = slam(t, tn); place(c, stamp_c('NOW ₹198.50 · +10.9%', GRN, 70, 4, 51), 540, 1360, sc, 0, a2)
    tb = at(i, 'discount', -0.1)
    if t > tb:
        place(c, text_img('subscribed 2.79x (QIB 7.37x · NII 2.09x · retail 0.58x)', 'osw5', 32, INK), 540, 1490, pp(t, tb))
    src(c, t, 'NSE daily closes via INDmoney (22 Dec 2026) · subscription: Groww (14 Dec 2026, 7 PM)', T0 + 1.0, 1600)


def s6(c, t):
    i = 5; T0 = STARTS[i]; D = DATA['INCRED']
    jx, jy, jr = jit('r3', t, 1.0, 0.2)
    place(c, rank_tag('3', 'INCRED HOLDINGS', BLUE), 540 + jx, 260 + jy, pp(t, T0 + 0.05, 0.35, 1.3), -1.2 + jr)
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.6)); bank_icon(c, 250, 560, 0.8 * q + 0.01, t)
        side_facts(c, t, 760, 460, [('lender: personal, student,', at(i, 'lender', 0.0), True), ('MSME + business loans', at(i, 'lender', 0.3), False),
                                    ('₹1,494.05 Cr IPO', at(i, 'lender', 0.7), False), ('listed 16 Dec 2026', at(i, 'lender', 1.0), False)])
    tb = at(i, 'Booked', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 4.41x', BLUE, 66, -4, 61), 540, 790, sc, 0, a2)
    score_line(c, t, at(i, 'Booked', 0.6), 960, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 1140, 'NSE OPEN', 'listing day, 16 Dec 2026', D['open'], pct(D['open'], D['issue']), RED, D['issue'])
    score_line(c, t, at(i, 'Now', -0.2), 1320, 'NOW (22 DEC)', 'day-1 close ₹141.09 (+8.5%)', D['now'], pct(D['now'], D['issue']), GRN, D['open'])
    tn = at(i, 'Now up', 0.4)
    if t > tn:
        sc, a2 = slam(t, tn); place(c, stamp_c('2 DISCOUNT OPENERS · BOTH UP', GRN, 50, 3, 63), 540, 1500, sc, 0, a2)
    src(c, t, 'Booked 4.41x (QIB 13.05x, NII 1.77x, retail 0.88x) · open: Groww (16 Dec 2026) · prices: NSE via INDmoney', T0 + 1.0, 1630)


def s7(c, t):
    i = 6; T0 = STARTS[i]; D = DATA['ATOM']
    jx, jy, jr = jit('r1', t, 1.0, 0.2)
    place(c, rank_tag('4', 'ATOMBERG TECH', ORG), 540 + jx, 260 + jy, pp(t, T0 + 0.05, 0.35, 1.3), -1 + jr)
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.6)); fan_icon(c, 270, 600, 0.85 * q + 0.01, t)
        side_facts(c, t, 760, 460, [('energy-saving fans', at(i, 'fan maker', -0.1), True), ('+ mixers, purifiers, locks', at(i, 'fan maker', 0.3), False),
                                    ('₹1,329 Cr IPO', at(i, 'fan maker', 0.7), False), ('listed 18 Dec 2026', at(i, 'fan maker', 1.0), False)])
    tb = at(i, 'Booked', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 132.55x', ORG, 74, -4, 71), 540, 850, sc, 0, a2)
        sub_bars(c, t, [('QIB', 143.61, BLUE), ('NII', 146.41, GRN), ('RETAIL', 82.15, ORG)], 1250, 260, 280, 150, 260,
                 [tb + 0.4, tb + 0.6, tb + 0.8], onex=False)
    to = at(i, 'opened', -0.2)
    if t > to:
        place(c, score_row('NSE OPEN ₹166.00 · +30.7%', 'issue ₹127 · listing day 18 Dec 2026', GRN), 540, 1440, pp(t, to, 0.35, 1.3), 0.5)
    src(c, t, 'Subscription: Inc42, Kotak Neo (15-18 Dec 2026) · open: Angel One (18 Dec 2026) · products: Inc42', T0 + 1.0, 1600)


def s8(c, t):
    i = 7; T0 = STARTS[i]; D = DATA['ATOM']
    words_line(c, t, [("THE", INK, T0 + 0.05), ("TWIST", RED, T0 + 0.2)], 'anton', 130, 260, key='tw')
    tb = at(i, 'day one close', -0.3)
    if t > tb:
        place(c, score_row('ATOMBERG DAY-1 CLOSE ₹178.07', 'NSE, 18 Dec 2026', ORG), 540, 470, pp(t, tb, 0.35, 1.3), -0.5)
    td = at(i, 'down five', -0.2)
    if t > td:
        sc, a2 = slam(t, td); place(c, stamp_c('NOW ₹168.42 = -5.4%', RED, 72, -4, 81), 540, 640, sc, 0, a2)
    tu = at(i, 'discount openers', -0.2)
    if t > tu:
        q = pp(t, tu, 0.45, 1.2)
        place(c, SS._card(940, 330), 540, 920, q, 0.4)
        if q > 0.6:
            rows = [('Fibe (opened -0.6%)', '+10.9%', GRN), ('InCred (opened -0.2%)', '+9.2%', GRN), ('OYO (opened +3.8%)', '+16.2%', GRN)]
            for k, (a_, b_, col) in enumerate(rows):
                if t < tu + 0.2 + 0.2 * k: continue
                y = 790 + k * 86
                c.alpha_composite(text_img(a_, 'osw5', 42, INK), (110, y))
                v = text_img(b_, 'anton', 52, col); c.alpha_composite(v, (970 - v.size[0], y - 4))
            place(c, text_img('vs issue, NSE close 22 Dec 2026', 'type', 24, GREY, 1), 540, 1060)
    tv = at(i, 'first minute', -0.2)
    if t > tv:
        sc, a2 = slam(t, tv); place(c, stamp_c('FIRST MINUTE IS NOT THE VERDICT', INK, 70, 4, 83), 540, 1240, sc, 0, a2)
    tw = at(i, 'One week', -0.1)
    if t > tw:
        sc, a2 = slam(t, tw); place(c, stamp_c('ONE WEEK, NOT A RULE', RED, 66, -5, 85), 540, 1420, sc, 0, a2)
    src(c, t, 'NSE prices via INDmoney · past data, not a prediction', T0 + 1.0, 1570)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 860), 540, 600, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPO LISTING REPORT · 23 DEC 2026', 'anton', 52, INK), 540, 230)
        d = ImageDraw.Draw(c); d.line((90, 272, 990, 272), fill=INK, width=4)
        rows = [('OYO: ₹13 > open ₹13.50 > ₹15.11', '+16.2%', GRN), ('Fibe: ₹179 > ₹177.95 > ₹198.50', '+10.9%', GRN),
                ('InCred: ₹130 > ₹129.80 > ₹141.91', '+9.2%', GRN), ('Atomberg: ₹127 > ₹166 > ₹168.42', '+32.6%', GRN),
                ('Atomberg from day-1 close', '-5.4%', RED), ('Below-issue open, not a flop', 'this week', INK),
                ('One week =', 'not a rule', INK)]
        for k, (a_, b_, col) in enumerate(rows):
            tk = T0 + 0.3 + 0.08 * k
            if t < tk: continue
            y = 310 + k * 84
            c.alpha_composite(text_img(a_, 'osw5', 36, INK), (100, y))
            v = text_img(b_, 'anton', 44, col); c.alpha_composite(v, (980 - v.size[0], y - 2))
        SS.save_pulse(c, t, T0 + 1.2, 540, 1080, 'SAVE THIS')
    SS.send_frame(c, t, at(i, 'Send this', -0.3), 'your first-minute IPO judge friend', y=1300)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1530, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Data: NSE via INDmoney (22 Dec 2026), Groww, Chittorgarh, Inc42, Angel One',
                            'Not a recommendation to apply for any IPO. No GMP. I may hold stocks named.',
                            'Not a buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1680 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = set()


def slam_times():
    return [at(0, 'verdict', -0.25), at(1, 'thirteen rupees', -0.1), at(2, 'Booked', -0.1), at(2, 'Up sixteen', -0.1), at(3, 'below', -0.1),
            at(4, 'Up eleven', -0.1), at(5, 'Booked', -0.1), at(6, 'Booked', -0.1), at(7, 'down five', -0.2), at(7, 'first minute', -0.2),
            at(7, 'One week', -0.1)] + [STARTS[k] + 0.05 for k in range(1, 8)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('IPO LISTING REPORT', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def transition(c, t):
    cols = [(RED, INK), (YEL, INK), (INK, RED), (TEAL, YEL), (YEL, RED), (INK, YEL), (RED, YEL), (YEL, INK)]
    for bi, b in enumerate(B):
        d = 0.62
        if abs(t - b) > d / 2 + 0.12: continue
        for layer, delay in ((0, -0.07), (1, 0.0)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SWd, skew = 2050, 320
            xl = (W + 60) + p * (-(SWd + skew) - (W + 60) - 40)
            r = random.Random(bi * 10 + layer + 777)
            left = [(xl + r.uniform(-14, 14) - skew * (y / H), y) for y in range(0, H + 1, 40)]
            right = [(xl + SWd + r.uniform(-14, 14) - skew * (y / H), y) for y in range(H, -1, -40)]
            if layer == 0: left = [(x - 70, y) for x, y in left]; right = [(x + 70, y) for x, y in right]
            poly_fill(c, left + right, cols[bi % len(cols)][layer], 255, S=1)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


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
    header(c, dark, t if not loop else 0); transition(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
