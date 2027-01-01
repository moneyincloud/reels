# Bank unknown facts: weekly reel (Friday 18:00 IST)

Owner's order (chat, 24 Dec 2026): "replace kaadu bank with bank unknown facts". This series REPLACES the
Kaadu Bank / Animal Friday stories in the Friday 18:00 slot from Fri 1 Jan 2027. Built by the Friday agent (13:37 IST).

## Format
- One banking fact, rule or right most Indians do not know. ONE fact per reel, 30-45 s, hard max 45 s.
- The surprising number is on screen in the first frame and in the first spoken words. Never open with "Stop".
- Order: hook → the common belief → the real rule → a simple worked example in rupees → what to do
  (steps or where to complain) → clean "save this" card → "Send this to someone who...".
- PCJ paper-collage house style with its sounds, light paper, NO subtitles, no animal cast, no bank logos,
  no real people's photos. Source + date on screen.
- Voice alternates with state.json last_voice (male am_michael / female af_heart); check pronunciation with studio/myvoice/asr.py.
- Sunburst thumbnail, ONE background colour per topic, different from last week's; "BANK UNKNOWN FACTS · #N" + hook,
  3:4-grid safe, small follow hook. Story image + -yt.mp4 (studio/yt_endcard.py). mp4 < 100 MB.
- Facts: confirm the CURRENT rule from a primary source (RBI circulars / Master Directions / FAQs, DICGC, NPCI,
  the bank's own schedule of charges) and check for 2025-2027 changes. If it can't be confirmed, skip to the next topic.
  State exceptions that would change what a viewer should do. Don't repeat the 21 Dec "5 bank charges" reel.
- Compliance (PIPELINE §3): neutral tone, never accuse a bank of cheating, no advice to move money to/from a named bank,
  no return promises. Caption contains "Education only. Rules can change, check with your bank or RBI." and ends with
  "Bank unknown facts #N · follow for one every Friday".
- Queue: id bank-facts-N-<YYYY-MM-DD>, platforms [youtube, instagram, instagram_story] (no trial), story_delay_min 60,
  publish_at Friday 18:00, yt_title "Bank Unknown Facts #N: <fact> #shorts". state.json history tag "bank-facts".

## Episode plan (take the next one not in state.json history; the date is the target)
1. (1 Jan) Deposit insurance: the limit is per depositor per bank, not per account or branch
2. (8 Jan) ATM did not give cash but the account was debited: the time limit and daily compensation
3. (15 Jan) Bank lockers: what the bank does and does not pay if things go missing
4. (22 Jan) The basic savings account with no minimum balance that banks must offer
5. (29 Jan) Forgotten accounts: where unclaimed deposits go and how to search for them
6. Fraud on your account: how fast you must report it to limit your loss
7. Floating-rate home loans and prepayment charges
8. Loan closed: the deadline for returning your property papers
9. Closing a credit card: the bank's deadline and the penalty for delay
After that, pick a new fact not in state.json history.
These are topics only, not verified facts.
