import json
# (name, symbol, ind_key, prev_close_11Dec, close_18Dec) from studio/weekmov/*.csv (INDmoney 1week candles, movers run 18 Dec, 5 sessions 14-18 Dec);
# 52w high + mcap from get_indian_stocks_details, price_updated 18 Dec 2026 ~16:00 IST, retrieved 19 Dec 09:55 IST (all 15 closes match).
# Spot-check 1day candles: YESBANK 18.06->18.58 (Mon-Thu drifted to 17.73, Fri 18 Dec alone +4.79%, vol 263M), OLAELEC 33.38->29.98 (match).
# 15th/16th cheapest: Central Bank 33.38 vs Suzlon 33.46 (8 paise). Vedanta Power new in, Suzlon out vs 4 Dec list.
R=[("Vodafone Idea","IDEA","INDS03017",11.73,11.05,15.79,119719.05),
("JP Power","JPPOWER","INDS02953",12.52,11.69,24.5,8011.69),
("Reliance Power","RPOWER","INDS01338",16.46,15.93,39.39,6588.28),
("IRB Infra","IRB","INDS03137",16.06,16.13,23.95,19481.81),
("Yes Bank","YESBANK","INDS02937",18.06,18.58,25.78,58327.32),
("Vedanta Iron & Steel","VISL","INDS43035",23.21,22.23,44.78,8692.79),
("UCO Bank","UCOBANK","INDS02381",24.37,23.23,31.25,29129.4),
("Trident","TRIDENT","INDS00196",26.71,26.01,30.94,13254.58),
("Vedanta Oil & Gas","VOGL","INDS43040",28.93,26.68,47.6,10432.92),
("Bharat Coking Coal","BHARATCOAL","INDS40658",29.88,28.67,45.09,13351.62),
("Indian Overseas Bank","IOB","INDS00229",31.12,29.35,38.02,56518.09),
("Ola Electric","OLAELEC","INDS32068",33.38,29.98,49.05,14986.05),
("Tata Teleservices","TTML","INDS01930",32.18,30.58,54.7,5978.17),
("Vedanta Power","VEDPOWER","INDS43055",34.2,32.48,49.88,12700.94),
("Central Bank","CENTRALBK","INDS01862",35.6,33.38,40.92,30213.58)]
out=[dict(name=n,symbol=s,ind_key=k,prev=p,close=c,week_pct=round((c/p-1)*100,2),hi52=h,mcap_cr=m,below_hi=round((c/h-1)*100,1)) for n,s,k,p,c,h,m in R]
out.sort(key=lambda d:-d['week_pct'])
for d in out: print(d['name'],d['close'],d['week_pct'],d['below_hi'],d['mcap_cr'])
json.dump(out,open('week.json','w'),indent=1)
