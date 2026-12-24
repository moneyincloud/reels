# Is ₹1 crore enough to retire? The sheet

## What ₹1 crore pays you a month

| Withdrawal rate (first year) | Per year | Per month |
|---|---|---|
| 4% (the "4% rule") | ₹4 lakh | ₹33,333 |
| 3.5% | ₹3.5 lakh | ₹29,167 |
| 3% (safer for India, some planners say) | ₹3 lakh | ₹25,000 |

Before tax. Rule of thumb, not a guarantee.

## Same lifestyle, 6% inflation

| Spend today (a month) | In 10 years | In 20 years |
|---|---|---|
| ₹30,000 | ₹53,725 | ₹96,214 |
| ₹33,333 | ₹59,695 | ₹1,06,905 |
| ₹50,000 | ₹89,542 | ₹1,60,357 |
| ₹1,00,000 | ₹1,79,085 | ₹3,20,714 |

## How much you need (corpus) for your monthly spend

| Spend a month | At 4% (25x a year's spend) | At 3% (33x) |
|---|---|---|
| ₹30,000 | ₹90 lakh | ₹1.2 crore |
| ₹50,000 | ₹1.5 crore | ₹2 crore |
| ₹75,000 | ₹2.25 crore | ₹3 crore |
| ₹1,00,000 | ₹3 crore | ₹4 crore |

This is the spend in the year you stop working. If retirement is years away, first grow today's spend with
inflation (Google Sheets: `=B1*(1.06)^B2`, B1 = monthly spend today, B2 = years to go).

## Do it for your own numbers

1. Monthly spend in retirement (leave out EMIs that will be over; add rent if you don't own a home).
2. Corpus at 4% = monthly spend × 12 × 25. At 3% = monthly spend × 12 × 33.3.
   In Google Sheets: `=B1*12/0.03`
3. Subtract what a pension, rent or other income will cover.

## Read this before you trust the number

- The 4% rule comes from William Bengen's 1994 study (Journal of Financial Planning): US stocks and bonds from 1926,
  30-year retirements, the first-year withdrawal raised with inflation every year. Taxes and fees were not included.
- India is not the US. Outlook Money (31 Jul 2026) notes India's CPI has averaged about 6–7% over two decades and
  argues a safer Indian withdrawal rate is closer to 2.5–3% (33x–40x a year's expenses).
- RBI's inflation target is 4% within a 2–6% band, kept until March 2031 (Business Today, 25 Mar 2026).
  Healthcare and school costs often rise faster than headline inflation.
- Retiring early means more years to fund, so use the lower rate.

Illustration, not guaranteed.

Sources: Bengen (1994) via Wikipedia "4% rule"; Outlook Money, "The 25X rule: why it might fail you in India"
(31 Jul 2026); Business Today, "Govt retains inflation target at 4% with 2-6% band for next five years" (25 Mar 2026).
Calculations: @moneyincloud.

Not financial advice. Education only. — @moneyincloud
