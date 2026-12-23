"""20 small caps entering Nifty Smallcap250 Momentum Quality 100 on 31 Dec 2026 (PCJ paper collage, male VO, teal)."""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np, cv2
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, drop
from fridge import follow_btn
import saveshare as SS, suzlon as SZ, tea as TEA
cv2.setNumThreads(1)
SH = ROOT + 'smallq100/'
SCRIPT = json.load(open(SH + 'script.json')); DURS = json.load(open(SH + 'vo/durs.json'))
LEAD = 0.12; TAILS = [0.2] * 9; TAILS[6] = 2.3
STARTS, VO = [], []; _t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAILS[i]
DUR = _t + 1.2; B = STARTS[1:]
NAVY = (30, 60, 120); GREY = (120, 112, 104); TEAL = (16, 124, 112); GOLD = (214, 160, 40); ORG = (214, 104, 24); PUR = (100, 55, 160); PNK = (190, 50, 110); LT = (200, 194, 182)
label = TEA.label

GROUPS = [('AUTO PARTS', NAVY, ['CRAFTSMAN AUTOMATION', 'MINDA CORPORATION', 'SANSERA ENGINEERING', 'SPR AUTO TECH']),
          ('INDUSTRIAL', TEAL, ['KIRLOSKAR BROTHERS', 'TD POWER SYSTEMS', 'SYRMA SGS', 'GALLANTT ISPAT']),
          ('TECH + MEDIA', PUR, ['CARTRADE TECH', 'TATA ELXSI', 'PVR INOX', 'SUN TV']),
          ('CHEM + PHARMA', PNK, ['AETHER INDUSTRIES', 'PRIVI SPECIALITY', 'WOCKHARDT']),
          ('FINANCE', NAVY, ['IIFL FINANCE', 'KFIN TECH']),
          ('CONSUMER + SUGAR', ORG, ['CUPID', 'THANGAMAYIL', 'BALRAMPUR CHINI'])]
OUT = ['AFFLE 3I', 'C.E. INFO (MAPMYINDIA)', 'CEMINDIA PROJECTS', 'ELGI EQUIPMENTS', 'GILLETTE INDIA', 'HFCL', 'HINDUSTAN COPPER', 'HOME FIRST FINANCE', 'INDIAMART', 'JSW DULUX',
       'LATENT VIEW', 'NARAYANA HRUDAYALAYA', 'NAVA', 'NEWGEN SOFTWARE', 'POLY MEDICURE', 'RAILTEL', 'SAREGAMA', 'SONATA SOFTWARE', 'TECHNO ELECTRIC', 'ZF COMMERCIAL']
FIVE = ['CUPID', 'GALLANTT ISPAT', 'SYRMA SGS', 'TATA ELXSI', 'TD POWER SYSTEMS']
assert sum(len(g[2]) for g in GROUPS) == 20 and len(OUT) == 20


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase); assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def src(c, t, txt, t0, y=1640, col=GREY):
    if t > t0: place_text(c, txt, 'type', 25, col, 540, y, t, None, t0, 'fade', track=1)


def fitimg(s, fn, size, col, maxw):
    while text_w(s, fn, size) > maxw: size -= 2
    return text_img(s, fn, size, col)


