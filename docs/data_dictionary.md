# Data dictionary

## SGCC to Indian MDM / billing mapping

| SGCC field | Meaning | Indian DISCOM equivalent |
| --- | --- | --- |
| CONS_NO | Customer number | Consumer / account number (billing) |
| Date columns (daily kWh) | Daily consumption | MDM daily / 15-min interval kWh (aggregate to day) |
| FLAG | 1 = confirmed theft | Inspection outcome (vigilance / enforcement records) |
| (not in SGCC) | Transformer link | DT code from GIS / consumer indexing |
| (not in SGCC) | Feeder link | Feeder code (11 kV) from GIS / energy audit |

## Output columns

See `sql/schema.sql` for every table and column.
