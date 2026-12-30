"""6 UPI scams in 2026 and how to stay safe. Hook: Rs 1,701.29 crore UPI fraud Apr-Nov 2026 (19.45 lakh cases, MoF in Lok Sabha 21 Dec 2026). Female VO, send + SAFE checklist ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'upiscam/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.1, 0.15
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.1
B = STARTS[1:]
GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30); BLUE = (40, 100, 200)
GRN2 = (40, 140, 80); PURP = (120, 70, 170)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def foot(c, lines, y0=1640, gap=34, size=23):
    for k, ln in enumerate(lines):
        place(c, text_img(ln, 'type', size, GREY, 1), 540, y0 + k * gap)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


# ---- data (sourced) ----
# UPI fraud FY27 Apr-Nov 2026: 19.45 lakh cases, Rs 1,701.29 crore (MoS Finance Pankaj Chaudhary, Lok Sabha written reply, 21 Dec 2026, via IANS/Free Press Journal, Inc42)
# Tips: NPCI UPI Safety Shield (PIN only to send, QR only to pay, verify name, no screen-sharing apps); RBI BE(A)WARE booklet (fake helpline numbers in search, request-money trick, remote-access apps);
# SBI 'jumped deposit' warning (Outlook Money, 12 Oct 2026); 1930 helpline + NCRP (MHA/PIB 28 Jul 2026: Rs 11,158 crore saved via CFCFRMS to 30 Jun 2026)
NAVY = (30, 40, 70)

SCAMS = [  # (n, scam name, rule, colour)
    (1, '"ENTER PIN TO RECEIVE"', 'A PIN ONLY SENDS MONEY', RED),
    (2, '"SCAN QR TO GET PAID"', 'A QR SCAN ONLY PAYS', ORG),
    (3, '"SENT BY MISTAKE, RETURN IT"', "IT'S A TRAP. ASK YOUR BANK", PURP),
    (4, '"INSTALL THIS APP"', 'NO SCREEN SHARING. EVER', BLUE),
    (5, 'HELPLINE FROM GOOGLE', 'ONLY THE OFFICIAL APP', TEAL),
    (6, 'NOT CHECKING THE NAME', 'CHECK NAME, THEN PIN', GRN2),
]
SHORT = ['PIN to receive', 'QR to get paid', '"Sent by mistake"', 'Screen-share app', 'Google helpline', 'Unchecked name']


def rail(c, t, cur):
    for k, n in enumerate((1, 2, 3, 4, 5, 6)):
        x = 190 + k * 140; on = n == cur; done = cur is not None and n < cur
        col = RED if on else (GREY if done else INK)
        s = 1.0 + (0.12 * math.sin(t * 6) if on else 0)
        place(c, card(100, 100, (255, 236, 120) if on else (253, 251, 246)), x, 200, s, (-1) ** k * 2)
        place(c, text_img(str(n), 'anton', 66, col), x, 196, s, 0)
        if done:
            ImageDraw.Draw(c).line((x - 38, 234, x + 38, 162), fill=GRN2, width=8)


@functools.lru_cache(None)
def phone_body():
    w, h = 520, 700
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 60, fill=(28, 28, 32, 255))
    d.rounded_rectangle((24, 60, w - 25, h - 40), 30, fill=(250, 248, 242, 255))
    d.rounded_rectangle((w // 2 - 60, 24, w // 2 + 60, 40), 8, fill=(70, 70, 76, 255))
    return cutout(im, border=6, shadow=0.35)


def phone(c, t, t0, draw, x=540, y=820):
    q = pp(t, t0, 0.4, 1.4)
    if q <= 0: return
    ph = phone_body().copy()
    ox, oy = (ph.size[0] - 520) // 2, (ph.size[1] - 700) // 2
    scr = Image.new('RGBA', ph.size, (0, 0, 0, 0)); draw(scr, ox + 260, oy, t)
    ph.alpha_composite(scr)
    place(c, ph, x, y, q, -2)


def btn(s, txt, cx, cy, col, w=400, h=86, tc=CREAM, size=40):
    b = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=col + (255,))
    place(b, text_img(txt, 'anton', size, tc), w // 2, h // 2)
    place(s, b, cx, cy)


def bubble(s, txt_lines, cx, cy, col=(232, 236, 244), w=420, size=34):
    h = 30 + 46 * len(txt_lines)
    b = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=col + (255,))
    for k, ln in enumerate(txt_lines):
        place(b, text_img(ln, 'mark', size, INK), w // 2, 38 + k * 46)
    place(s, b, cx, cy)


def scr1(s, cx, oy, t):
    place(s, text_img('Payment request', 'type', 30, GREY, 1), cx, oy + 130)
    place(s, text_img('₹5,000', 'anton', 110, INK), cx, oy + 240)
    place(s, text_img('from "buyer_olx@upi"', 'mark', 32, GREY), cx, oy + 330)
    btn(s, 'ENTER PIN TO RECEIVE', cx, oy + 460, GRN2)
    place(s, text_img('(this button PAYS them)', 'mark', 30, RED), cx, oy + 560)


def scr2(s, cx, oy, t):
    place(s, text_img('Scan to RECEIVE ₹2,000', 'anton', 40, INK), cx, oy + 125)
    q = Image.new('RGBA', (300, 300), (255, 255, 255, 255)); d = ImageDraw.Draw(q); r = random.Random(7)
    for i in range(15):
        for j in range(15):
            if r.random() < 0.5: d.rectangle((i * 20, j * 20, i * 20 + 19, j * 20 + 19), fill=INK)
    for (a, b) in ((0, 0), (200, 0), (0, 200)):
        d.rectangle((a, b, a + 99, b + 99), fill=(255, 255, 255)); d.rectangle((a + 6, b + 6, a + 93, b + 93), outline=INK, width=14)
        d.rectangle((a + 32, b + 32, a + 67, b + 67), fill=INK)
    place(s, q, cx, oy + 340)
    place(s, text_img('cashback / prize / refund', 'mark', 32, GREY), cx, oy + 540)


def scr3(s, cx, oy, t):
    bubble(s, ['Bank: ₹1,000 credited'], cx, oy + 150, (220, 240, 226))
    bubble(s, ['Sorry, sent by mistake!', 'Please return it fast'], cx, oy + 290)
    btn(s, 'APPROVE ₹10,000', cx, oy + 470, RED, size=42)
    place(s, text_img('(their request, not ₹1,000)', 'mark', 30, RED), cx, oy + 560)


def scr4(s, cx, oy, t):
    bubble(s, ['"I\'m from your bank.', 'Install this app,', 'I\'ll fix it for you."'], cx, oy + 210)
    btn(s, 'START SCREEN SHARE', cx, oy + 430, BLUE)
    place(s, text_img('= they see your PIN + OTP', 'mark', 30, RED), cx, oy + 540)


def scr5(s, cx, oy, t):
    sb = Image.new('RGBA', (430, 70), (0, 0, 0, 0))
    ImageDraw.Draw(sb).rounded_rectangle((0, 0, 429, 69), 34, fill=(255, 255, 255, 255), outline=(170, 170, 170, 255), width=3)
    place(sb, text_img('bank customer care number', 'mark', 30, INK), 215, 35); place(s, sb, cx, oy + 140)
    for k, (a, b) in enumerate((('Bank Helpline 24x7', 'Call 9XXXX XXXXX'), ('UPI Refund Desk', 'Call 8XXXX XXXXX'))):
        place(s, text_img(a, 'anton', 38, BLUE), cx, oy + 250 + k * 150)
        place(s, text_img(b, 'mark', 34, INK), cx, oy + 300 + k * 150)
    place(s, text_img('(fake numbers rank too)', 'mark', 30, RED), cx, oy + 570)


def scr6(s, cx, oy, t):
    place(s, text_img('Paying to', 'type', 30, GREY, 1), cx, oy + 130)
    place(s, text_img('electricity.bill@upi', 'mark', 38, INK), cx, oy + 200)
    sb = Image.new('RGBA', (420, 90), (255, 236, 120, 255)); place(sb, text_img('Name: R. KUMAR ?', 'anton', 46, RED), 210, 45)
    place(s, sb, cx, oy + 300)
    place(s, text_img('₹3,850', 'anton', 90, INK), cx, oy + 420)
    btn(s, 'PAY', cx, oy + 545, GRN2, w=260, h=76)


SCR = [scr1, scr2, scr3, scr4, scr5, scr6]


def s_hook(c, t):
    i = 0
    sc, a = slam(t, -0.3); place(c, stamp_c('₹1,701 CRORE', RED, 150, -4, 151), 540, 430, sc, 0, a)
    place(c, text_img('of UPI fraud in India', 'mark', 76, INK), 540, 640, 1.0, -2)
    place(c, text_img('in just 8 months', 'mark', 76, INK), 540, 730, 1.0, -2)
    place(c, card(760, 130, (255, 236, 120)), 540, 900, 1.0, 1.0)
    place(c, text_img('19.45 LAKH CASES · APR-NOV 2026', 'anton', 52, INK), 540, 896, 1.0, 1.0)
    tf = at(i, 'Six scams', -0.25)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('6 SCAMS TO KNOW', INK, 96, 3, 41), 540, 1110, sc, 0, a)
    # coins draining from a phone
    n = int(14 - 10 * eo(prog(t, 0.4, max(0.5, DURS[0]))))
    for k in range(n):
        place(c, cutout(bar(300, 30, GOLD), border=3, shadow=0.15), 540 + int(8 * math.sin(k * 1.9)), 1560 - k * 30)
    foot(c, ['Ministry of Finance in Lok Sabha, 21 Dec 2026: 19.45 lakh UPI fraud', 'cases worth ₹1,701.29 crore in FY27 till November.'], 1690, size=24)


def make_scam(k):
    def f(c, t):
        i = k + 1; n, nm, rule, col = SCAMS[k]
        rail(c, t, n)
        q = pp(t, STARTS[i], 0.35, 1.4)
        place(c, label('SCAM #%d' % n, col), 540, 300, q, -1.5)
        place(c, text_img(nm, 'anton', 64 if len(nm) < 24 else 54, INK), 540, 390, q, 0)
        phone(c, t, STARTS[i] + 0.15, SCR[k], 450, 820)
        ts = STARTS[i] + DURS[i] * 0.45
        if t > ts:
            sc, a = slam(t, ts); place(c, stamp_c('SCAM', RED, 96, -78, 11 + k), 880, 800, sc, 0, a)
        tr = STARTS[i] + DURS[i] * 0.55
        if t > tr:
            qq = pp(t, tr, 0.35, 1.3); place(c, card(900, 130, (220, 240, 226)), 540, 1300, qq, 1.0)
            if qq > 0.6: place(c, text_img(rule, 'anton', 60, GRN2), 540, 1296, 1.0, 1.0)
        foot(c, [FOOT[k][0], FOOT[k][1]], 1620, size=23)
    return f


FOOT = [
    ('NPCI UPI Safety Shield: "UPI PIN is NOT required for receiving money."', 'RBI BE(A)WARE booklet: the "request money" trick on sellers.'),
    ('NPCI UPI Safety Shield: "Scan QR ONLY for making payment', 'and NOT for receiving money."'),
    ('SBI "jumped deposit" warning (Outlook Money, 12 Oct 2026):', 'a small credit, then a request for much more. Amounts shown: example.'),
    ('NPCI: do not download screen-sharing apps when a stranger asks.', 'RBI BE(A)WARE: remote-access apps let fraudsters control your phone.'),
    ('RBI BE(A)WARE: fraudsters plant fake helpline numbers in search results.', 'Use the number inside your bank or UPI app. Numbers shown: example.'),
    ('NPCI: "Check the receiver\'s name on verifying the UPI ID.', 'Do NOT pay without verification." Names and amounts: example.'),
]


def s_end(c, t):
    i = 7; T0 = STARTS[i]
    place(c, label('6 UPI SCAMS · 2026', RED), 540, 200, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(980, 640), 540, 590, q, 0.6)
    if q > 0.6:
        for k, (n, nm, rule, col) in enumerate(SCAMS):
            yy = 330 + k * 104
            place(c, text_img('#%d' % n, 'anton', 56, col), 130, yy)
            place(c, text_img(SHORT[k], 'anton', 42, INK), 370, yy)
            place(c, text_img(rule, 'mark', 30, GRN2), 770, yy)
    place(c, card(900, 150, (255, 236, 120)), 540, 1010, 1.0, -1.0)
    place(c, text_img('LOST MONEY? CALL 1930', 'anton', 66, RED), 540, 985, 1.0, -1.0)
    place(c, text_img('or report at cybercrime.gov.in', 'mark', 38, INK), 540, 1050, 1.0, -1.0)
    sc, a = slam(t, at(i, 'Send this', -0.2)) if t > at(i, 'Send this', -0.2) else (1, 0)
    if t > at(i, 'Send this', -0.2):
        place(c, stamp_c('SEND TO THE FRIEND WHO PAYS EVERYTHING BY UPI', RED, 44, -3, 163), 540, 1230, sc, 0, a)
    tk = at(i, 'Comment', -0.2)
    if t > tk:
        place(c, TEA.label('COMMENT "SAFE" FOR THE CHECKLIST', INK), 540, 1400, pp(t, tk, 0.35, 1.3), 1.5)
    foot(c, ['1930 = National Cyber Crime Helpline (MHA). Report fast.', 'Not financial advice. Education only.'], 1600, size=24)


SCENES = [s_hook] + [make_scam(k) for k in range(6)] + [s_end]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'Six scams', -0.25)] + [STARTS[k + 1] + DURS[k + 1] * 0.45 for k in range(6)] + [at(7, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('UPI SAFETY 2026', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(GOLD, INK), (YEL, INK), (GRN, CREAM), (YEL, RED), (INK, YEL), (RED, YEL)]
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
    z = 1.0 + 0.03 * clamp((t - st) / (en - st))
    sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < 0.35:
            k = math.exp(-(t - ts) * 14) * 9
            sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    cw, ch = W / z, H / z
    cx, cy = W / 2 + sx, max(H * 0.47 + sy, ch / 2)
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