@functools.lru_cache(None)
def chip(name, col, w=460, h=104, sz=50, fg=INK):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=(253, 251, 246), outline=INK, width=5)
    d.rounded_rectangle((5, 5, 26, h - 6), 8, fill=col)
    tx = fitimg(name, 'anton', sz, fg, w - 70); im.alpha_composite(tx, (32 + (w - 38 - tx.size[0]) // 2, (h - tx.size[1]) // 2 - 1))
    return cutout(im, border=0, shadow=0.3, blur=6, off=(4, 9))


@functools.lru_cache(None)
def panel(w, h, col=INK, fill=(253, 251, 246)):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=fill, outline=col, width=7)
    return cutout(im, border=0, shadow=0.34, blur=9, off=(6, 13))


@functools.lru_cache(None)
def qcard(k):
    w, h = 170, 220; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=TEAL, outline=INK, width=6)
    d.rounded_rectangle((14, 14, w - 15, h - 15), 12, outline=(120, 220, 200), width=3)
    q = text_img('?', 'anton', 130, YEL); im.alpha_composite(q, ((w - q.size[0]) // 2, (h - q.size[1]) // 2))
    return cutout(im, border=6, shadow=0.35, blur=8)


def qrow(c, t, t0, y, sc=1.0):
    for k in range(5):
        tk = t0 + 0.1 * k
        if t < tk: continue
        place(c, qcard(k), 540 + (k - 2) * 195, y + 9 * math.sin(t * 4 + k), sc * pp(t, tk), (-4, 3, -2, 4, -3)[k] + 2 * math.sin(t * 3 + k))


def strike(c, x0, x1, y, p, w=8):
    if p > 0: marker_line(c, [(x0, y + 4), ((x0 + x1) / 2, y - 3), (x1, y + 3)], p, RED, w)


# ---------------- scenes ----------------
def s1(c, t):
    place(c, label('NSE INDEX CHANGE · DECEMBER 2026', TEAL), 540, 235, 1, -1)
    n = int(20 * eo(prog(t, -0.35, 1.25))); z = 1 + 0.16 * math.exp(-max(0, t - 0.9) * 9) * (t > 0.9)
    place(c, text_img(str(n), 'anton', 470, INK), 548, 520, z); place(c, text_img(str(n), 'anton', 470, TEAL), 536, 508, z)
    place(c, text_img('SMALL CAPS PICKED', 'anton', 122, INK), 540, 850)
    td = at(0, 'NSE index', -0.3)
    if t > td:
        sc, a = slam(t, td); place(c, stamp_c('IN FROM 31 DEC', RED, 84, -4, 3), 540, 1040, sc, 0, a)
    tf = at(0, 'Five', -0.25)
    qrow(c, t, tf, 1285)
    if t > tf + 0.3: place_text(c, '5 also joined another index in Sept', 'mark', 52, INK, 540, 1480, t, 'f5', tf + 0.3, 'slide', rot=-1.5)
    src(c, t, 'Source: NSE Indices press release, 11 Dec 2026', 1.2, 1590)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    words_line(c, t, [('GET THE', INK, T0 + .05), ('NAME', TEAL, T0 + .2), ('RIGHT', TEAL, T0 + .3)], 'anton', 120, 270, key='gn')
    a = at(i, 'Smallcap two', -.3)
    if t > a:
        q = pp(t, a); place(c, panel(920, 480, TEAL), 540, 620, q, -1)
        if q > .7:
            place(c, text_img('THIS ONE', 'type', 34, GREY, 3), 540, 450)
            place(c, text_img('NIFTY SMALLCAP250', 'anton', 98, INK), 540, 555)
            m = at(i, 'Momentum', -.2)
            if t > m:
                highlight(c, 130, 640, 950, 745, prog(t, m, .5), YEL, 5); place(c, text_img('MOMENTUM QUALITY 100', 'anton', 86, INK), 540, 690, pp(t, m))
            if t > m + .8: place(c, text_img('20 IN + 20 OUT ON 31 DECEMBER', 'osw', 42, TEAL), 540, 800, pp(t, m + .8))
    b = at(i, 'Not the', -.25)
    if t > b:
        q = pp(t, b); place(c, panel(920, 400, GREY, (236, 230, 218)), 540, 1130, q, 1)
        if q > .7:
            place(c, text_img('NOT THIS ONE', 'type', 34, GREY, 3), 540, 995); place(c, text_img('NIFTY SMALLCAP 100', 'anton', 92, (90, 84, 78)), 540, 1095)
            strike(c, 170, 910, 1100, prog(t, b + .6, .45), 11)
            s = at(i, 'last big', -.2)
            if t > s: place(c, text_img('LAST BIG RESHUFFLE: 30 SEPT 2026', 'osw', 42, RED), 540, 1220, pp(t, s))
    s = at(i, 'September', -.1)
    if t > s: place_text(c, 'similar names. different lists.', 'mark', 54, INK, 540, 1440, t, 'sn', s, 'slide', rot=-2)
    src(c, t, 'NSE Indices press releases, 10 Aug + 11 Dec 2026', T0 + .8)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    words_line(c, t, [('250', INK, T0 + .05), ('STOCKS IN.', INK, T0 + .15), ('100 PICKED.', TEAL, at(i, 'hundred', -.3))], 'anton', 86, 260, key='fn')
    d = ImageDraw.Draw(c); r = random.Random(4); pick = r.sample(range(250), 100); order = {k: j for j, k in enumerate(pick)}; th = at(i, 'hundred', -.1)
    for k in range(250):
        tk = T0 + .1 + .002 * k
        if t < tk: continue
        x = 120 + (k % 25) * 35; y = 370 + (k // 25) * 35; on = k in order and t > th + .012 * order[k]
        rr = 13 * eo(prog(t, tk, .2)) * (1 + (.35 * (1 - prog(t, th + .012 * order[k], .3)) if on else 0))
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=TEAL if on else (196, 188, 174), outline=INK if on else None, width=2)
    if t > T0 + .8: place(c, text_img('illustration of the filter, not the actual stocks', 'type', 25, GREY, 1), 540, 742)
    m = at(i, 'Price momentum', -.3)
    if t > m:
        q = pp(t, m); place(c, panel(920, 240, NAVY), 540, 910, q, -.8)
        if q > .7:
            place(c, text_img('1. PRICE MOMENTUM', 'anton', 72, NAVY), 430, 865); place(c, text_img('6 and 12 month return, adjusted for volatility', 'osw5', 34, INK), 430, 965)
            pts = [(800, 965), (835, 925), (865, 945), (905, 890), (935, 905), (970, 845)]; marker_line(c, pts, prog(t, m + .2, .8), GRN, 11, True, 32)
    qv = at(i, 'quality', -.3)
    if t > qv:
        q = pp(t, qv); place(c, panel(920, 480, TEAL), 540, 1300, q, .6)
        if q > .7:
            place(c, text_img('2. QUALITY', 'anton', 72, TEAL), 540, 1135)
            for k, (tx, ph) in enumerate((('RETURN ON EQUITY', 'return on'), ('LOW DEBT TO EQUITY', 'low debt'), ('STEADY EPS GROWTH', 'steady'))):
                tk = at(i, ph, -.25)
                if t < tk: continue
                y = 1240 + k * 100; tt = text_img(tx, 'anton', 56, INK); c.alpha_composite(tt, (250, y - tt.size[1] // 2))
                d = ImageDraw.Draw(c); d.rounded_rectangle((160, y - 30, 220, y + 30), 10, outline=INK, width=5)
                marker_line(c, [(170, y), (187, y + 18), (216, y - 26)], prog(t, tk + .1, .25), GRN, 10)
    src(c, t, 'Index method: niftyindices.com', T0 + .8)


def entry(c, t, groups, times, n0, y0):
    """groups pop with the voice; counter shows how many of 20 are revealed"""
    n = n0; y = y0
    for g, tms in zip(groups, times):
        name, col, L = g; t0 = tms[0]
        if t > t0 - .15: place(c, label(name, col), 540, y, pp(t, t0 - .15), -1)
        yy = y + 105
        for k, (s, tk) in enumerate(zip(L, tms)):
            last = k == len(L) - 1 and len(L) % 2
            x = 540 if last else 300 + (k % 2) * 480; ry = yy + (k // 2) * 122
            if t > tk:
                n += 1; place(c, chip(s, col), x, ry, pp(t, tk), (-1, 1, .8, -.8)[k % 4])
        y = yy + ((len(L) + 1) // 2 - 1) * 122 + 122
    return n


def counter(c, t, n):
    c.alpha_composite(text_img('GOING IN', 'anton', 100, INK), (70, 160))
    v = text_img(f'{n}/20', 'anton', 128, TEAL); c.alpha_composite(v, (1010 - v.size[0], 138))


T4 = [[at(3, p, -.2) for p in ('Craftsman', 'Minda', 'Sansera', 'S P R')], [at(3, p, -.2) for p in ('Kirloskar', 'T D', 'Syrma', 'Gallantt')]]
T5 = [[at(4, p, -.2) for p in ('Car Trade', 'Tata', 'PVR', 'Sun TV')], [at(4, p, -.2) for p in ('Aether', 'Privi', 'Wockhardt')], [at(4, p, -.2) for p in ('IIFL', 'K Fin')], [at(4, p, -.2) for p in ('Cupid', 'Thangamayil', 'Balrampur')]]


def s4(c, t):
    n = entry(c, t, GROUPS[:2], T4, 0, 420); counter(c, t, n)
    if t > T4[1][3] + .3: place_text(c, '12 more. keep going...', 'mark', 58, RED, 540, 1290, t, 'mo', T4[1][3] + .3, 'slide', rot=-2)
    src(c, t, 'Effective 31 Dec 2026 · sector tags are ours', STARTS[3] + .5)


def s5(c, t):
    n = entry(c, t, GROUPS[2:], T5, 8, 368); counter(c, t, n)
    src(c, t, 'Effective 31 Dec 2026 · sector tags are ours', STARTS[4] + .3, 1660)


def s6(c, t):
    i = 5; T0 = STARTS[i]; th = at(i, 'HFCL', -.35)
    c.alpha_composite(text_img('GOING OUT', 'anton', 100, INK), (70, 160))
    n = sum(t > T0 + .1 + .07 * k for k in range(20)); v = text_img(f'{n}/20', 'anton', 128, RED); c.alpha_composite(v, (1010 - v.size[0], 138))
    for k, s in enumerate(OUT):
        tk = T0 + .1 + .07 * k
        if t < tk: continue
        x = 300 + (k % 2) * 480; y = 365 + (k // 2) * 82; hot = s in ('HFCL', 'CEMINDIA PROJECTS') and t > th
        place(c, chip(s, RED, 460, 70, 36), x, y, pp(t, tk, .25) * (1 + .05 * math.sin(t * 9) if hot else 1))
        if hot: marker_ellipse(c, x, y, 225, 42, prog(t, th + .1, .4), RED, 8, k)
        elif t > tk + .35: strike(c, x - 180, x + 200, y, prog(t, tk + .35, .25), 6)
    if t > th:
        q = pp(t, th); place(c, panel(940, 340, RED), 540, 1370, q, -.6)
        if q > .7:
            place(c, text_img('HFCL + CEMINDIA', 'anton', 84, INK), 540, 1265)
            a = at(i, 'joined', -.1); b = at(i, 'dropping', -.3)
            if t > a: place(c, text_img('SEPT: JOINED SMALLCAP 100', 'osw', 48, GRN), 540, 1370, pp(t, a))
            if t > b: place(c, text_img('DEC: DROPPED FROM THIS INDEX', 'osw', 48, RED), 540, 1455, pp(t, b))
    src(c, t, 'NSE Indices press releases, 10 Aug + 11 Dec 2026', T0 + .8)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    words_line(c, t, [('WHICH', INK, T0 + .05), ('5', RED, T0 + .15), ('ARE ON', INK, T0 + .25)], 'anton', 140, 300, key='w5')
    words_line(c, t, [('BOTH', TEAL, T0 + .45), ('LISTS?', TEAL, T0 + .6)], 'anton', 170, 490, key='w6')
    qrow(c, t, T0 + .5, 800)
    if t > T0 + .9:
        place(c, label('SEPT: SMALLCAP 100', NAVY), 300, 1010, pp(t, T0 + .9), -2); place(c, label('DEC: MOM. QUALITY 100', TEAL), 775, 1010, pp(t, T0 + 1.1), 2)
    SS.countdown_ring(c, t, B[6] - 3.15, 3, 540, 1270, 140)
    if t > at(i, 'Take', -.2): place_text(c, 'say them before the timer ends', 'mark', 52, INK, 540, 1490, t, 'gs', at(i, 'Take', -.2), 'slide', rot=-1.5)


T8 = [at(7, p, -.2) for p in ('Cupid', 'Gallantt', 'Syrma', 'Tata', 'T D')]


def s8(c, t):
    T0 = STARTS[7]; place(c, text_img('ON BOTH ENTRY LISTS', 'anton', 104, YEL), 540, 250, pp(t, T0 + .02))
    for k, (s, tk) in enumerate(zip(FIVE, T8)):
        if t < tk: continue
        y = 420 + k * 150; q = pp(t, tk); place(c, panel(900, 124, YEL), 540, y, q, (-.8, .8)[k % 2])
        if q > .7:
            place(c, text_img(str(k + 1), 'anton', 76, RED), 155, y - 4); tx = text_img(s, 'anton', 74, INK); c.alpha_composite(tx, (225, y - tx.size[1] // 2 - 4))
            marker_line(c, [(890, y), (910, y + 24), (948, y - 30)], prog(t, tk + .2, .25), GRN, 13)
    b = at(7, 'But index', -.2)
    if t > b:
        sc, a = slam(t, b + .3); place(c, stamp_c('NOT A BUY CALL', RED, 108, -4, 8), 540, 1250, sc, 0, a)
    f = at(7, 'Funds', -.2)
    if t > f: place(c, text_img('Funds tracking it may buy', 'osw', 48, CREAM), 540, 1425, pp(t, f))
    f = at(7, 'the price', -.2)
    if t > f: place(c, text_img('Price can still fall', 'osw', 48, YEL), 540, 1500, pp(t, f))
    src(c, t, 'Sept: Nifty Smallcap 100 · Dec: Smallcap250 Mom. Quality 100', T0 + .5, 1600, LT)


def s9(c, t):
    i = 8; T0 = STARTS[i]; q = pp(t, T0, .4, 1.2); place(c, panel(980, 880), 540, 590, q)
    if q > .7:
        place(c, text_img('IN FROM 31 DEC 2026', 'anton', 72, TEAL), 540, 205); place(c, text_img('NIFTY SMALLCAP250 MOMENTUM QUALITY 100', 'osw', 34, INK), 540, 272)
        d = ImageDraw.Draw(c); d.line((90, 304, 990, 304), fill=INK, width=4); L = sorted(s for g in GROUPS for s in g[2])
        for k, s in enumerate(L):
            if t < T0 + .15 + .02 * k: continue
            x = 85 + (k // 10) * 462; y = 318 + (k % 10) * 64; hot = s in FIVE
            if hot: d.rounded_rectangle((x - 6, y + 2, x + 446, y + 58), 8, fill=YEL)
            c.alpha_composite(text_img(f'{k + 1}', 'osw5', 32, GREY), (x, y + 2)); c.alpha_composite(fitimg(s, 'anton', 40, INK, 375), (x + 48, y - 1))
        place(c, text_img('YELLOW = ALSO JOINED SMALLCAP 100 IN SEPT', 'osw5', 30, INK), 540, 990)
    SS.save_pulse(c, t, at(i, 'Save', .1), 540, 1110)
    s = at(i, 'Send', -.2); SS.send_frame(c, t, s, 'your small cap friend', 1305)
    f = at(i, 'Follow', -.2)
    if t > f: place(c, follow_btn(), 540, 1535, pp(t, f))
    src(c, t, 'Education only. Not a buy/sell call. I may hold some of these.', T0 + .2, 1640, INK)
    src(c, t, 'Source: NSE Indices, 10 Aug + 11 Dec 2026', T0 + .3, 1680)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]; DARK_SCENES = {7}


def slam_times():
    return [at(0, 'NSE index', -.2), at(1, 'Not the', -.1), at(5, 'HFCL', -.25), at(7, 'But index', .2)] + [s + .05 for s in STARTS[1:]]


def header(c, dark, t):
    col = CREAM if dark else INK; c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('NSE INDEX CHANGES', 'type', 30, YEL if dark else TEAL, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    d = ImageDraw.Draw(c); d.line((60, 118, W - 60, 118), fill=col, width=2); d.line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=YEL if dark else TEAL, width=8)


def scene_at(t): return max(k for k, s in enumerate(STARTS) if t >= s)


COLS = [(TEAL, YEL), (YEL, INK), (NAVY, YEL), (TEAL, CREAM), (RED, YEL), (YEL, INK), (INK, YEL), (YEL, TEAL)]


def _trans(a, t):
    for bi, b in enumerate(B):
        d = .5
        for layer, delay in ((0, -.05), (1, 0.)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SW, sk = 1700, 320; xl = (W + 60) + p * (-(SW + sk) - (W + 60) - 40); r = random.Random(bi * 10 + layer + 999); o = 70 * (1 - layer)
            pts = [(xl - o + r.uniform(-14, 14) - sk * (y / H), y) for y in range(0, H + 1, 40)] + [(xl + o + SW + r.uniform(-14, 14) - sk * (y / H), y) for y in range(H, -1, -40)]
            cv2.fillPoly(a, [np.int32(np.array(pts) * 16)], COLS[bi][layer], cv2.LINE_AA, 4)


@functools.lru_cache(None)
def _grain():
    return [(cv2.merge([np.clip(g, 0, 60).astype(np.uint8)] * 3), cv2.merge([np.clip(-g, 0, 60).astype(np.uint8)] * 3)) for g in grain_frames()]


def render(t):
    L = .5
    if t > DUR - L:
        q = eio((t - (DUR - L)) / L); return cv2.addWeighted(_render(t), 1 - q, _render(1.4), q, 0)
    return _render(t)


def _render(t):
    i = scene_at(t); dark = i in DARK_SCENES; c = bgs()[1 if dark else 0].copy(); SCENES[i](c, t)
    st = STARTS[i]; en = STARTS[i + 1] if i < 8 else DUR; z = 1 + .03 * clamp((t - st) / (en - st)); sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < .35: k = math.exp(-(t - ts) * 14) * 9; sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    a = np.ascontiguousarray(np.asarray(c.convert('RGB')))
    M = np.float32([[z, 0, W / 2 * (1 - z) - sx], [0, z, H * .47 * (1 - z) - sy]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    h = Image.fromarray(a).convert('RGBA'); header(h, dark, t); a = np.array(h.convert('RGB'))
    _trans(a, t); p, m = _grain()[int(t * FPS) % 6]
    return cv2.subtract(cv2.add(a, p), m)
