# Core ETF Price Provenance

The BIL, IEF, LQD, and ACWI columns in `data/prices.csv` are copied unchanged from the retained Project 2 `prices.csv` input. Project 2 documented them as Yahoo Finance monthly adjusted-close prices downloaded October 22, 2026, covering October 2021 through September 2026.

| Ticker | Historical-price page | Retained basis | Period |
|---|---|---|---|
| BIL | <https://finance.yahoo.com/quote/BIL/history/> | Monthly adjusted close | 2021-10 through 2026-09 |
| IEF | <https://finance.yahoo.com/quote/IEF/history/> | Monthly adjusted close | 2021-10 through 2026-09 |
| LQD | <https://finance.yahoo.com/quote/LQD/history/> | Monthly adjusted close | 2021-10 through 2026-09 |
| ACWI | <https://finance.yahoo.com/quote/ACWI/history/> | Monthly adjusted close | 2021-10 through 2026-09 |

The Capstone checks that these four copied columns exactly match the retained Project 2 source before use. They are historical price inputs, not forecasts. The app rejects blank, nonnumeric, nonpositive, or row-misaligned prices rather than silently removing them.
