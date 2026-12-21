import json
B='kings-treasury-ep7-one-basket-every-full-moon-sip-rupee-cost-averaging'
cap=open('/home/claude/reels/studio/kt7/caption.txt').read().strip()
yd=("King's Treasury Episode 7, One Basket Every Full Moon: SIP and rupee cost averaging as a story. General Veeran waits for the perfect price and buys nothing; Prince Arun spends 12 coins every full moon. Prices 4, 2, 3, 6 coins give him 3, 6, 4, 2 baskets: 48 coins for 15 baskets = 3.20 per basket, below the 3.75 average price. Story numbers are illustrations.\n"
 "Real data: SIP contributions were Rs 31,965 crore in November 2026, from 9.99 crore contributing SIP accounts (AMFI Monthly Note, November 2026).\n"
 "3 rules: pick a date and stick to it; keep buying when prices fall; give it years. Averaging never guarantees a profit, and SIPs can lose money too.\n"
 "Sources: AMFI Monthly Note, November 2026 (amfiindia.com), SIP trend table; story maths ours (48 / 15 = 3.20; (4+2+3+6) / 4 = 3.75).\n"
 "Not a buy/sell call. Education only.\nEpisode 7 of King's Treasury · follow for episode 8")
e=f'''
- id: kt7-2026-12-21
  approved: true   # standing order: owner chat 19 Nov 2026 – King's Treasury weekly (queued by the King's Treasury agent, Mon 21 Dec 2026)
  publish_at: 2026-12-21 18:00
  platforms: [youtube, instagram, instagram_trial, instagram_story]
  video: {B}.mp4
  yt_video: {B}-yt.mp4
  cover: {B}-cover.jpg
  story: {B}-story.jpg
  story_delay_min: 60
  ig_caption: {json.dumps(cap,ensure_ascii=False)}
  first_comment: {json.dumps("Fixed date or wait for a dip? Which one are you, Arun or Veeran? 👇",ensure_ascii=False)}
  yt_title: {json.dumps("King's Treasury Ep 7: One Basket Every Full Moon (SIP Explained) #shorts")}
  yt_description: {json.dumps(yd,ensure_ascii=False)}
  yt_tags: {json.dumps(["sip","sip explained","rupee cost averaging","mutual fund sip","king's treasury","money story","personal finance india","moneyincloud"])}
'''
q='/home/claude/reels/autopost/queue.yaml'
s=open(q).read()
assert 'kt7-2026-12-21' not in s
if not s.endswith('\n'): s+='\n'
open(q,'w').write(s+e.lstrip('\n'))
import yaml; d=yaml.safe_load(open(q)); x=[i for i in d if i.get('id')=='kt7-2026-12-21'][0]; print(x['publish_at'],x['yt_title'],len(x['yt_title']),x['ig_caption'][-55:])
