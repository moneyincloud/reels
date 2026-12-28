"""Prep data.js for King's Treasury Ep 8 'The Wizard's Promise' (investment scams / guaranteed returns), PCJ collage finish."""
import json, subprocess, numpy as np, sys, os
sys.path.insert(0, '.')
import listx as LX
SH = '../kt8/'
SCRIPT = json.load(open(SH + 'script.json')); SPK = ['H'] * len(SCRIPT)
DURS = json.load(open(SH + 'vo/durs.json'))
STARTS, VO, DUR = LX.timing(SCRIPT, DURS, lead=0.15, tail=0.3)
def at(i, ph, off=0.0):
    s = SCRIPT[i]; k = s.find(ph); assert k >= 0, (i, ph)
    return VO[i] + DURS[i] * k / len(s) + off
P = lambda tag, k=0: LX.POSE[tag][k]
CUES = sorted([
 (0, P('scam')), (at(0, 'The wizard', -0.1), P('secret')), (at(0, "Veeran's own", -0.1), P('facepalm')),
 (VO[1], P('wave')), (at(1, 'Today', -0.1), P('think')),
 (VO[2], P('guru_returns')), (at(2, 'Guaranteed', -0.1), P('alert')),
 (VO[3], P('inspect')), (at(3, 'A week later', -0.1), P('jackpot')), (at(3, 'friends rush', -0.1), P('fomo')),
 (VO[4], P('yolo')), (at(4, 'One full moon', -0.1), P('shock')), (VO[5], P('secret')),
 (VO[6], P('math')), (at(6, 'hundred percent', -0.1), P('rocket_shock')), (at(6, "Selvan's", -0.1), P('calm')),
 (VO[7], P('analysis')), (at(7, 'fake payout', -0.1), P('scam')), (at(7, "That's how", -0.1), P('point')),
 (VO[8], P('analysis')), (at(8, 'twenty two', -0.1), P('shock')), (at(8, 'About three', -0.1), P('stress')),
 (VO[9], P('point')), (at(9, 'Never join', -0.1), P('stop')), (at(9, 'And check', -0.1), P('inspect')),
 (VO[10], P('wave')), (at(10, 'Never trust', -0.1), P('stop'))])
used = sorted({p for _, p in CUES})
os.makedirs(SH + 'web/poses', exist_ok=True)
for p in used:
    LX.pose_img(p, 330).save(SH + f'web/poses/p{p:02d}.png')
PG = [
 (0, 'Never', 'Never trust a *guaranteed double*'), (0, 'The wizard', 'Payout = *his own gold*'),
 (1, 'Welcome', "*King's Treasury,* episode 8."), (1, 'Today', 'A *stranger* visits Veeran'),
 (2, 'Give me', '"I\'ll *double* it in a month"'), (2, 'Guaranteed', '*Guaranteed.* Only today.'),
 (3, 'Veeran tests', 'Test: *100 coins*'), (3, 'A week later', '*+10 coins* "profit"'),
 (3, 'friends rush', 'Friends *rush in*'),
 (4, 'So Veeran', '*1,000 coins* handed over'), (4, 'One full moon', 'The tent is *empty*'),
 (5, 'Stay', 'The real story is *bigger*'),
 (6, 'Minister', '*Minister Mathi* checks the maths'), (6, 'hundred percent', '*100% a month?*'),
 (6, "Selvan's", 'Honest shop: *~15 a year*'),
 (7, 'Those ten', 'The profit was *his own coins*'), (7, "That's how", 'How *investment scams* work'),
 (8, 'Home Ministry', 'Real data · *Home Ministry*'), (8, 'twenty two', '*₹22,495 crore* lost in 2025'),
 (8, 'About three', '*76%* investment scams'),
 (9, 'Three rules', '*3 rules* of the treasury'),
 (10, 'Save', '*Save* · *send* · *follow*'), (10, 'Never trust', 'Never trust a *guaranteed double.*'),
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
  'never': (0, 'Never'), 'double0': (0, 'guaranteed double'), 'wiz0': (0, 'The wizard'), 'payout0': (0, 'first payout'), 'own0': (0, "Veeran's own"),
  'ep': (1, 'Welcome'), 'last': (1, 'Last time'), 'today': (1, 'Today'), 'starry': (1, 'starry'), 'gen': (1, 'General'),
  'give': (2, 'Give me'), 'whisper': (2, 'whispers'), 'dbl': (2, 'double it'), 'month': (2, 'one month'), 'guar': (2, 'Guaranteed'), 'only': (2, 'Only today'),
  'test': (3, 'Veeran tests'), 'c100': (3, 'a hundred'), 'week': (3, 'A week later'), 'ten': (3, 'ten coins'), 'rush': (3, 'friends rush'), 'group': (3, 'secret group'),
  'hands': (4, 'So Veeran'), 'k1': (4, 'a thousand'), 'fm': (4, 'One full moon'), 'empty': (4, 'empty'),
  'stay': (5, 'Stay'), 'bigger': (5, 'much bigger'),
  'mathi': (6, 'Minister'), 'dmonth': (6, 'Doubling'), 'h100': (6, 'hundred percent'), 'selvan': (6, "Selvan's"), 'f15': (6, 'fifteen'),
  'own': (7, 'Those ten'), 'fake': (7, 'A fake'), 'rush2': (7, 'a rush'), 'grp2': (7, 'a secret'), 'how': (7, "That's how"),
  'real': (8, 'Home Ministry'), 'mha': (8, 'Home Ministry'), 'k22': (8, 'twenty two'), 'yr': (8, 'twenty twenty five'), 'q34': (8, 'About three'),
  'r1': (9, 'A guaranteed'), 'r2': (9, 'Never join'), 'r3': (9, 'And check'),
  'save': (10, 'Save'), 'send': (10, 'send it'), 'follow': (10, 'follow'), 'rem': (10, 'Never trust')}.items()}
open(SH + 'web/data.js', 'w').write('window.D=' + json.dumps({'dur': DUR, 'starts': STARTS, 'vo': VO, 'durs': DURS, 'spk': SPK,
  'cues': CUES, 'pages': PAGES, 'amp': amp.round(3).tolist(), 'marks': marks}) + ';')
json.dump({'dur': DUR, 'starts': STARTS, 'vo': VO, 'marks': marks, 'spk': SPK}, open(SH + 'web/data.json', 'w'))
print('DUR', round(DUR, 2), 'answer at', round(VO[7] / DUR, 2), [round(x, 1) for x in STARTS])
