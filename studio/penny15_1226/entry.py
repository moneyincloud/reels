import json
W=json.load(open('studio/penny15_1226/week.json'))
RISK="Low price ≠ cheap. Check market cap, debt and NSE ASM/GSM surveillance lists. Penny stocks are volatile and can hit lower circuits."
def p(v): return ('+' if v>0 else '−')+f'{abs(v):.2f}%'
rows='\n'.join(f"{i+1}. {d['name']} ₹{d['close']:.2f} ({p(d['week_pct'])}; {d['below_hi']:.1f}% vs 1-yr high)" for i,d in enumerate(W))
src="Source: NSE via INDmoney, week ending 24 Dec 2026 (Thu 24 Dec close vs Fri 18 Dec close; 4 sessions, 25 Dec holiday). 52-week highs, market caps: INDmoney, 24 Dec close."
cap=f"""15 penny stocks this week: only 1 of 15 rose, and it did it in one single day 👇

Nifty 500 stocks under ₹50, week of 21–24 Dec 2026, best to worst:
{rows}

Yes Bank was slightly down going into Thursday (₹18.58 on 18 Dec → ₹18.47 at Wednesday 23 Dec close), then rose 6.61% on Thursday 24 Dec alone to ₹19.69 (NSE via INDmoney daily candles). Last week too, its gain came on the last day.
Vedanta Oil & Gas fell the most, −11.84%; −7.68% of that came on Monday 21 Dec (₹26.68 → ₹24.63).
Cheapest share ≠ smallest company: Vodafone Idea at ₹10.83 is worth ₹1.17 lakh crore; Tata Teleservices at ₹29.48 is worth ₹5,763 crore.
All 15 are below their 1-year high. Reliance Power is the furthest, 60.5% under ₹38.7. Suzlon is back on the list; Central Bank dropped off (₹31.87 vs Vedanta Power ₹31.22).

⚠️ {RISK}

Send this to the friend who buys anything under ₹50. New list every Saturday.

Which one surprised you? 👇

{src}
Not a buy/sell call. Education only. I may hold some of the stocks named.

#pennystocks #stockmarketindia #nifty500 #moneyincloud"""
ytd=f"""15 penny stocks (Nifty 500, under ₹50) and how they moved in the week of 21–24 Dec 2026 (4 sessions). Only 1 rose: Yes Bank +5.97%, all of it on Thursday 24 Dec (+6.61% that day). Worst: Vedanta Oil & Gas −11.84%, most of it on Monday. All 15 are below their 1-year high (Reliance Power −60.5%).

{rows}

{RISK}

{src}
Not a buy/sell call. Education only, not investment advice. I may hold some of the stocks named.
#pennystocks #stockmarketindia #shorts"""
B='15-penny-stocks-this-week-india-21-24-dec-2026'
e={'id':'penny15-weekly-2026-12-26','publish_at':'2026-12-26 12:00',
'video':B+'.mp4','yt_video':B+'-yt.mp4','cover':B+'-cover.jpg','story':B+'-story.jpg',
'first_comment':"Which of these 15 surprised you most this week? 👇",
'yt_title':"15 Penny Stocks This Week (21–24 Dec 2026): Only 1 Rose, Vedanta Oil & Gas −12% #shorts",
'yt_tags':["penny stocks","penny stocks india","penny stocks under 50","nifty 500","stock market this week","yes bank share","vedanta oil and gas share","vodafone idea share","reliance power share","suzlon share","moneyincloud"]}
assert len(e['yt_title'])<=100 and e['yt_title'].endswith('#shorts')
for must in ["Not a buy/sell call. Education only.","I may hold some of the stocks named.",RISK]: assert must in cap
J=lambda x: json.dumps(x,ensure_ascii=False)
s=f"""
- id: {e['id']}
  approved: true   # standing order: owner chat 19 Nov 2026 – weekly penny stocks (queued by the Sat 15 Penny Stocks scheduled task)
  publish_at: {e['publish_at']}
  platforms: [youtube, instagram, instagram_trial, instagram_story]
  video: {e['video']}
  yt_video: {e['yt_video']}
  cover: {e['cover']}
  story: {e['story']}
  story_delay_min: 60
  ig_caption: {J(cap)}
  first_comment: {J(e['first_comment'])}
  yt_title: {J(e['yt_title'])}
  yt_description: {J(ytd)}
  yt_tags: {J(e['yt_tags'])}
"""
open('studio/penny15_1226/entry.yaml','w').write(s); open('studio/penny15_1226/caption.txt','w').write(cap); print(len(e['yt_title']))
