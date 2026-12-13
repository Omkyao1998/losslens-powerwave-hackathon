-- LossLens star schema (DuckDB / SQL Server compatible). Power BI imports these tables.

CREATE TABLE dim_feeder (
    feeder_id     VARCHAR PRIMARY KEY,
    feeder_name   VARCHAR,
    substation    VARCHAR
);

CREATE TABLE dim_dt (
    dt_id         VARCHAR PRIMARY KEY,
    feeder_id     VARCHAR REFERENCES dim_feeder(feeder_id),
    capacity_kva  INTEGER,
    latitude      DOUBLE,
    longitude     DOUBLE
);

CREATE TABLE dim_meter (
    meter_id      VARCHAR PRIMARY KEY,
    dt_id         VARCHAR REFERENCES dim_dt(dt_id),
    category      VARCHAR,          -- domestic / commercial / industrial
    tariff_rs_kwh DOUBLE
);

CREATE TABLE fact_meter_daily (
    meter_id      VARCHAR REFERENCES dim_meter(meter_id),
    reading_date  DATE,
    kwh           DOUBLE,
    is_imputed    BOOLEAN
);

CREATE TABLE fact_dt_energy_audit (
    dt_id         VARCHAR REFERENCES dim_dt(dt_id),
    month         DATE,
    input_kwh     DOUBLE,
    billed_kwh    DOUBLE,
    loss_pct      DOUBLE,
    rule_flag     BOOLEAN
);

CREATE TABLE meter_risk_scores (
    meter_id      VARCHAR REFERENCES dim_meter(meter_id),
    theft_score   DOUBLE,           -- LightGBM probability
    anomaly_score DOUBLE,           -- Isolation Forest
    risk_rank     INTEGER,
    est_kwh_lost  DOUBLE,
    reason_1      VARCHAR,
    reason_2      VARCHAR,
    reason_3      VARCHAR,
    scored_at     TIMESTAMP
);
