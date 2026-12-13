# Model card: LossLens theft score

| Item | Detail |
| --- | --- |
| Purpose | Rank meters by theft risk to prioritise field inspections. Not a proof of theft. |
| Training data | SGCC smart meter dataset (Chinese, 2014-2016), stand-in for Indian MDM data |
| Model | LightGBM classifier + Isolation Forest anomaly score |
| Split | By customer, 80/20 |
| Metrics | PR-AUC: TBD · Precision@top 5%: TBD · Recall@top 5%: TBD |
| Limits | Different country, tariff and consumption patterns; synthetic hierarchy; must be retrained on local data |
| Human in the loop | Every flag is checked by a field inspection before any action against a consumer |
