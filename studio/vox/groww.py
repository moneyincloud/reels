"""Timing for the Groww business reel (motion/groww)."""
import json
SH = '/home/claude/reels/studio/groww/'
SCRIPT = [l['text'] for l in json.load(open(SH + 'lines.json'))]
DURS = json.load(open(SH + 'vo/durs.json'))
STARTS, VO = [], []; t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(t); VO.append(t + (0.15 if i == 0 else 0.3)); t = VO[-1] + d + 0.25
DUR = t + 1.3
def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase); assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off
def timing():
    return dict(VO=VO, DURS=DURS, STARTS=STARTS, DUR=DUR,
        prof=at(0,'seven hundred'), guess=at(0,'You won'), half=at(0,'half'),
        myth=at(1,'Most'), brk=at(1,'But Groww'), cl=at(1,'One point'), one3=at(1,'Nearly'),
        ipo=at(2,'Its IPO'), now=at(2,'Now the'), rev=at(2,"Last quarter"), frm=at(2,'From where'),
        twist=at(3,"Here's"), mf=at(3,'Mutual'), nol=at(3,"don't even"),
        sm=at(4,'First'), fl=at(4,'Interest'), cm=at(4,'Commodities'), pl=at(4,'Personal'),
        mtf=at(5,'Then'), lend=at(5,'Groww lends'), mt10=at(5,'Ten percent'), book=at(5,'and that loan'),
        stk=at(6,'Share'), beat=at(6,'But one'),
        fo=at(7,'Futures'), fo45=at(7,'Forty five'), ago=at(7,'A year ago'), fell=at(7,'It fell'), risk=at(7,"That's the risk"),
        send=at(8,'Send'), save=at(8,'Save it'), fol=at(8,'follow'), edu=at(8,'Education'), loop=at(8,'Now you know'))
