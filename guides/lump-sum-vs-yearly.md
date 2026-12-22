# ₹10 lakh today or ₹1 lakh a year for 15 years? The sheet

**Quiz:** Option A = ₹10 lakh today, all at once. Option B = ₹1 lakh a year for 15 years (₹15 lakh in total), paid at the end of each year.

The trick: money you get today can earn for longer. So compare both options at the **same rate**, at the **same date**.

| If your money earns | A: ₹10 lakh today, after 15 years | B: ₹1 lakh a year, after 15 years | Better |
|---|---|---|---|
| 4% a year (post office savings rate) | ₹18.0 lakh | ₹20.0 lakh | B |
| 5.6% a year (break-even) | about the same | about the same | tie |
| 7.1% a year (PPF rate) | ₹28.0 lakh | ₹25.3 lakh | A |
| 8% a year | ₹31.7 lakh | ₹27.2 lakh | A |

In today's money, at 8% the 15 yearly payments of ₹1 lakh are worth about **₹8.6 lakh** (less than ₹10 lakh).
If the first ₹1 lakh comes today (start of each year), the break-even rate is about 6.5% instead of 5.6%.

**Formulas (copy into a sheet)**
- A after n years: `=10*(1+r)^n` (₹ lakh)
- B after n years: `=1*((1+r)^n-1)/r` (₹ lakh; use `=FV(r,n,-1)` in Excel/Sheets)
- B in today's money: `=PV(r,n,-1)`
- Break-even rate: `=RATE(n,-1,10)` (15 years → about 5.6%)

**Before you choose**
- [ ] What rate can you really earn on the lump sum, after tax?
- [ ] Will you actually invest the ₹10 lakh, or spend it?
- [ ] Is the yearly payer reliable for all 15 years?
- [ ] Inflation: ₹1 lakh in year 15 buys much less than ₹1 lakh today.

Rates used: RBI Floating Rate Savings Bond 8.05% for Jul-Dec 2026 (NSC 7.7% + 0.35%; Angel One, 2 Jul 2026); PPF 7.1%, NSC 7.7%, post office savings 4% for Oct-Dec 2026 (Business Today, 30 Sep 2026). Calculations are ours. Returns are an illustration, not guaranteed.

Not financial advice. Education only. — @moneyincloud
