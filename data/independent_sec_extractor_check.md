# Independent SEC Extractor Comparison

Executed December 9, 2026 against Apple Inc. (AAPL), CIK 0000320193, using the pre-existing annual-10-K extractor at `../project-2/edgar-buffett/scripts/edgar_financials.py` and a descriptive SEC User-Agent. This file records the separate extractor's relevant FY2026 output for comparison with `corporate.py`; it is not an estimate.

| Fiscal year end | Net income | Operating cash flow | Capital spending | Equity | Owner earnings |
|---|---:|---:|---:|---:|---:|
| 2026-09-26 | $132,175M | $145,097M | $9,041M | $112,093M | $136,056M |

The extractor used the following tags:

- Net income: `NetIncomeLoss`
- Operating cash flow: `NetCashProvidedByUsedInOperatingActivities`
- Capital spending: `PaymentsToAcquirePropertyPlantAndEquipment`
- Equity: `StockholdersEquity`

The Capstone snapshot and `corporate.py` reproduce these same values. Cash conversion is independently recomputable as 145,097 / 132,175 = 1.098x, and owner earnings as 145,097 - 9,041 = 136,056 (USD millions).

Primary source: <https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json>.
