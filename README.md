# Financial Statement Analyzer
**Taha Chouk | Quantitative Finance Lab - Project 05**

A reusable Python financial-ratio engine comparing Ryanair and easyJet using five fiscal years of real financial statements and supplemental FY25-FY26 cash-flow and debt data.

![Actual airline financial ratios](results/financial_analysis.svg)

## Run

    py -3.12 -m pip install -r requirements.txt
    py -3.12 -m unittest -v
    py -3.12 run.py

On macOS/Linux replace py -3.12 with python3. Data is included, so the project runs offline.

## Data

Ten consolidated issuer-year observations for FY22-FY26 from both issuers' 2026 annual reports. Four richer observations for FY25-FY26 use the same annual reports and final results. The [data dictionary and primary sources](data/SOURCES.md) identify page references, reporting currencies and important accounting differences. The easyJet five-year summary is labelled unaudited; figures are reported, not invented. Currency amounts remain in millions of local reporting currency.

## Calculations

| Metric | Definition |
|---|---|
| Revenue growth | Change in annual revenue / prior-year revenue |
| Operating and net margins | Reported EBIT or net income / revenue |
| ROA, ROE | Net income / mean beginning and ending assets or equity |
| Asset turnover | Revenue / mean beginning and ending assets |
| Equity ratio | Equity / total assets |
| Liabilities to equity | (Assets - equity) / equity; not financial-debt leverage |
| EBITDA | Reported EBIT + depreciation and amortization |
| Gross leverage | Gross interest-bearing debt incl. leases / EBITDA |
| Net debt | Gross debt including leases less cash including eligible investments |
| Lease share | Lease liabilities / gross debt already including leases |
| CFO margin | Reported operating cash flow / revenue |
| Cash PPE intensity | Cash purchases of PPE / revenue |
| CFO less PPE | Partial post-PPE cash-flow proxy; not standardized FCF |

Missing data, absent opening balances and nonpositive denominators are left blank rather than zero-filled. Validation detects duplicate observations, changed reporting currency, nonconsecutive years, invalid amounts, impossible lease balances and unmatched supplementary rows.

## Selected calculated outcomes

| Metric | Ryanair FY25 | Ryanair FY26 | easyJet FY25 | easyJet FY26 |
|---|---:|---:|---:|---:|
| Revenue growth | 3.75% | 11.44% | 8.56% | 6.24% |
| EBIT margin | 11.17% | 15.27% | 6.89% | 0.62% |
| EBITDA margin | 19.88% | 24.11% | 14.24% | 8.30% |
| ROE (average equity) | 22.00% | 25.37% | 15.27% | 0.54% |
| Gross debt / EBITDA | 0.97x | 0.40x | 2.03x | 3.19x |
| Cash less incl.-lease debt (local m) | EUR 1,304.3 | EUR 2,085.5 | GBP 602 | GBP 268 |
| CFO less cash PPE (local m) | EUR 1,863.2 | EUR 1,802.5 | GBP 713 | GBP -131 |

Ryanair's FY26 reported margins expanded and gross leverage decreased, while easyJet experienced sharply weaker profitability and higher gross leverage despite revenue growth. Both had positive net cash by reported gross-cash definitions. The cash-flow proxy declined at both, turning negative for easyJet. This is a relative historical financial analysis, not a credit rating, forecast or buy/sell recommendation.

## Reproducible outputs

- data/financials.csv and data/detail.csv: reported inputs.
- results/ratios.csv: calculated ratios, full sample.
- results/financial_analysis.svg: Matplotlib figure.
- test_analyzer.py and test log: 13 passing data-integrity and arithmetic checks.

## Limitations

March versus September fiscal year ends are not equivalent reporting windows; each company's figures are denominated in its own currency. Gross-cash, operating cash-flow and leasing classification differences constrain comparability. CFO less cash PPE excludes other investing and financing commitments and should not be read as standardized free cash flow. Five annual observations do not support causal analysis. No independent audit or credit opinion is claimed.
