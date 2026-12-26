import json
# (name, symbol, ind_key, prev_close_18Dec, close_24Dec) from studio/weekmov/*.csv (INDmoney 1week candles, movers run 25 Dec, 4 sessions 21-24 Dec; 25 Dec Christmas holiday).
# 52w high + mcap from get_indian_stocks_details, price_updated 24 Dec 2026 ~16:00 IST, retrieved 26 Dec 09:56 IST (all 15 closes match the CSVs).
# Spot-check 1day candles: YESBANK 18.58 -> 18.47/18.32/18.47 -> 19.69 (Thu 24 Dec alone +6.61%, vol 490M); VOGL 26.68 -> 24.63 (Mon -7.68%) -> 23.71 -> 24.13 -> 23.52 (match).
# 15th/16th cheapest: Vedanta Power 31.22 vs Central Bank 31.87. Suzlon back in, Central Bank out vs 18 Dec list.
R=[("Vodafone Idea","IDEA","INDS03017",11.05,10.83,15.79,117335.51),
("JP Power","JPPOWER","INDS02953",11.69,10.92,24.5,7483.98),
("Reliance Power","RPOWER","INDS01338",15.93,15.28,38.7,6319.46),
("IRB Infra","IRB","INDS03137",16.13,15.63,23.95,18877.91),
("Yes Bank","YESBANK","INDS02937",18.58,19.69,25.78,61813.13),
("Vedanta Iron & Steel","VISL","INDS43035",22.23,20.72,44.78,8102.32),
("UCO Bank","UCOBANK","INDS02381",23.23,22.6,31.25,28339.4),
("Vedanta Oil & Gas","VOGL","INDS43040",26.68,23.52,47.6,9197.23),
("Trident","TRIDENT","INDS00196",26.01,24.46,30.94,12464.71),
("Indian Overseas Bank","IOB","INDS00229",29.35,27.79,38.02,53514.06),
("Bharat Coking Coal","BHARATCOAL","INDS40658",28.67,28.5,45.09,13272.45),
("Ola Electric","OLAELEC","INDS32068",29.98,28.56,49.05,14276.23),
("Tata Teleservices","TTML","INDS01930",30.58,29.48,53.14,5763.13),
("Suzlon Energy","SUZLON","INDS02952",33.46,31.0,60.45,42274.41),
("Vedanta Power","VEDPOWER","INDS43055",32.48,31.22,49.88,12208.23)]
out=[dict(name=n,symbol=s,ind_key=k,prev=p,close=c,week_pct=round((c/p-1)*100,2),hi52=h,mcap_cr=m,below_hi=round((c/h-1)*100,1)) for n,s,k,p,c,h,m in R]
out.sort(key=lambda d:-d['week_pct'])
for d in out: print(d['name'],d['close'],d['week_pct'],d['below_hi'],d['mcap_cr'])
json.dump(out,open('week.json','w'),indent=1)
