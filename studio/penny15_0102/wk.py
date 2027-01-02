import json,csv
# 15 cheapest Nifty 500 stocks by Fri 1 Jan 2027 close, from studio/weekmov/*.csv (INDmoney 1week candles, movers run 1 Jan, 5 sessions 28 Dec-1 Jan, 24 Dec close -> 1 Jan close).
# 52w high + mcap from get_indian_stocks_details (details.json), price_updated 1 Jan 2027 ~16:00 IST, retrieved 2 Jan 09:55 IST; all 15 closes match the CSVs.
# Spot-check 1day candles: VOGL 23.52 (24 Dec) -> 23.15/23.61/23.00/23.55 -> 25.55 on Fri 1 Jan (+8.49% that day, vol 89.3M vs 8.8-15.7M Mon-Thu) (match).
#   IDEA 10.83 -> 10.74/10.54/9.97 (Wed 30 Dec -5.41%, vol 1.01B)/10.19 -> 10.03 (match).
# 16th cheapest: NMDC Steel 33.78. Vedanta Power rose +11.56% to 34.83 and dropped off the list; Central Bank back in.
D=json.load(open('details.json'))
R=[]
for f in ['large','mid','small']:
    for r in csv.DictReader(open(f'../weekmov/{f}.csv')):
        if float(r['close'])<50: R.append(r)
R=sorted(R,key=lambda r:float(r['close']))[:15]
NM={'IDEA':'Vodafone Idea','JPPOWER':'JP Power','RPOWER':'Reliance Power','IRB':'IRB Infra','YESBANK':'Yes Bank','VISL':'Vedanta Iron & Steel','UCOBANK':'UCO Bank','VOGL':'Vedanta Oil & Gas','TRIDENT':'Trident','IOB':'Indian Overseas Bank','BHARATCOAL':'Bharat Coking Coal','OLAELEC':'Ola Electric','TTML':'Tata Teleservices','SUZLON':'Suzlon Energy','CENTRALBK':'Central Bank'}
out=[]
for r in R:
    d=D[r['ind_key']]; b,s=d['entity_basic'],d['entity_stats']; c=float(r['close']); p=float(r['prev_week_close'])
    assert abs(s['live_price']-c)<0.006,(b['symbol'],c,s['live_price'])
    h=s['52week_high']
    out.append(dict(name=NM[b['symbol']],symbol=b['symbol'],ind_key=r['ind_key'],prev=p,close=c,week_pct=round((c/p-1)*100,2),hi52=h,mcap_cr=b['market_cap_in_currency'],below_hi=round((c/h-1)*100,1)))
out.sort(key=lambda d:-d['week_pct'])
for d in out: print(d['name'],d['prev'],d['close'],d['week_pct'],d['below_hi'],d['mcap_cr'])
json.dump(out,open('week.json','w'),indent=1)
