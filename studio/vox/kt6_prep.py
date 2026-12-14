"""Prep data.js for King's Treasury Ep 6 'The Shrinking Coin' (inflation), PCJ collage finish."""
import json, subprocess, numpy as np, sys, os
sys.path.insert(0, '.')
import listx as LX
SH = '../kt6/'
SCRIPT = json.load(open(SH + 'script.json')); SPK = ['H'] * len(SCRIPT)
DURS = json.load(open(SH + 'vo/durs.json'))
STARTS, VO, DUR = LX.timing(SCRIPT, DURS, lead=0.15, tail=0.3)
def at(i, ph, off=0.0):
    s = SCRIPT[i]; k = s.find(ph); assert k >= 0, (i, ph)
    return VO[i] + DURS[i] * k / len(s) + off
P = lambda tag, k=0: LX.POSE[tag][k]
CUES = sorted([
 (0, P('stop')), (at(0, 'The King', -0.1), P('shock')), (VO[1], P('wave')), (at(1, 'Today', -0.1), P('secret')),
 (VO[2], P('confident')), (at(2, 'perfectly', -0.1), P('laugh')), (VO[3], P('think')), (at(3, 'so my', -0.1), P('nervous')),
 (VO[4], P('math')), (at(4, 'costs double', -0.1), P('shock')), (VO[5], P('nervous')), (at(5, 'rupee', -0.2), P('alert')),
 (VO[6], P('analysis')), (at(6, 'six point', -0.1), P('rocket_shock')), (VO[7], P('stress')), (at(7, 'A thousand', -0.1), P('taxman')),
 (VO[8], P('broke')), (at(8, 'Money that', -0.1), P('point')),
 (VO[9], P('point')), (at(9, 'Judge', -0.1), P('analysis')), (at(9, 'And give', -0.1), P('confident')), (VO[10], P('wave')), (at(10, 'Never keep', -0.1), P('stop'))])
used = sorted({p for _, p in CUES})
os.makedirs(SH + 'web/poses', exist_ok=True)
for p in used:
    LX.pose_img(p, 330).save(SH + f'web/poses/p{p:02d}.png')
PG = [
 (0, 'Never', 'Never keep gold *idle*'), (0, 'The King', 'Half gone · *no thief*'),
 (1, 'Welcome', "*King's Treasury,* episode 6."), (1, 'Today', '*100 coins* in an iron chest'),
 (2, 'No ring', '"*No ring, no risk*"'), (2, 'A hundred coins', '*100 coins* = *100 sacks*'),
 (3, 'But Merchant', '*Merchant Selvan* sighs'), (3, 'so my', 'Prices go *up* every year'),
 (4, 'In our story', 'Story: *+6% a year*'), (4, 'after twelve', '12 years → price *×2*'),
 (5, 'Stay', 'Your *rupee* too'),
 (6, 'Minister', '*Minister Mathi* · the scroll'), (6, 'six point', 'India prices: *+6.09%*'),
 (7, 'Food', 'Food: *+8.94%*'), (7, 'A thousand', '*₹1,000* → about *₹1,089*'),
 (8, 'So the', '100 coins → *50 sacks*'), (8, 'Money that', 'Idle money *shrinks*'),
 (9, 'Three rules', '*3 rules* of the coin'),
 (10, 'Save', '*Save* · *send* · *follow*'), (10, 'Never keep', 'Never keep gold *idle.*'),
]
PAGES = [(round(at(i, ph, -0.08), 3), txt) for i, ph, txt in PG]
SR = 24000; FPS = 30; N = int(DUR * SR); vo = np.zeros(N)
for i, t in enumerate(VO):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{SH}vo/{i}.wav', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float) / 32768; a = int(t * SR); vo[a:a + len(x)] += x[:N - a]
hop = SR // FPS; amp = []
for f in range(int(DUR * FPS) + 1):
    seg = vo[f * hop:(f + 1) * hop]; amp.append(float(np.sqrt((seg ** 2).mean())) if len(seg) else 0.0)
amp = np.array(amp); amp = np.clip(amp / (np.percentile(amp, 97) + 1e-9), 0, 1)
amp = np.convolve(amp, [0.25, 0.5, 0.25], 'same')
marks = {k: round(at(*v), 3) for k, v in {
  'never': (0, 'Never'), 'idle0': (0, 'idle'), 'king0': (0, 'The King'), 'half0': (0, 'half'), 'thief0': (0, 'thief'),
  'ep': (1, 'Welcome'), 'last': (1, 'Last time'), 'today': (1, 'Today'), 'chest': (1, 'iron chest'),
  'noring': (2, 'No ring'), 'hundred': (2, 'A hundred coins'), 'sacks': (2, 'sacks'), 'safe': (2, 'perfectly'),
  'selvan': (3, 'But Merchant'), 'rice': (3, 'Rice and'), 'sweets': (3, 'so my'),
  'story': (4, 'In our story'), 'six': (4, 'six percent'), 'coins': (4, 'The coins'), 'y12': (4, 'after twelve'), 'double': (4, 'costs double'),
  'stay': (5, 'Stay'), 'rupee': (5, 'rupee'),
  'mathi': (6, 'Minister'), 'govt': (6, 'Government'), 'p609': (6, 'six point'), 'oct': (6, 'October'),
  'food': (7, 'Food'), 'p894': (7, 'eight point'), 'k1': (7, 'A thousand'), 'k1089': (7, 'one thousand and'),
  'fifty': (8, 'only fifty'), 'idle': (8, 'Money that'), 'shrinks': (8, 'quietly'),
  'r1': (9, 'Keep only'), 'r2': (9, 'Judge'), 'r3': (9, 'And give'),
  'save': (10, 'Save'), 'send': (10, 'send it'), 'follow': (10, 'follow'), 'rem': (10, 'Never keep')}.items()}
open(SH + 'web/data.js', 'w').write('window.D=' + json.dumps({'dur': DUR, 'starts': STARTS, 'vo': VO, 'durs': DURS, 'spk': SPK,
  'cues': CUES, 'pages': PAGES, 'amp': amp.round(3).tolist(), 'marks': marks}) + ';')
json.dump({'dur': DUR, 'starts': STARTS, 'vo': VO, 'marks': marks, 'spk': SPK}, open(SH + 'web/data.json', 'w'))
print('DUR', round(DUR, 2), 'answer at', round(VO[7] / DUR, 2), [round(x, 1) for x in STARTS])
