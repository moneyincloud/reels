import json
W=json.load(open('studio/penny15_0102/week.json'))
RISK="Low price ≠ cheap. Check market cap, debt and NSE ASM/GSM surveillance lists. Penny stocks are volatile and can hit lower circuits."
def p(v): return ('+' if v>0 else '−')+f'{abs(v):.2f}%'
rows='\n'.join(f"{i+1}. {d['name']} ₹{d['close']:.2f} ({p(d['week_pct'])}; {d['below_hi']:.1f}% vs 1-yr high)" for i,d in enumerate(W))
src="Source: NSE via INDmoney, week ending 1 Jan 2027 (Fri 1 Jan close vs Thu 24 Dec close; 5 sessions). 52-week highs, market caps: INDmoney, 1 Jan 2027 close."
cap=f"""15 penny stocks this week: last week's worst is now number one, and it did it in one day 👇

Nifty 500 stocks under ₹50, week of 28 Dec 2026 – 1 Jan 2027, best to worst:
{rows}

Vedanta Oil & Gas was last week's worst (−11.84%). This week it's the best, +8.63%. It was flat for four days (₹23.52 on 24 Dec → ₹23.55 at Thursday 31 Dec close), then rose 8.49% on Friday 1 Jan alone to ₹25.55 (NSE via INDmoney daily candles).
Yes Bank: third green week in a row.
Vodafone Idea, the cheapest of the 15, fell the most: −7.39%; −5.41% of that came on Wednesday 30 Dec (₹10.54 → ₹9.97).
Cheapest share ≠ smallest company: Vodafone Idea at ₹10.03 is worth ₹1.09 lakh crore; Tata Teleservices at ₹28.06 is worth ₹5,486 crore.
All 15 are below their 1-year high. Reliance Power is the furthest, 59.2% under ₹36.41. Vedanta Power (+11.56%, ₹34.83) rose off the list.

⚠️ {RISK}

Send this to the friend who buys anything under ₹50.

Which one surprised you? 👇

{src}
Not a buy/sell call. Education only. I may hold some of the stocks named.

#pennystocks #stockmarketindia #nifty500 #moneyincloud"""
ytd=f"""15 penny stocks (Nifty 500, under ₹50) and how they moved in the week of 28 Dec 2026 – 1 Jan 2027 (5 sessions). Best: Vedanta Oil & Gas +8.63%, last week's worst, with +8.49% on Friday 1 Jan alone. Worst: Vodafone Idea −7.39%, most of it on Wednesday 30 Dec. 5 of 15 rose. All 15 are below their 1-year high (Reliance Power −59.2%).

{rows}

{RISK}

{src}
Not a buy/sell call. Education only, not investment advice. I may hold some of the stocks named.
#pennystocks #stockmarketindia #shorts"""
B='15-penny-stocks-this-week-india-28-dec-2026-1-jan-2027'
e={'id':'penny15-weekly-2027-01-02','publish_at':'2027-01-02 13:00',
'video':B+'.mp4','yt_video':B+'-yt.mp4','cover':B+'-cover.jpg','story':B+'-story.jpg',
'first_comment':"Which of these 15 surprised you most this week? 👇",
'yt_title':"15 Penny Stocks This Week (28 Dec–1 Jan 2027): Worst to #1, Vedanta Oil & Gas +8.6% #shorts",
'yt_tags':["penny stocks","penny stocks india","penny stocks under 50","nifty 500","stock market this week","yes bank share","vedanta oil and gas share","vodafone idea share","reliance power share","bharat coking coal share","moneyincloud"]}
assert len(e['yt_title'])<=100 and e['yt_title'].endswith('#shorts')
for must in ["Not a buy/sell call. Education only.","I may hold some of the stocks named.",RISK]: assert must in cap
J=lambda x: json.dumps(x,ensure_ascii=False)
s=f"""
- id: {e['id']}
  approved: true   # standing order: owner chat 19 Nov 2026 – weekly penny stocks (queued by the Sat 15 Penny Stocks scheduled task; moved 12:00→13:00, monthly losers reel at 12:00)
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
open('studio/penny15_0102/entry.yaml','w').write(s); open('studio/penny15_0102/caption.txt','w').write(cap); print(len(e['yt_title']))
