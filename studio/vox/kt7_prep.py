"""Prep data.js for King's Treasury Ep 7 'One Basket Every Full Moon' (SIP / rupee-cost averaging), PCJ collage finish."""
import json, subprocess, numpy as np, sys, os
sys.path.insert(0, '.')
import listx as LX
SH = '../kt7/'
SCRIPT = json.load(open(SH + 'script.json')); SPK = ['H'] * len(SCRIPT)
DURS = json.load(open(SH + 'vo/durs.json'))
STARTS, VO, DUR = LX.timing(SCRIPT, DURS, lead=0.15, tail=0.3)
def at(i, ph, off=0.0):
    s = SCRIPT[i]; k = s.find(ph); assert k >= 0, (i, ph)
    return VO[i] + DURS[i] * k / len(s) + off
P = lambda tag, k=0: LX.POSE[tag][k]
CUES = sorted([
 (0, P('stop')), (at(0, 'Prince Arun', -0.1), P('wholesome_win')), (at(0, 'Veeran got', -0.1), P('facepalm')),
 (VO[1], P('wave')), (at(1, 'Today', -0.1), P('think')),
 (VO[2], P('smug')), (at(2, 'But the price', -0.1), P('watcher')), (at(2, 'keeps waiting', -0.1), P('bored')),
 (VO[3], P('calm')), (at(3, 'Every full moon', -0.1), P('dip_buyer')),
 (VO[4], P('math')), (at(4, 'So Arun', -0.1), P('analysis')), (VO[5], P('secret')),
 (VO[6], P('analysis')), (at(6, 'Three point two', -0.1), P('eureka_up')), (at(6, 'Veeran?', -0.1), P('facepalm')),
 (VO[7], P('idea')), (at(7, 'rupee cost', -0.1), P('point')),
 (VO[8], P('analysis')), (at(8, 'thirty one', -0.1), P('rocket_shock')),
 (VO[9], P('point')), (at(9, 'Keep buying', -0.1), P('diamond_hands')), (at(9, 'And give', -0.1), P('zen_guru')),
 (VO[10], P('wave')), (at(10, 'Never wait', -0.1), P('stop'))])
used = sorted({p for _, p in CUES})
os.makedirs(SH + 'web/poses', exist_ok=True)
for p in used:
    LX.pose_img(p, 330).save(SH + f'web/poses/p{p:02d}.png')
PG = [
 (0, 'Never', 'Never wait for the *perfect price*'), (0, 'Prince Arun', 'Arun paid *less*'),
 (1, 'Welcome', "*King's Treasury,* episode 7."), (1, 'Today', '*Veeran* wants mangoes'),
 (2, "I'll buy", '"Only on the *perfect day*"'), (2, 'But the price', 'Price *4 → 6* coins'),
 (3, 'Prince Arun', '*Prince Arun* · the boring plan'), (3, 'Every full moon', '*12 coins* every full moon'),
 (4, 'In our story', 'Price: *4 · 2 · 3 · 6*'), (4, 'So Arun', 'Baskets: *3 · 6 · 4 · 2*'),
 (5, 'Stay', 'The maths *surprises*'),
 (6, 'Minister', '*Minister Mathi* adds it up'), (6, 'Three point two', '*3.2* per basket vs *3.75* average'),
 (6, 'Veeran?', 'Veeran: *0 baskets*'),
 (7, 'When prices', 'Price down → *more baskets*'), (7, 'rupee cost', 'This is how an *SIP* works'),
 (8, "India's", 'Real data · *AMFI*'), (8, 'thirty one', 'SIPs: *₹31,965 crore* in Nov'),
 (9, 'Three rules', '*3 rules* of the basket'),
 (10, 'Save', '*Save* · *send* · *follow*'), (10, 'Never wait', 'Never wait for the *perfect price.*'),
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
  'never': (0, 'Never'), 'perfect0': (0, 'perfect'), 'arun0': (0, 'Prince Arun'), 'less0': (0, 'less'), 'veeran0': (0, 'Veeran got'), 'nothing0': (0, 'nothing'),
  'ep': (1, 'Welcome'), 'last': (1, 'Last time'), 'today': (1, 'Today'), 'mango': (1, 'mango'),
  'boast': (2, "I'll buy"), 'pday': (2, 'perfect day'), 'jump': (2, 'jumps'), 'six2': (2, 'to six'), 'wait': (2, 'keeps waiting'),
  'arun': (3, 'Prince Arun'), 'boring': (3, 'boring'), 'moon': (3, 'Every full moon'), 'twelve': (3, 'twelve'), 'whatever': (3, 'whatever'),
  'story': (4, 'In our story'), 'pr1': (4, 'four,'), 'pr2': (4, 'two,'), 'pr3': (4, 'three,'), 'pr4': (4, 'then six'),
  'so': (4, 'So Arun'), 'b1': (4, 'three baskets'), 'b2': (4, 'then six,'), 'b3': (4, 'four, and'), 'b4': (4, 'and two'),
  'stay': (5, 'Stay'), 'maths': (5, 'maths'),
  'mathi': (6, 'Minister'), 'c48': (6, 'Forty eight'), 'b15': (6, 'fifteen'), 'p32': (6, 'Three point two'), 'avg': (6, 'below the average'), 'p375': (6, 'three point seven'), 'zero': (6, 'Veeran?'),
  'fell': (7, 'When prices'), 'more': (7, 'bought more'), 'rca': (7, 'rupee cost'), 'sip': (7, 'exactly what'),
  'amfi': (8, "India's"), 'sips': (8, 'S I Ps collected'), 'k31': (8, 'thirty one'), 'nov': (8, 'November'),
  'r1': (9, 'Pick a date'), 'r2': (9, 'Keep buying'), 'r3': (9, 'And give'),
  'save': (10, 'Save'), 'send': (10, 'send it'), 'follow': (10, 'follow'), 'rem': (10, 'Never wait')}.items()}
open(SH + 'web/data.js', 'w').write('window.D=' + json.dumps({'dur': DUR, 'starts': STARTS, 'vo': VO, 'durs': DURS, 'spk': SPK,
  'cues': CUES, 'pages': PAGES, 'amp': amp.round(3).tolist(), 'marks': marks}) + ';')
json.dump({'dur': DUR, 'starts': STARTS, 'vo': VO, 'marks': marks, 'spk': SPK}, open(SH + 'web/data.json', 'w'))
print('DUR', round(DUR, 2), 'answer at', round(VO[8] / DUR, 2), [round(x, 1) for x in STARTS])
