# Data

| Folder | Holds | Committed? |
| --- | --- | --- |
| `raw/` | Original downloads, never edited | No |
| `interim/` | Cleaned and intermediate tables | No |
| `synthetic/` | Generated feeder / DT hierarchy (small CSVs) | Yes |
| `output/` | Final scored tables read by Power BI | No (regenerate with the pipeline) |

## Download the SGCC dataset

1. Go to https://github.com/henryRDlab/ElectricityTheftDetection/
2. Download the dataset file from the repo (it ships zipped) and unzip it.
3. Save the CSV as `data/raw/sgcc_data.csv`.

Shape: 42,372 customers × ~1,035 daily kWh columns, plus a `FLAG` column (1 = thief).
About 25% of values are missing; `clean.py` handles them.

## Output tables (contract with Power BI)

| File | Grain | Key columns |
| --- | --- | --- |
| `output/fact_meter_daily.parquet` | meter × day | meter_id, date, kwh |
| `output/fact_dt_energy_audit.parquet` | DT × month | dt_id, month, input_kwh, billed_kwh, loss_pct, rule_flag |
| `output/meter_risk_scores.parquet` | meter | meter_id, dt_id, feeder_id, theft_score, anomaly_score, est_kwh_lost, reason_1..3 |
| `output/dim_meter.csv`, `dim_dt.csv`, `dim_feeder.csv` | one row per entity | ids, names, location, tariff |
