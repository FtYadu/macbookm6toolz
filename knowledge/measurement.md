# Campaign measurement and attribution checks

Match the [example](../examples/ads.csv) exactly for the six required field names. Use UTF-8 CSV, plain nonnegative numbers, one currency and one attribution definition per file. Additional columns are ignored. Remove summary rows. Convert micros to currency units and keep purchase value separate from all-conversion value. Put refunds or adjustments in a separate reconciliation if they would make an input negative.

| Indicator | Formula from summed rows | First check when it changes |
| --- | --- | --- |
| CTR % | 100 × clicks / impressions | Placement mix and creative |
| CPC | spend / clicks | Auction cost and CTR |
| Purchase rate % | 100 × purchases / clicks | Landing experience, stock and tracking |
| CPA | spend / purchases | Traffic cost and purchase rate |
| ROAS | revenue / spend | Order value, returns and attribution |

The tool aggregates identical campaign names. Use a unique channel and campaign ID in the campaign column if labels overlap. A zero denominator produces JSON null. Ratios are rounded to four decimals. Compare absolute differences when a baseline is zero.

Example from the fixture: 850 attributed revenue divided by 150 spend gives 5.6667× ROAS. That is neither profit nor incremental lift. Count store orders once. A reporting gap can reflect attribution delay, time zone, tracking failure or duplicated events. Check those before changing spend.
