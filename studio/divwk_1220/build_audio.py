"""Dividend Week Ahead 20 Dec 2026 (week 21-25 Dec): timing.json + vo_mix.wav for motion/divwk_1220.
usage: python3 build_audio.py   (run from anywhere)"""
import json, os, sys, subprocess, wave, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'vox'))
from sfx_lib import whoosh, pop, tick, hit
OUT = os.path.join(H, '..', '..', 'motion', 'divwk_1220', 'assets')
L = json.load(open(f'{H}/lines.json')); D = json.load(open(f'{H}/vo/durs.json'))
GAP = 0.32
VO = []; t = 0.15
for d in D: VO.append(round(t, 2)); t += d + GAP
DUR = round(t + 1.6, 2)

def at(i, phrase, off=0.0):
    txt = L[i]['text']; k = txt.find(phrase); assert k >= 0, (i, phrase)
    return round(VO[i] + D[i] * k / len(txt) + off, 2)

T = {"VO": VO, "DURS": [round(x, 2) for x in D], "DUR": DUR,
     "pat": at(1, 'GAIL'), "patamt": at(1, 'five rupees'), "fri": at(1, 'Tuesday'),
     "rows": [at(2, 'Rites'), at(3, 'Wipro'), at(3, 'Petronet'), at(4, 'Bank of India'), at(4, 'Mahanagar'), at(4, 'Sun T')],
     "lakh": at(2, 'On one lakh'), "rule": at(5, 'rule'), "own": at(5, 'you must own'), "before": at(5, 'before the ex'),
     "drops": at(6, 'drops'), "free": at(6, 'not free money'), "taxed": at(7, 'taxed'), "guar": at(7, 'never guaranteed'),
     "fell": at(7, 'price fell'), "save": at(8, 'Save this'), "send": at(8, 'send it'), "follow": at(8, 'follow')}
json.dump(T, open(f'{H}/timing.json', 'w'), indent=1)

SR = 48000; N = int(DUR * SR)
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(float) / 32768
vo = np.zeros(N)
for i, s in enumerate(VO):
    x = load(f'{H}/vo/{i}.wav'); a = int(s * SR); vo[a:a + len(x)] += x[:N - a]
vo = vo / np.abs(vo).max() * 0.85
# music bed (same as divi6_audio): 95 BPM Am7 Fmaj7 Cmaj7 G6, ducked under voice
bpm = 95; beat = 60 / bpm; bar = 4 * beat
chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 64]]
f = lambda m: 440 * 2 ** ((m - 69) / 12)
mus = np.zeros(N)
for b in range(int(DUR / bar) + 1):
    a = int(b * bar * SR); n = min(int(bar * SR), N - a)
    if n <= 0: break
    tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.6) * np.exp(-tt * 0.25)
    for m in chords[b % 4]: mus[a:a + n] += 0.05 * env * (np.sin(2 * np.pi * f(m) * tt) + 0.3 * np.sin(2 * np.pi * f(m) * 2 * tt + 0.4))
    root = chords[b % 4][0] - 12
    for k in range(4):
        s = int((b * bar + k * beat) * SR); m = min(int(beat * SR * 0.9), N - s)
        if m > 0: u = np.arange(m) / SR; mus[s:s + m] += 0.09 * np.sin(2 * np.pi * f(root) * u) * np.exp(-u * 3)
for k in range(int(DUR / beat)):
    s = int(k * beat * SR)
    if k % 2 == 0:
        m = int(0.25 * SR); u = np.arange(m) / SR
        if s + m < N: mus[s:s + m] += 0.22 * np.sin(2 * np.pi * (50 + 70 * np.exp(-u * 30)) * u) * np.exp(-u * 12)
envv = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - 0.72 * np.clip(envv / 0.05, 0, 1)
duck = np.convolve(duck, np.ones(4800) / 4800, 'same'); mus = mus * duck * 0.55
fl = int(1.2 * SR); mus[-fl:] *= np.linspace(1, 0, fl)
fx = np.zeros(N + SR)
def put(sig, tm, g=1.0):
    a = int(max(0, tm) * SR); fx[a:a + len(sig)] += sig[:len(fx) - a] * g
def ding(fr=1320):
    n = int(1.2 * SR); tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * fr * tt) * np.exp(-tt * 3) + 0.4 * np.sin(2 * np.pi * fr * 2.76 * tt) * np.exp(-tt * 6)
    return y / np.abs(y).max() * 0.35
def kaching():
    return ding(2093) * 1.0 + np.concatenate([np.zeros(int(0.08 * SR)), ding(2637)])[:int(1.2 * SR)]
put(whoosh(), 0.0, 0.45); put(hit(), 0.1, 0.7)
for k in range(6): put(kaching(), 0.25 + k * 0.32, 0.12)
for tr in T['rows']: put(whoosh(), tr - 0.1, 0.35); put(pop(900), tr + 0.1, 0.4)
put(kaching(), T['lakh'], 0.5)
put(whoosh(), VO[1] - 0.2, 0.4); put(pop(1100), T['patamt'], 0.5); put(hit(), T['fri'], 0.5)
put(whoosh(), VO[5] - 0.3, 0.6); put(hit(), T['rule'], 0.7)
put(tick(), T['before'], 0.5); put(hit(), T['drops'] + 0.2, 0.6); put(hit(), T['free'], 0.7)
put(whoosh(), VO[7] - 0.3, 0.5); put(hit(), T['guar'], 0.6)
put(whoosh(), VO[8] - 0.3, 0.5); put(pop(1000), T['save'], 0.6); put(whoosh(), T['send'], 0.4); put(pop(900), T['follow'], 0.6)
mix = vo + mus * 0.7 + fx[:N] * 0.8
mix = np.tanh(mix * 1.1) / np.tanh(1.1); mix = mix / np.max(np.abs(mix)) * 0.89
fo = int(SR * 0.5); mix[-fo:] *= np.linspace(1, 0, fo)
w = wave.open(f'{OUT}/vo_mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
print('mix ok', DUR, T)
