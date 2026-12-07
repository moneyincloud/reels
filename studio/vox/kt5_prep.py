"""Prep data.js for King's Treasury Ep 5 'The Money Lender's Ring' (debt interest), PCJ collage finish."""
import json, subprocess, numpy as np, sys, os
sys.path.insert(0, '.')
import listx as LX
SH = '../kt5/'
SCRIPT = json.load(open(SH + 'script.json')); SPK = ['H'] * len(SCRIPT)
DURS = json.load(open(SH + 'vo/durs.json'))
STARTS, VO, DUR = LX.timing(SCRIPT, DURS, lead=0.15, tail=0.3)
def at(i, ph, off=0.0):
    s = SCRIPT[i]; k = s.find(ph); assert k >= 0, (i, ph)
    return VO[i] + DURS[i] * k / len(s) + off
P = lambda tag, k=0: LX.POSE[tag][k]
CUES = sorted([
 (0, P('stop')), (at(0, 'Three percent', -0.1), P('broke')), (VO[1], P('wave')), (at(1, 'Today', -0.1), P('alert')),
 (VO[2], P('secret')), (at(2, 'only three', -0.1), P('scam')), (VO[3], P('laugh')), (at(3, 'He spends', -0.1), P('money_rain')),
 (VO[4], P('think')), (at(4, "next month's", -0.1), P('math')), (VO[5], P('nervous')), (at(5, 'wallet', -0.2), P('alert')),
 (VO[6], P('stress')), (at(6, 'doubled', -0.1), P('shock')), (VO[7], P('analysis')), (at(7, 'forty point', -0.1), P('rocket_shock')),
 (VO[8], P('taxman')), (at(8, 'one lakh forty', -0.1), P('liquidated')),
 (VO[9], P('point')), (at(9, 'Never borrow', -0.1), P('cross')), (at(9, 'clear the', -0.1), P('confident')), (VO[10], P('wave')), (at(10, 'Never touch', -0.1), P('stop'))])
used = sorted({p for _, p in CUES})
os.makedirs(SH + 'web/poses', exist_ok=True)
for p in used:
    LX.pose_img(p, 330).save(SH + f'web/poses/p{p:02d}.png')
PG = [
 (0, 'Never', "The *money lender's* ring"), (0, 'Three percent', '*3% a month* → debt *×2*'),
 (1, 'Welcome', "*King's Treasury,* episode 5."), (1, 'Today', 'Veeran needs *gold*'),
 (2, 'The money', 'A *gold ring* on the table'), (2, 'A hundred', '*100 coins* · *3% a month*'),
 (3, 'Veeran laughs', '"*3%? Nothing.*"'), (3, 'He spends', 'All of it → *a feast*'),
 (4, 'But every', 'Interest *joins the debt*'), (4, "next month's", 'Next 3% is *bigger*'),
 (5, 'Stay', 'This ring is in *your wallet*'),
 (6, 'After one', '1 year → *143 coins*'), (6, 'After two', '2 years → *203 coins*'),
 (7, 'Minister', '*Minister Mathi* · the scroll'), (7, 'forty point', 'Credit card: *40.2% a year*'),
 (8, 'Leave', '*₹1 lakh* left unpaid'), (8, 'one lakh forty', '→ about *₹1.48 lakh*'),
 (9, 'Three rules', '*3 rules* of the ring'),
 (10, 'Save', '*Save* · *send* · *follow*'), (10, 'Never touch', 'Never touch *the ring.*'),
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
  'never': (0, 'Never'), 'ring0': (0, 'ring'), 'pct0': (0, 'Three percent'), 'dbl0': (0, 'doubled'),
  'ep': (1, 'Welcome'), 'last': (1, 'Last time'), 'today': (1, 'Today'), 'shop': (1, 'shop'),
  'lender': (2, 'The money'), 'slides': (2, 'slides'), 'hundred': (2, 'A hundred'), 'three': (2, 'only three'),
  'laugh': (3, 'Veeran laughs'), 'nothing': (3, 'nothing'), 'spends': (3, 'He spends'), 'feast': (3, 'feast'),
  'joins': (4, 'joins'), 'bigger': (4, 'bigger'),
  'stay': (5, 'Stay'), 'wallet': (5, 'wallet'),
  'y1': (6, 'After one'), 'c143': (6, 'a hundred and forty'), 'y2': (6, 'After two'), 'c203': (6, 'two hundred'), 'dbl': (6, 'doubled'),
  'mathi': (7, 'Minister'), 'sbi': (7, 'SBI'), 'p335': (7, 'three point'), 'p402': (7, 'forty point'),
  'lakh': (8, 'Leave'), 'year': (8, 'for a year'), 'v148': (8, 'one lakh forty'), 'fees': (8, 'plus tax'),
  'r1': (9, 'Pay the'), 'r2': (9, 'Never borrow'), 'r3': (9, 'clear the'),
  'save': (10, 'Save'), 'send': (10, 'send it'), 'follow': (10, 'follow'), 'rem': (10, 'Never touch')}.items()}
open(SH + 'web/data.js', 'w').write('window.D=' + json.dumps({'dur': DUR, 'starts': STARTS, 'vo': VO, 'durs': DURS, 'spk': SPK,
  'cues': CUES, 'pages': PAGES, 'amp': amp.round(3).tolist(), 'marks': marks}) + ';')
json.dump({'dur': DUR, 'starts': STARTS, 'vo': VO, 'marks': marks, 'spk': SPK}, open(SH + 'web/data.json', 'w'))
print('DUR', round(DUR, 2), 'answer at', round(VO[7] / DUR, 2), [round(x, 1) for x in STARTS])
