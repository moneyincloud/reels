"""Prep data.js for King's Treasury Ep 4 'The Royal Granary' (emergency fund), PCJ collage finish."""
import json, subprocess, numpy as np, sys, os
sys.path.insert(0, '.')
import listx as LX
SH = '../kt4/'
SCRIPT = json.load(open(SH + 'script.json')); SPK = ['H'] * len(SCRIPT)
DURS = json.load(open(SH + 'vo/durs.json'))
STARTS, VO, DUR = LX.timing(SCRIPT, DURS, lead=0.15, tail=0.3)
def at(i, ph, off=0.0):
    s = SCRIPT[i]; k = s.find(ph); assert k >= 0, (i, ph)
    return VO[i] + DURS[i] * k / len(s) + off
P = lambda tag, k=0: LX.POSE[tag][k]
CUES = sorted([
 (0, P('stop')), (at(0, 'Veeran', -0.1), P('sad')), (VO[1], P('wave')), (at(1, 'Today', -0.1), P('alert')),
 (VO[2], P('calm')), (at(2, 'Six months', -0.1), P('proud')), (VO[3], P('laugh')), (at(3, "I'll trade", -0.1), P('fomo')),
 (VO[4], P('shock')), (at(4, 'Rice prices', -0.1), P('stress')), (VO[5], P('nervous')), (at(5, 'drought year', -0.2), P('alert')),
 (VO[6], P('cry')), (at(6, 'Mathi opens', -0.1), P('zen_guru')), (VO[7], P('analysis')), (at(7, 'fell', -0.1), P('panic_sell')),
 (VO[8], P('think')), (at(8, 'could wait', -0.1), P('hodl')), (at(8, 'On twenty', -0.1), P('wholesome_win')),
 (VO[9], P('point')), (at(9, 'never spend', -0.1), P('scam')), (VO[10], P('wave')), (at(10, 'Never invest', -0.1), P('confident'))])
used = sorted({p for _, p in CUES})
os.makedirs(SH + 'web/poses', exist_ok=True)
for p in used:
    LX.pose_img(p, 330).save(SH + f'web/poses/p{p:02d}.png')
PG = [
 (0, 'Never', 'Before your *first rupee* in stocks…'), (0, 'Veeran', '*Veeran* learned it the hard way'),
 (1, 'Welcome', "*King's Treasury,* episode 4."), (1, 'Today', 'A *drought* is coming'),
 (2, 'Every year', '*Minister Mathi* · the granary'), (2, 'Six months', '*6 months* of rice, locked'),
 (3, 'Veeran laughs', '"*Idle rice?*"'), (3, "I'll trade", 'All of it → *gold*'),
 (4, 'Then', '*No rain.*'), (4, 'Rice prices', 'Gold buys *half*'),
 (5, 'Stay', 'Our market had a *drought* too'),
 (6, 'Veeran has', 'Veeran *sells his field*'), (6, 'Mathi opens', 'The king *sells nothing*'),
 (7, 'On twenty', '*23 March 2020*'), (7, 'fell', 'Nifty 50: *−13% in a day*'),
 (8, 'People with no', 'No savings → *forced to sell*'), (8, 'People with a', 'A granary → *could wait*'), (8, 'On twenty', '27 Nov 2026: *25,607*'),
 (9, 'Three rules', '*3 rules* of the granary'),
 (10, 'Save', '*Save* · *send* · *follow*'), (10, 'Never invest', 'Build the *granary* first.'),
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
  'never': (0, 'Never'), 'build': (0, 'build this'), 'veeran0': (0, 'Veeran'), 'drought0': (0, 'one drought'),
  'ep': (1, 'Welcome'), 'last': (1, 'Last time'), 'today': (1, 'Today'),
  'mathi': (2, 'Minister'), 'fills': (2, 'fills'), 'six': (2, 'Six months'), 'locked': (2, 'locked'), 'never2': (2, 'never touched'),
  'laugh': (3, 'Veeran laughs'), 'idle': (3, 'idle'), 'trade': (3, "I'll trade"), 'richer': (3, 'grow richer'),
  'norain': (4, 'no rain'), 'jump': (4, 'Rice prices'), 'half': (4, 'half'),
  'stay': (5, 'Stay'), 'dry': (5, 'drought year'),
  'sell': (6, 'Veeran has'), 'cheap': (6, 'cheap'), 'opens': (6, 'Mathi opens'), 'nothing': (6, 'sells nothing'),
  'date': (7, 'On twenty'), 'lock': (7, 'lockdown'), 'nifty': (7, 'Nifty'), 'thirteen': (7, 'thirteen'), 'v7610': (7, 'seven thousand'),
  'nosave': (8, 'People with no'), 'wait': (8, 'People with a'), 'nov': (8, 'On twenty'), 'v25607': (8, 'twenty five thousand'),
  'r1': (9, 'Fill it'), 'r2': (9, 'Keep it'), 'r3': (9, 'never spend'),
  'save': (10, 'Save'), 'send': (10, 'send it'), 'follow': (10, 'follow'), 'rem': (10, 'Never invest')}.items()}
open(SH + 'web/data.js', 'w').write('window.D=' + json.dumps({'dur': DUR, 'starts': STARTS, 'vo': VO, 'durs': DURS, 'spk': SPK,
  'cues': CUES, 'pages': PAGES, 'amp': amp.round(3).tolist(), 'marks': marks}) + ';')
json.dump({'dur': DUR, 'starts': STARTS, 'vo': VO, 'marks': marks, 'spk': SPK}, open(SH + 'web/data.json', 'w'))
print('DUR', round(DUR, 2), 'answer at', round(VO[7] / DUR, 2), [round(x, 1) for x in STARTS])
