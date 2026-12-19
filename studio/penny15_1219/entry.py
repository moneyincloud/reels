import json
W=json.load(open('studio/penny15_1219/week.json'))
RISK="Low price ≠ cheap. Check market cap, debt and NSE ASM/GSM surveillance lists. Penny stocks are volatile and can hit lower circuits."
def p(v): return ('+' if v>0 else '−')+f'{abs(v):.2f}%'
rows='\n'.join(f"{i+1}. {d['name']} ₹{d['close']:.2f} ({p(d['week_pct'])}, {d['below_hi']:.1f}% vs 1-yr high ₹{d['hi52']:g})" for i,d in enumerate(W))
src="Source: NSE via INDmoney, week ending 18 Dec 2026 (Friday close 18 Dec vs 11 Dec; 5 sessions). 52-week highs and market caps: INDmoney, 18 Dec 2026 close."
cap=f"""15 penny stocks this week: only 2 rose, and the best one was red going into Friday 👇

Nifty 500 stocks under ₹50, week of 14–18 Dec 2026, best to worst:
{rows}

Yes Bank was down for the week going into Friday (₹18.06 on 11 Dec → ₹17.73 at Thursday 17 Dec close), then rose 4.79% on Friday 18 Dec alone to ₹18.58 (NSE via INDmoney daily candles).
Ola Electric fell the most, −10.19%; most of it on Monday 14 Dec (₹33.38 → ₹30.99).
Cheapest share ≠ smallest company: Vodafone Idea at ₹11.05 is worth ₹1.20 lakh crore; Tata Teleservices at ₹30.58 is worth ₹5,978 crore.
All 15 are below their 1-year high. Reliance Power is the furthest, 59.6% under ₹39.39. Suzlon missed the list by 8 paise (₹33.46 vs Central Bank ₹33.38).

⚠️ {RISK}

Send this to the friend who buys anything under ₹50. New list every Saturday.

Which one surprised you? 👇

{src}
Not a buy/sell call. Education only. I may hold some of the stocks named.

#pennystocks #stockmarketindia #nifty500 #moneyincloud"""
ytd=f"""15 penny stocks (Nifty 500, under ₹50) and how they moved in the week of 14–18 Dec 2026. Only 2 rose: Yes Bank +2.88% (down for the week going into Friday, then +4.79% on Friday 18 Dec alone) and IRB Infrastructure +0.44%. Worst: Ola Electric −10.19%, most of it on Monday. All 15 are below their 1-year high (Reliance Power −59.6%).

{rows}

{RISK}

{src}
Not a buy/sell call. Education only, not investment advice. I may hold some of the stocks named.
#pennystocks #stockmarketindia #shorts"""
B='15-penny-stocks-this-week-india-14-18-dec-2026'
e={'id':'penny15-weekly-2026-12-19','publish_at':'2026-12-19 12:00',
'video':B+'.mp4','yt_video':B+'-yt.mp4','cover':B+'-cover.jpg','story':B+'-story.jpg',
'first_comment':"Which of these 15 surprised you most this week? 👇",
'yt_title':"15 Penny Stocks This Week (14–18 Dec 2026): Only 2 Rose, Ola Electric −10% #shorts",
'yt_tags':["penny stocks","penny stocks india","penny stocks under 50","nifty 500","stock market this week","yes bank share","ola electric share","vodafone idea share","reliance power share","irb infra share","moneyincloud"]}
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
open('studio/penny15_1219/entry.yaml','w').write(s); open('studio/penny15_1219/caption.txt','w').write(cap); print(cap)
