import json
# (name, symbol, ind_key, prev_close_27Nov, close_4Dec) from studio/weekmov/*.csv (INDmoney 1week candles, movers run 4 Dec, 5 sessions);
# 52w high + mcap from get_indian_stocks_details, price_updated 4 Dec 2026 ~16:00 IST, retrieved 5 Dec 09:54 IST.
# Spot-check 1day candles: OLAELEC 32.04->34.11 (Fri 4 Dec alone +18.27%, 28.84->34.11, after 4 down days), TTML 33.81->32.43 (match).
# 15th/16th cheapest: Suzlon 35.20 vs Vedanta Power 35.22 (2 paise).
R=[("Vodafone Idea","IDEA","INDS03017",11.55,11.94,15.79,129361.58),
("JP Power","JPPOWER","INDS02953",13.14,13.09,24.5,8971.18),
("IRB Infra","IRB","INDS03137",17.3,16.77,23.95,20254.81),
("Reliance Power","RPOWER","INDS01338",17.11,17.44,39.62,7212.78),
("Yes Bank","YESBANK","INDS02937",17.8,17.6,25.78,55249.14),
("Trident","TRIDENT","INDS00196",23.68,24.02,30.94,12240.49),
("UCO Bank","UCOBANK","INDS02381",24.26,24.23,31.25,30383.35),
("Vedanta Iron & Steel","VISL","INDS43035",24.29,24.4,44.78,9541.35),
("Vedanta Oil & Gas","VOGL","INDS43040",29.43,29.33,47.6,11469.17),
("Indian Overseas Bank","IOB","INDS00229",30.79,30.15,39.1,58058.62),
("Bharat Coking Coal","BHARATCOAL","INDS40658",31.12,30.39,45.09,14152.62),
("Tata Teleservices","TTML","INDS01930",33.81,32.43,54.78,6339.83),
("Central Bank","CENTRALBK","INDS01862",32.99,32.89,40.92,29770.06),
("Ola Electric","OLAELEC","INDS32068",32.04,34.11,49.05,17050.5),
("Suzlon","SUZLON","INDS02952",36.38,35.2,60.45,48001.91)]
out=[dict(name=n,symbol=s,ind_key=k,prev=p,close=c,week_pct=round((c/p-1)*100,2),hi52=h,mcap_cr=m,below_hi=round((c/h-1)*100,1)) for n,s,k,p,c,h,m in R]
out.sort(key=lambda d:-d['week_pct'])
for d in out: print(d['name'],d['close'],d['week_pct'],d['below_hi'],d['mcap_cr'])
json.dump(out,open('week.json','w'),indent=1)
