# December 2026: one save/share reel a day, 7:30 pm IST

Owner's standing order (chat, 30 Nov 2026 00:22 IST): "create all the reels and schedule it till Dec end each day".
Chosen: daily auto-build with fresh data, 7:30 pm slot, videos stored as GitHub Release assets (tag media-2026-12).

Built and queued already:
- 1 Dec: salsplit-2026-12-01 (₹1 lakh salary split; Instagram re-cut to 40 s, male)
- 2 Dec: qual15-2026-12-02 (15 quality small caps; Instagram re-cut to 45 s, female)

Daily builder rules (every day below). UPDATED 1 Dec 2026 after the 28-day Instagram stats review
(owner said "do it all"): viewers average 6-16 s on our reels, 99% of reach is non-followers, trial copies got 0-1 views.
- LENGTH: 30-45 s, hard max 45 s. ONE idea per reel; if a topic needs more, cut it down to the one number that matters.
  Templates for the short format: studio/vox/split40.py (stacked build) and studio/vox/q15short.py (list boards).
- HOOK: the big number/answer is on screen in the FIRST frame and in the first spoken words (e.g. "₹1.84 crore. That's what...").
  No label-then-build intro, and NO 0.5 s cover clip at the start: assemble video + audio only; the cover jpg is set separately.
- ENDING: one "Send this to the friend who..." stamp (shares are the strongest reach signal) + a clean screenshot card.
  When there is a useful sheet/checklist, add "Comment KEYWORD and I'll DM you the sheet": write guides/<slug>.md and add a
  rule in autopost/comment_rules.yaml (copy salary-split-sheet).
- PLATFORMS: [youtube, instagram, instagram_story]. NO instagram_trial (switched off in post.py too).
- VOLUME: max 2 Instagram posts a day = the Gold Today carousel + this one 7:30 pm reel. Don't add extra reels on the same day.
- TOPICS: practical money maths with a ₹ figure (best performers: home loan, dividends, 10 money numbers, salary split,
  gold bill vs board rate, penny-stock weekly). Avoid off-niche topics (AI agents, car sales).
- House style: PCJ paper collage, NO subtitles. Audio from *_audio.py, thumbnail from thumb_*.py, render with render_mod.py.
- Voice: alternate with studio/state.json last_voice (female af_heart / male am_michael), Kokoro: kokoro/vo.py <slug> <voice> 1.1.
- Real, sourced data only (WebSearch/WebFetch; prices from INDmoney). Label rules of thumb as "rule of thumb"
  and projections as "illustration, not guaranteed". Never use portfolio/holdings/networth tools.
- Captions: "Not financial advice. Education only." and when stocks are named "Not a buy/sell call. I may hold some of the stocks named."
- No real person's photo, no brand logos except to identify a company, no copying other creators.
- Names in stories are fictional and labelled so.

| Date | Slug | Reel | Format / hook | Must-check data |
|---|---|---|---|---|
| 3 Dec | diefolder | "If you die tomorrow" family money folder | Checklist that fills in: "Would your family know where your money is?" | Nominee rules, claim basics (bank, demat, EPF, insurance) |
| 4 Dec | endowment | STOP buying endowment plans. Here's the maths | Forbid-the-advice: ₹50k/yr for 20 yrs, endowment IRR vs term + SIP | Typical endowment IRR (4–6%), term premium example, SIP 12% illustration |
| 5 Dec | goldsisters | Two sisters: gold jewellery vs gold ETF, 10 years | Story; tag your sister | Gold price 10 yrs ago vs now, making charges, GST 3%, ETF expense |
| 6 Dec | docs12 | 12 money documents every family must keep ready | Screenshot checklist | PAN-Aadhaar, nominee, will, policies, demat CMR, property papers |
| 7 Dec | taxcal | Money calendar 2027: every deadline | Countdown by month | Advance tax dates, ITR due date FY26-27, PPF/NPS minimums |
| 8 Dec | retireage | How much you need by 30/40/50/60 to retire | Empty list fills in | Expenses, inflation 6%, 25–30x rule (label rule of thumb) |
| 9 Dec | pf6 | 6 things nobody told you about your PF. Can you get all? | 5-second dense replay | EPF rate FY 2025-26, withdrawal rules, EPS, tax on interest >₹2.5 L |
| 10 Dec | crcard | Credit card trap: how a ₹50,000 bill becomes ₹80,000 | Maths story | Typical card interest 36–45%/yr, minimum due rules |
| 11 Dec | whichaccount | Which account for which goal | One screenshot chart | Liquid fund vs FD vs hybrid vs index: tax + risk |
| 12 Dec | carrule | Do NOT buy a car on EMI until… the 20/4/10 rule | Forbid-the-advice | Car loan rates, on-road price examples |
| 13 Dec | fdvsdebt | FD vs debt fund vs RBI bond after tax | Comparison | Current FD rates, debt fund taxation (slab), RBI FRSB rate |
| 14 Dec | inflation30 | Your ₹1 crore will feel like ₹30 lakh | Shock: prices 2006 vs 2026 | Petrol, gold, school fee, milk price history (sourced) |
| 15 Dec | creditscore | Credit score cheat sheet | Screenshot | CIBIL ranges, what helps/hurts, how long it stays |
| 16 Dec | goldguide | Gold buying guide: 22K vs 24K, HUID, making charges | Checklist | BIS HUID rule, GST, today's rate |
| 17 Dec | insdecode | "Pay ₹3,000, get ₹60 lakh": 5 questions before any policy | Quiz/decoder | Term vs accident vs ULIP vs endowment |
| 18 Dec | citysplit | Same ₹1 lakh salary: Chennai vs Bangalore vs Coimbatore | Comparison | Rent and cost-of-living sources |
| 19 Dec | weddingsip | ₹20 lakh wedding vs the same as a SIP | Story | Average wedding cost source, SIP illustration |
| 20 Dec | licvssip | Dad's LIC vs son's SIP | Generational story | Endowment IRR vs index SIP illustration |
| 21 Dec | bankfees | 5 bank charges you pay without knowing | Dense replay | SMS, ATM, min balance, card fees (bank schedules) |
| 22 Dec | quiz10l | ₹10 lakh now or ₹1 lakh a year for 15 years? | Quiz, answer at end | PV maths at 8% |
| 23 Dec | goldnifty | ₹1 lakh in 2016: gold vs Nifty vs FD | Race bar | Real prices 2016 vs today |
| 24 Dec | onecrore | Is ₹1 crore enough to retire? | Maths | Withdrawal rate, inflation (rule of thumb label) |
| 25 Dec | edu2040 | Your child's college fee in 2040 | Inflation shock | Education inflation 10–12% (sourced) |
| 26 Dec | taxfree5 | Top 5 tax-free investments in India, #1 last | Countdown | PPF, EPF/VPF, SSY, tax-free bonds, ₹1.25 L LTCG |
| 27 Dec | regime | Old vs new tax regime at ₹10/15/20 lakh | Comparison | FY 2026-27 slabs, deductions |
| 28 Dec | sip10k | What ₹10,000 a month becomes in 5–25 years | Empty list fills in | SIP maths, 12% illustration |
| 29 Dec | mistakes20s | 5 money mistakes in your 20s that cost lakhs | Countdown | Each mistake with a ₹ number |
| 30 Dec | upiscam | 6 UPI scams in 2026 and how to stay safe | Share-bait | NPCI/RBI/cybercrime.gov.in advisories, 1930 |
| 31 Dec | year2026 | 2026 in 60 seconds: Nifty, gold, rupee, rates | Year review | Real numbers 1 Jan vs 31 Dec (INDmoney + RBI) |
