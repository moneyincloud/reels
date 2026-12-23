"""Nifty Smallcap 250: 33 in through two doors, 33 out (30 Sep 2026) + Dhoot (31 Dec). PCJ paper collage, male VO, maroon."""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np, cv2
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs
from fridge import follow_btn
import saveshare as SS
from smallq100 import pp, src, fitimg, chip, panel, strike, _grain, label, NAVY, GREY, GOLD, ORG, LT, TEAL
from niftynew import tile
cv2.setNumThreads(1)
SH = ROOT + 'sc250/'
SCRIPT = json.load(open(SH + 'script.json')); DURS = json.load(open(SH + 'vo/durs.json'))
LEAD = 0.12; TAILS = [0.2] * 9; TAILS[5] = 2.8
STARTS, VO = [], []; _t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAILS[i]
DUR = _t + 1.4; B = STARTS[1:]
MAR = (140, 28, 50)
DOWN = ['ACC', 'APOLLO TYRES', 'AWL AGRI', 'HONEYWELL AUTO', 'KPIT TECH', 'SJVN', 'TATA ELXSI', 'NEW INDIA ASSURANCE']
NEW = ['CUPID', 'STERLITE TECH', 'MTAR TECH', 'FRACTAL', 'INOX INDIA', 'SANSERA', 'AETHER', 'AVANTI FEEDS', 'AZAD ENGG', 'BAGMANE REIT', 'BHARAT COKING COAL', 'BLACK BOX', 'BROOKFIELD REIT', 'CMPDI', 'CLEAN MAX', 'KIRLOSKAR BROS', 'KSB', 'PRIVI', 'RUBICON', 'SPR AUTO', 'TD POWER', 'THANGAMAYIL', 'VEDANTA IRON', 'VEDANTA OIL + GAS', 'VEDANTA POWER']
UP = ['MEESHO', 'NARAYANA HRUD.', 'HINDUSTAN COPPER', 'INDIAN OVERSEAS BK', 'PIRAMAL FINANCE', 'ASTER DM', 'FACT']
GONE = ['ABFRL', 'ADITYA BIRLA LIFESTYLE', 'BAYER CROP', 'BIKAJI', 'BLUE DART', 'BLUE JET', 'BOMBAY BURMAH', 'C.E. INFO', 'CHALET HOTELS', 'DCM SHRIRAM', 'ERIS', 'GO DIGIT', 'INDEGENE', 'JSW DULUX', 'JUBILANT PHARMOVA', 'LATENT VIEW', 'LEELA PALACES', 'NEWGEN', 'NIVA BUPA', 'PFIZER', 'SAPPHIRE FOODS', 'SAREGAMA', 'SBFC', 'SONATA', 'SUPREME PETRO', 'TRAVEL FOOD']
assert (len(DOWN), len(NEW), len(UP), len(GONE)) == (8, 25, 7, 26)


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase); assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def arrow(c, x, y0, y1, p, col, w=20):
    if p > 0: marker_line(c, [(x, y0), (x, y1)], p, col, w, True, 60)


@functools.lru_cache(None)
def floor(name, sub, col, w=880, h=230):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w - 1, h - 1), fill=(253, 251, 246), outline=INK, width=8); d.rectangle((0, 0, w - 1, 26), fill=col, outline=INK, width=6)
    for k in range(2):
        for x in (40 + k * 62, w - 84 - k * 62): d.rectangle((x, 82, x + 44, 150), fill=(190, 220, 235), outline=INK, width=5)
    t = fitimg(name, 'anton', 72, INK, 480); im.alpha_composite(t, ((w - t.size[0]) // 2, 40)); t = text_img(sub, 'osw5', 34, GREY); im.alpha_composite(t, ((w - t.size[0]) // 2, 150)); return im


@functools.lru_cache(None)
def roof(w=940, h=120):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(8, h - 6), (w / 2, 8), (w - 8, h - 6)], fill=MAR, outline=INK, width=8); return im


