# Power BI

- `LossLens.pbix` goes here (keep it under 50 MB; use import mode on `data/output/`).
- Data source: the parquet/CSV files in `data/output/`. Set the folder path as a parameter (`OutputFolder`) so anyone can refresh on their machine.
- Model: star schema from `sql/schema.sql` (dim_feeder → dim_dt → dim_meter → facts).

## Pages

1. Loss overview · 2. Loss heatmap · 3. Inspection list · 4. Meter drill-through · 5. What-if

## Story flow (bookmarks)

Overview → worst feeder → worst DT → inspection list → drill into one meter → what-if rupees recovered.
