import json
W=json.load(open('studio/penny15_1205/week.json'))
RISK="Low price ≠ cheap. Check market cap, debt and NSE ASM/GSM surveillance lists. Penny stocks are volatile and can hit lower circuits."
def p(v): return ('+' if v>0 else '−')+f'{abs(v):.2f}%'
rows='\n'.join(f"{i+1}. {d['name']} ₹{d['close']:.2f} ({p(d['week_pct'])}, {d['below_hi']:.1f}% vs 1-yr high ₹{d['hi52']:g})" for i,d in enumerate(W))
src="Source: NSE via INDmoney, week ending 4 Dec 2026 (Friday close 4 Dec vs 27 Nov; 5 sessions). 52-week highs and market caps: INDmoney, 4 Dec 2026 close."
cap=f"""15 penny stocks this week: one jumped 18% in a single day after 4 red days 👇

Nifty 500 stocks under ₹50, week of 30 Nov–4 Dec 2026, best to worst:
{rows}

Ola Electric fell four days in a row (₹32.04 → ₹28.84), then rose 18.27% on Friday 4 Dec alone to ₹34.11 (NSE via INDmoney daily candles).
Only 5 of 15 rose. Tata Teleservices was last for the second week running. Suzlon made the list by 2 paise (₹35.20 vs Vedanta Power ₹35.22).
All 15 are below their 1-year high. Reliance Power is the furthest, 56.0% under ₹39.62.

⚠️ {RISK}

Send this to the friend who buys anything under ₹50. New list every Saturday.

Which one surprised you? 👇

{src}
Not a buy/sell call. Education only. I may hold some of the stocks named.

#pennystocks #stockmarketindia #nifty500 #moneyincloud"""
ytd=f"""15 penny stocks (Nifty 500, under ₹50) and how they moved in the week of 30 Nov–4 Dec 2026. Only 5 rose: Ola Electric +6.46% (after four down days it rose 18.27% on Friday 4 Dec alone), Vodafone Idea +3.38%, Reliance Power +1.93%, Trident +1.44%, Vedanta Iron & Steel +0.45%. Worst: Tata Teleservices −4.08%, last for the second week in a row. Last week's top riser Bharat Coking Coal fell 2.35%. All 15 are below their 1-year high (Reliance Power −56.0%).

{rows}

{RISK}

{src}
Not a buy/sell call. Education only, not investment advice. I may hold some of the stocks named.
#pennystocks #stockmarketindia #shorts"""
e={'id':'penny15-weekly-2026-12-05','publish_at':'2026-12-05 11:00',
'video':'15-penny-stocks-this-week-india-30-nov-4-dec-2026.mp4','yt_video':'15-penny-stocks-this-week-india-30-nov-4-dec-2026-yt.mp4',
'cover':'15-penny-stocks-this-week-india-30-nov-4-dec-2026-cover.jpg','story':'15-penny-stocks-this-week-india-30-nov-4-dec-2026-story.jpg',
'story_delay_min':60,'ig_caption':cap,'first_comment':"Which of these 15 surprised you most this week? 👇",
'yt_title':"15 Penny Stocks This Week (30 Nov–4 Dec 2026): Ola Electric +18% in One Day #shorts",'yt_description':ytd,
'yt_tags':["penny stocks","penny stocks india","penny stocks under 50","nifty 500","stock market this week","ola electric share","tata teleservices share","vodafone idea share","reliance power share","suzlon share","moneyincloud"]}
assert len(e['yt_title'])<=100
J=json.dumps
s=f"""
- id: {e['id']}
  approved: true   # standing order: owner chat 19 Nov 2026 – weekly penny stocks (queued by the Sat 15 Penny Stocks scheduled task; moved 12:00→11:00, salsplit post at 12:30)
  publish_at: {e['publish_at']}
  platforms: [youtube, instagram, instagram_trial, instagram_story]
  video: {e['video']}
  yt_video: {e['yt_video']}
  cover: {e['cover']}
  story: {e['story']}
  story_delay_min: 60
  ig_caption: {J(cap,ensure_ascii=False)}
  first_comment: {J(e['first_comment'],ensure_ascii=False)}
  yt_title: {J(e['yt_title'],ensure_ascii=False)}
  yt_description: {J(ytd,ensure_ascii=False)}
  yt_tags: {J(e['yt_tags'],ensure_ascii=False)}
"""
open('studio/penny15_1205/entry.yaml','w').write(s); open('studio/penny15_1205/caption.txt','w').write(cap); print(cap)