# ---------------- scenes ----------------
def s1(c, t):
    place(c, label('NIFTY SMALLCAP 250 · NEW ENTRIES', MAR), 540, 215, 1 + .1 * math.exp(-t * 5), -1)
    q = eio(prog(t, .55, .9)); y = 400 + 25 * q + 6 * math.sin(t * 3)
    place(c, tile('TATA ELXSI', NAVY, 780, 250, 170, YEL), 540, y + 30, 1, -2 + math.sin(t * 2)); place(c, tile('APOLLO TYRES', (90, 84, 78), 780, 250, 160), 540, y + 300, 1, 1.5 - math.sin(t * 2.3))
    s = at(0, "NSE's", -.2)
    if t > s:
        sc, a = slam(t, s); place(c, stamp_c('NOW IN SMALL CAP', RED, 108, -4, 3), 540, 985, sc, 0, a)
    d = at(0, 'And they', -.1)
    if t > d:
        place(c, text_img('THEY DIDN\'T CLIMB UP', 'anton', 98, INK), 540, 1160, pp(t, d))
        for k in range(3): arrow(c, 340 + k * 200, 1255, 1480, prog(t, d + .4 + .15 * k, .4), RED)
    src(c, t, 'NSE Indices press release, 10 Aug 2026', 1.0, 1590)


def building(c, t, t0, y=300, tms=(0, 0, 0), hi=None):
    if t > t0: place(c, roof(), 540, y + 50, pp(t, t0))
    if t > tms[0]: place(c, floor('NIFTY MIDCAP 150', 'ranks 101 to 250 in the Nifty 500', NAVY), 540, y + 225, pp(t, tms[0]))
    if t > tms[1]: place(c, floor('NIFTY SMALLCAP 250', 'the next 250', MAR), 540, y + 465 + 40, pp(t, tms[1]) * (1 + (.012 * math.sin(t * 7) if hi else 0)))


def gate(c, t, tk, y):
    if t < tk: return
    d = ImageDraw.Draw(c); q = pp(t, tk); d.line((60, y, 60 + 960 * clamp(q), y), fill=INK, width=8)
    for k in range(17):
        x = 80 + k * 58
        if x < 60 + 940 * clamp(q): d.line((x, y - 46, x, y + 46), fill=INK, width=7)


def s2(c, t):
    i = 1; T0 = STARTS[i]; place(c, text_img('THINK OF A BUILDING', 'anton', 108, INK), 540, 230, pp(t, T0 + .05))
    building(c, t, T0 + .3, 330, (at(i, 'Top floor', -.2), at(i, 'Next floor', -.2)))
    g = at(i, 'Outside', -.2); gate(c, t, g, 1130)
    if t > g + .3: place(c, panel(880, 250, GREY, (236, 230, 218)), 540, 1330, pp(t, g + .3)); place(c, text_img('OUTSIDE THE GATE', 'anton', 76, (90, 84, 78)), 540, 1285, pp(t, g + .4)); place(c, text_img('not in the Nifty 500', 'osw', 46, INK), 540, 1385, pp(t, g + .5))
    src(c, t, 'Simplified view. Large caps (Nifty 100) sit above', T0 + .8)


def s3(c, t):
    i = 2; T0 = STARTS[i]; n = int(33 * eo(prog(t, at(i, 'thirty three', -.3), .9)))
    place(c, label('30 SEPTEMBER 2026', RED), 540, 230, 1.1 * pp(t, T0 + .05), -1); place(c, text_img(f'{n} IN', 'anton', 330, MAR), 540, 460, pp(t, T0 + .1))
    dd = at(i, 'two different', -.3)
    if t > T0 + .4: place(c, floor('NIFTY SMALLCAP 250', 'who walked in, and from where?', MAR), 540, 950, pp(t, T0 + .4))
    if t > dd:
        place(c, tile('DOOR 1: FROM ABOVE', NAVY, 640, 130, 74), 540, 700, pp(t, dd)); arrow(c, 170, 640, 810, prog(t, dd + .2, .35), NAVY); arrow(c, 910, 640, 810, prog(t, dd + .2, .35), NAVY)
        place(c, tile('DOOR 2: FROM OUTSIDE', TEAL, 640, 130, 74), 540, 1230, pp(t, dd + .5)); arrow(c, 170, 1290, 1110, prog(t, dd + .7, .35), TEAL); arrow(c, 910, 1290, 1110, prog(t, dd + .7, .35), TEAL)
    src(c, t, 'NSE Indices, 10 Aug 2026', T0 + .8)


