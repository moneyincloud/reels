import json
B='kings-treasury-ep8-wizards-promise-investment-scams-guaranteed-returns'
cap=open('/home/claude/reels/studio/kt8/caption.txt').read().strip()
yd=("King's Treasury Episode 8, The Wizard's Promise: how investment scams work, told as a story. A stranger promises General Veeran he will double his gold in one month, guaranteed. Veeran tests him with 100 coins and gets 10 coins of 'profit', friends rush into the secret group, he hands over 1,000 coins, and one full moon later the tent is empty. The 'profit' was Veeran's own coins. Story numbers are illustrations (doubling every month = +100% a month; x2 for 12 months = x4,096).\n"
 "Real data: Indians lost Rs 22,495 crore to cyber fraud in 2025, and investment scams were 76% of the money lost (Ministry of Home Affairs data, reported by ThePrint, 21 Feb 2026).\n"
 "3 rules: a guaranteed return is a red flag; never join invite-only tip groups (SEBI caution, 23 Oct 2026); check the adviser or broker is registered on the SEBI website before you pay.\n"
 "Sources: ThePrint, 'Cybercrime saw 24% spike in 2025, Indians lost Rs 22,495 crore, mainly in investment scams' (21 Feb 2026, MHA data); YourStory, 'Sebi cautions investors against fraudulent stock-tip WhatsApp groups' (23 Oct 2026); story maths ours.\n"
 "Not a buy/sell call. Education only.\nEpisode 8 of King's Treasury · follow for episode 9")
e=f'''
- id: kt8-2026-12-28
  approved: true   # standing order: owner chat 19 Nov 2026 – King's Treasury weekly (queued by the King's Treasury agent, Mon 28 Dec 2026; moved 18:00 -> 19:30 because trap44 IG reel is at 17:00)
  publish_at: 2026-12-28 19:30
  platforms: [youtube, instagram, instagram_trial, instagram_story]
  video: {B}.mp4
  yt_video: {B}-yt.mp4
  cover: {B}-cover.jpg
  story: {B}-story.jpg
  story_delay_min: 60
  ig_caption: {json.dumps(cap,ensure_ascii=False)}
  first_comment: {json.dumps("Has a 'guaranteed profit' group ever added you? Veeran or Mathi, which one are you? 👇",ensure_ascii=False)}
  yt_title: {json.dumps("King's Treasury Ep 8: The Wizard's Promise (How Investment Scams Work) #shorts")}
  yt_description: {json.dumps(yd,ensure_ascii=False)}
  yt_tags: {json.dumps(["investment scam","investment fraud india","guaranteed returns scam","whatsapp stock tips scam","sebi warning","king's treasury","money story","personal finance india","moneyincloud"])}
'''
q='/home/claude/reels/autopost/queue.yaml'
s=open(q).read()
assert 'kt8-2026-12-28' not in s
if not s.endswith('\n'): s+='\n'
open(q,'w').write(s+e.lstrip('\n'))
import yaml; d=yaml.safe_load(open(q)); x=[i for i in d if i.get('id')=='kt8-2026-12-28'][0]; print(x['publish_at'],x['yt_title'],len(x['yt_title']),x['ig_caption'][-55:])
