# DAX measures

```DAX
Input kWh = SUM ( fact_dt_energy_audit[input_kwh] )
Billed kWh = SUM ( fact_dt_energy_audit[billed_kwh] )
Lost kWh = [Input kWh] - [Billed kWh]
Loss % = 1 - DIVIDE ( [Billed kWh], [Input kWh] )
Avg Tariff = AVERAGE ( dim_meter[tariff_rs_kwh] )
Revenue at Risk (Rs) = [Lost kWh] * [Avg Tariff]
MU Lost = DIVIDE ( [Lost kWh], 1000000 )

Flagged DTs = CALCULATE ( DISTINCTCOUNT ( fact_dt_energy_audit[dt_id] ), fact_dt_energy_audit[rule_flag] = TRUE () )

Top K Meters = ROUNDUP ( DISTINCTCOUNT ( dim_meter[meter_id] ) * 0.05, 0 )

-- What-if (parameters: Inspections per Day, Hit Rate)
Projected Recovery per Month (Rs) =
    [Inspections per Day Value] * 30 * [Hit Rate Value]
        * AVERAGE ( meter_risk_scores[est_kwh_lost] ) * [Avg Tariff]
```

Precision@K is computed in Python (`train.py`) and loaded as a small metrics table for the model card visual.