T4 = [at(3, p, -.2) for p in ('ACC', 'Apollo', 'A W L', 'Honeywell', 'K P I T', 'S J V N', 'Tata', 'New India')]
def s4(c, t):
    T0 = STARTS[3]; e = at(3, 'Eight', -.2)
    words_line(c, t, [('DOOR 1:', INK, T0 + .05), ('CAME DOWN', RED, T0 + .25)], 'anton', 116, 250, key='d1')
    place(c, floor('NIFTY MIDCAP 150', 'one floor up', NAVY), 540, 445, pp(t, T0 + .15))
    if t > e: place(c, text_img('8', 'anton', 220, RED), 150, 705, pp(t, e)); place(c, text_img('STOCKS MOVED DOWN', 'anton', 86, INK), 600, 690, pp(t, e + .15))
    for k, (s, tk) in enumerate(zip(DOWN, T4)):
        if t < tk: continue
        q = eback(prog(t, tk, .4), 1.1); y = 885 + (k // 2) * 135; place(c, chip(s, RED, 460, 116, 56), 300 + (k % 2) * 480, 560 + (y - 560) * q, 1, (-1, 1, .8, -.8)[k % 4], clamp(prog(t, tk, .15)))
    if t > T4[7] + .4: place_text(c, 'same companies. lower floor.', 'mark', 54, INK, 540, 1470, t, 'sf', T4[7] + .4, 'slide', rot=-1.5)
    src(c, t, 'Midcap 150 to Smallcap 250 · NSE Indices, 10 Aug 2026', T0 + .8)


T5 = [at(4, p, -.2) for p in ('Cupid', 'Sterlite', 'M T A R', 'Fractal', 'Inox', 'Sansera')]
def s5(c, t):
    T0 = STARTS[4]; e = at(4, 'Twenty', -.2); m = at(4, 'and nineteen', -.2)
    words_line(c, t, [('DOOR 2:', INK, T0 + .05), ('CAME IN', TEAL, T0 + .25)], 'anton', 124, 250, key='d2')
    if t > e: place(c, text_img(str(int(25 * eo(prog(t, e, .6)))), 'anton', 210, TEAL), 230, 440, pp(t, e)); place(c, text_img('NEW TO THE', 'anton', 78, INK), 660, 395, pp(t, e + .1)); place(c, text_img('NIFTY 500', 'anton', 96, INK), 660, 495, pp(t, e + .2))
    for k, s in enumerate(NEW):
        tk = T5[k] if k < 6 else m + .06 * (k - 6)
        if t < tk: continue
        if k < 24: x = 195 + (k % 3) * 345; y = 640 + (k // 3) * 108
        else: x, y = 540, 640 + 8 * 108
        place(c, chip(s, TEAL, 330, 94, 44), x, y, pp(t, tk, .25))
    src(c, t, 'Includes new listings, demergers, REITs · NSE Indices', T0 + .8, 1640)


def s6(c, t):
    i = 5; T0 = STARTS[i]; a = at(i, 'Thirty three', -.2); g = at(i, 'Guess', -.2)
    words_line(c, t, [('33', RED, a), ('ALSO LEFT', INK, a + .2)], 'anton', 170, 300, key='al')
    place(c, floor('NIFTY SMALLCAP 250', 'which way did they go?', MAR), 540, 700, pp(t, T0 + .1))
    if t > g:
        place(c, tile('UP?', NAVY, 330, 150, 100, YEL), 300, 505, pp(t, g)); arrow(c, 540, 580, 440, prog(t, g + .1, .3), NAVY); place(c, tile('OUT?', (90, 84, 78), 330, 150, 100), 780, 900, pp(t, g + .3)); arrow(c, 540, 830, 970, prog(t, g + .4, .3), RED)
        place(c, text_img('HOW MANY MOVED UP?', 'anton', 104, INK), 540, 1080, pp(t, g + .2))
    SS.countdown_ring(c, t, B[5] - 3.15, 3, 540, 1300, 130)
    if t > g + .8: place_text(c, 'comment your number', 'mark', 52, INK, 540, 1495, t, 'cy', g + .8, 'slide', rot=-1.5)


T7 = [at(6, p, -.2) for p in ('Meesho', 'Narayana', 'Hindustan', 'Indian', 'Piramal', 'Aster', 'F A C T')]
def s7(c, t):
    T0 = STARTS[6]; g = at(6, 'The other', -.2)
    place(c, text_img('7', 'anton', 300, GRN), 190, 330, pp(t, T0 + .02)); place(c, text_img('MOVED UP', 'anton', 140, GRN), 640, 280, pp(t, T0 + .15)); place(c, text_img('to Nifty Midcap 150', 'osw', 54, INK), 640, 405, pp(t, T0 + .3))
    for k, (s, tk) in enumerate(zip(UP, T7)):
        if t < tk: continue
        q = eback(prog(t, tk, .4), 1.1); last = k == 6; y = 560 + (k // 2) * 122; place(c, chip(s, GRN, 460, 106, 50), 540 if last else 300 + (k % 2) * 480, y + 200 * (1 - q), 1, (-1, 1, .8, -.8)[k % 4], clamp(prog(t, tk, .15)))
    if t > g:
        d = ImageDraw.Draw(c); gate(c, t, g, 1050); place(c, text_img('26', 'anton', 170, RED), 190, 1190, pp(t, g + .1)); place(c, text_img('LEFT THE NIFTY 500', 'anton', 86, RED), 640, 1190, pp(t, g + .2))
        for k, s in enumerate(GONE):
            tk = g + .3 + .04 * k
            if t > tk: place(c, fitimg(s, 'osw', 30, (90, 84, 78), 235), 165 + (k % 4) * 250, 1312 + (k // 4) * 45, pp(t, tk, .2))
    src(c, t, 'NSE Indices, 10 Aug 2026', T0 + .8, 1660)


def s8(c, t):
    i = 7; T0 = STARTS[i]; dh = at(i, 'Dhoot', -.2); l = at(i, 'listed', -.2); a = at(i, 'So when', -.2); u = at(i, 'Did it come', -.2); dn = at(i, 'or come', -.2)
    place(c, text_img('NEXT IN: 31 DECEMBER', 'anton', 104, YEL), 540, 250, pp(t, T0 + .02))
    if t > dh:
        place(c, tile('DHOOT TRANSMISSION', MAR, 920, 210, 130, YEL), 540, 470, pp(t, dh), -1); place(c, text_img('replaces HEG Advanced Materials', 'osw5', 42, CREAM), 540, 620, pp(t, dh + .4))
    if t > l: place(c, text_img('Makes vehicle wiring harnesses. Listed 17 Aug 2026', 'osw', 42, YEL), 540, 700, pp(t, l))
    if t > a: place(c, text_img('BEFORE YOU CHEER, ASK:', 'anton', 92, CREAM), 540, 880, pp(t, a))
    for k, (tx, col, tk, sg) in enumerate((('DID IT COME UP?', GRN, u, -1), ('OR COME DOWN?', RED, dn, 1))):
        if t < tk: continue
        y = 1070 + k * 220; place(c, panel(900, 180, col), 540, y, pp(t, tk), (-.8, .8)[k]); place(c, text_img(tx, 'anton', 96, INK), 600, y - 4, pp(t, tk + .05)); arrow(c, 185, y - sg * 55, y + sg * 55, prog(t, tk + .1, .3), col, 16)
    if t > dn + .5: place(c, text_img('Either way, it is not a buy or sell call', 'osw', 42, LT), 540, 1445, pp(t, dn + .5))
    src(c, t, 'NSE Indices, 11 Dec 2026 · Listing: Trendlyne', T0 + .6, 1590, LT)


def s9(c, t):
    i = 8; T0 = STARTS[i]; place(c, panel(1000, 985), 540, 640, pp(t, T0, .4, 1.1))
    if t > T0 + .15:
        place(c, text_img('33 NEW IN NIFTY SMALLCAP 250', 'anton', 66, MAR), 540, 200); place(c, text_img('from 30 September 2026', 'osw5', 32, INK), 540, 262)
        d = ImageDraw.Draw(c); d.rounded_rectangle((60, 292, 1020, 548), 12, fill=(255, 226, 222)); c.alpha_composite(text_img('8 CAME DOWN FROM MIDCAP 150', 'osw', 34, RED), (78, 292))
        for k, s in enumerate(DOWN): c.alpha_composite(fitimg(s, 'anton', 38, INK, 300), (78 + (k % 3) * 315, 350 + (k // 3) * 62))
        c.alpha_composite(text_img('25 NEW TO THE NIFTY 500', 'osw', 34, TEAL), (78, 550))
        for k, s in enumerate(sorted(NEW)): c.alpha_composite(fitimg(s, 'anton', 34, INK, 300), (78 + (k % 3) * 315, 602 + (k // 3) * 50))
        place(c, text_img('+ DHOOT TRANSMISSION FROM 31 DEC', 'osw', 36, MAR), 540, 1080)
    SS.save_pulse(c, t, at(i, 'Save', .1), 540, 1200)
    s = at(i, 'Send', -.2)
    if t > s: place(c, SS._card(900, 200, YEL), 540, 1390, pp(t, s), -1); place(c, text_img('SEND THIS TO', 'anton', 56, INK), 540, 1345, pp(t, s)); place(c, text_img('your small cap friend', 'mark', 48, NAVY), 540, 1425, pp(t, s))
    f = at(i, 'Follow', -.2)
    if t > f: place(c, follow_btn(), 540, 1552, pp(t, f))
    src(c, t, 'Education only. Not a buy/sell call. I may hold some of these.', T0 + .2, 1672, INK); src(c, t, 'Source: NSE Indices, 10 Aug + 11 Dec 2026', T0 + .3, 1710)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]; DARK_SCENES = {7}
def slam_times(): return [at(0, "NSE's", -.1), at(3, 'Eight', 0), at(4, 'Twenty', 0), at(5, 'Thirty three', 0)] + [s + .05 for s in STARTS[1:]]


def header(c, dark, t):
    col = CREAM if dark else INK; c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64)); b = text_img('NIFTY SMALLCAP 250', 'type', 30, YEL if dark else MAR, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    d = ImageDraw.Draw(c); d.line((60, 118, W - 60, 118), fill=col, width=2); d.line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=YEL if dark else MAR, width=8)


def scene_at(t): return max(k for k, s in enumerate(STARTS) if t >= s)
COLS = [(MAR, YEL), (RED, INK), (NAVY, YEL), (TEAL, CREAM), (RED, YEL), (GRN, CREAM), (INK, YEL), (YEL, MAR)]


def _trans(a, t):
    for bi, b in enumerate(B):
        d = .5
        for layer, delay in ((0, -.05), (1, 0.)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SW, sk = 1700, 320; xl = (W + 60) + p * (-(SW + sk) - (W + 60) - 40); r = random.Random(bi * 10 + layer + 31); o = 70 * (1 - layer)
            pts = [(xl - o + r.uniform(-14, 14) - sk * (y / H), y) for y in range(0, H + 1, 40)] + [(xl + o + SW + r.uniform(-14, 14) - sk * (y / H), y) for y in range(H, -1, -40)]
            cv2.fillPoly(a, [np.int32(np.array(pts) * 16)], COLS[bi][layer], cv2.LINE_AA, 4)


def render(t):
    L = .5
    if t > DUR - L: q = eio((t - (DUR - L)) / L); return cv2.addWeighted(_render(t), 1 - q, _render(1.6), q, 0)
    return _render(t)


def _render(t):
    i = scene_at(t); dark = i in DARK_SCENES; c = bgs()[1 if dark else 0].copy(); SCENES[i](c, t)
    st = STARTS[i]; en = STARTS[i + 1] if i < 8 else DUR; z = 1 + .025 * clamp((t - st) / (en - st)); sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < .35: k = math.exp(-(t - ts) * 14) * 9; sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    a = np.ascontiguousarray(np.asarray(c.convert('RGB'))); M = np.float32([[z, 0, W / 2 * (1 - z) - sx], [0, z, H * .47 * (1 - z) - sy]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    h = Image.fromarray(a).convert('RGBA'); header(h, dark, t); a = np.array(h.convert('RGB')); _trans(a, t); p, m = _grain()[int(t * FPS) % 6]
    return cv2.subtract(cv2.add(a, p), m)
