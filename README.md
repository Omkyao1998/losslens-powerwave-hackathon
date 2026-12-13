# LossLens

**AI-driven detection of power theft and AT&C losses at meter and feeder level.**

PowerWave Infrastructure Hackathon 2026 · Domain: **Power (Distribution)** · Hackathon dates: 23–24 Dec 2026

> "Rs 15 of every Rs 100 of power is lost. We tell a field officer which 50 meters to check tomorrow, and why."

---

## Table of contents

1. [Problem statement](#1-problem-statement)
2. [Business value](#2-business-value)
3. [Our solution](#3-our-solution)
4. [Architecture](#4-architecture)
5. [Data](#5-data)
6. [ML and analytics approach](#6-ml-and-analytics-approach)
7. [Power BI dashboard](#7-power-bi-dashboard)
8. [Repository structure](#8-repository-structure)
9. [Getting started](#9-getting-started)
10. [48-hour build plan](#10-48-hour-build-plan)
11. [Success criteria](#11-success-criteria)
12. [Risks and fallbacks](#12-risks-and-fallbacks)
13. [Team and roles](#13-team-and-roles)
14. [Sources](#14-sources)

---

## 1. Problem statement

Indian DISCOMs (power distribution companies) lose **15.04% of energy input** to Aggregate Technical and Commercial (AT&C) losses (FY 2024-25). A large share is **commercial loss**: meter tampering, direct hooking, bypassing and billing errors.

Today, inspection teams check meters **at random or on tip-offs**. Hit rates are low and theft continues for months. Smart meters under RDSS (Revamped Distribution Sector Scheme) now produce interval data, but most DISCOMs do not yet use it to find theft.

**The question we answer:** *Which meters and transformers should a field team inspect today, and why?*

## 2. Business value

| Lever | Impact |
| --- | --- |
| Loss reduction | Every 1 percentage point cut in AT&C loss saves a mid-size DISCOM (~20,000 MU input/year) about **200 MU**, worth roughly **Rs 1,200 crore** at Rs 6/unit *(assumption, to be checked against the target DISCOM's tariff)* |
| Inspection efficiency | Random inspection finds ~8 thieves per 100 checks. A ranked list targets **~40 per 100** (if the model hits target) |
| Field cost | Fewer wasted visits per confirmed case |
| Policy fit | Supports RDSS loss targets and gives a return on smart meter investment |

## 3. Our solution

LossLens ranks every meter and distribution transformer (DT) by theft risk, so a DISCOM sends inspection teams to the **top 5%** instead of checking at random.

It works in two layers:

1. **Rule-based energy audit (always on):** for each DT, input energy minus billed energy gives loss %. A DT above 10% loss is flagged.
2. **ML theft score (meter level):** a gradient boosting model scores each meter on consumption behaviour. An Isolation Forest gives a second opinion for unlabelled meters. SHAP turns each score into **3 plain-English reasons**, for example *"consumption fell 70% after March, neighbours stable"*.

The output is a **Power BI dashboard** with a loss heatmap, a ranked inspection list, a meter drill-through and a what-if page that converts inspections into rupees recovered.

## 4. Architecture

```mermaid
flowchart LR
    subgraph Sources
        A1[SGCC smart meter data<br/>daily kWh + theft label]
        A2[Synthetic feeder / DT<br/>hierarchy and energy audit]
        A3[(In production:<br/>DISCOM MDM, billing,<br/>inspection history)]
    end

    subgraph Pipeline [Python + DuckDB]
        B1[1. Ingest<br/>raw to staging]
        B2[2. Clean<br/>gaps, outliers]
        B3[3. Energy audit<br/>DT loss %]
        B4[4. Feature store<br/>per-meter features]
        B5[5. Model<br/>LightGBM + Isolation Forest]
        B6[6. Score + explain<br/>risk score, SHAP reasons, kWh lost]
    end

    subgraph Serve
        C1[Output tables<br/>CSV / Parquet]
        C2[Power BI dashboard<br/>5 pages]
    end

    A1 --> B1
    A2 --> B1
    A3 -. swap-in .-> B1
    B1 --> B2 --> B3 --> B4 --> B5 --> B6 --> C1 --> C2
    B3 -- rule-based fallback --> C1
```

**Pipeline stages**

| # | Stage | What it does | Code |
| --- | --- | --- | --- |
| 1 | Ingest | Load SGCC CSV and synthetic feeder/DT tables into a staging area (DuckDB) | `src/losslens/ingest.py` |
| 2 | Clean | Fill missing days (interpolation), flag long gaps, cap outliers | `src/losslens/clean.py` |
| 3 | Energy audit | DT input energy minus billed energy = loss %. First red flag | `src/losslens/energy_audit.py` |
| 4 | Feature store | Weekly/monthly stats, sudden drops, zero-reading streaks, ratio to DT neighbours, weekday/weekend pattern | `src/losslens/features.py` |
| 5 | Model | LightGBM theft classifier + Isolation Forest anomaly score | `src/losslens/train.py` |
| 6 | Score and explain | Meter id, DT, feeder, score, top 3 SHAP reasons, estimated lost kWh | `src/losslens/score.py`, `src/losslens/explain.py` |
| 7 | Serve | Power BI reads output tables (import mode) | `powerbi/` |

**Design principle:** if the model underperforms, the DT energy audit rule still feeds the risk table, so the demo **always ends with an inspection list**.

## 5. Data

| Dataset | What it gives | Link |
| --- | --- | --- |
| SGCC electricity theft dataset | 42,372 customers, daily kWh, Jan 2014 to Oct 2016, theft label (8.55% thieves), ~25% missing values | [GitHub: henryRDlab/ElectricityTheftDetection](https://github.com/henryRDlab/ElectricityTheftDetection/) · [paper](https://arxiv.org/pdf/2002.06219) |
| India AT&C loss figures | National AT&C loss 22.62% (FY 2013-14) to 15.04% (FY 2024-25), for the problem slide | [PIB, Ministry of Power](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2215761) |
| Synthetic feeder/DT hierarchy | SGCC customers mapped to ~40 DTs and 8 feeders; DT input = metered sum + technical loss + injected theft | Generated by `src/losslens/synth_hierarchy.py` |

**Honesty note for judges:** SGCC is Chinese data used as a stand-in. The pipeline is built so a DISCOM's MDM feed can be swapped in. See [`docs/data_dictionary.md`](docs/data_dictionary.md) for the mapping to Indian MDM/billing fields.

Raw data is **not committed** to this repo (size and licence). Download steps are in [`data/README.md`](data/README.md).

## 6. ML and analytics approach

| Item | Choice |
| --- | --- |
| Baseline | DT energy audit rule (loss > 10% flags the DT) + simple consumption-drop rule. This is the fallback |
| Main model | LightGBM (or XGBoost) on engineered features, class weights for the 8.5% imbalance |
| Validation | Split **by customer**, not by time, so the same meter is never in train and test |
| Optional upgrade | 1D CNN on the weekly consumption "image" (only if the main model is done by hour 20) |
| Metrics | PR-AUC, precision@top 5%, recall@top 5%. **Not accuracy**: 91.5% accuracy comes free by predicting "no theft" |
| Explainability | SHAP top 3 reasons per meter, written as plain text |

## 7. Power BI dashboard

| Page | Visuals | Question it answers |
| --- | --- | --- |
| 1. Loss overview | KPI cards (AT&C %, MU lost, Rs lost), monthly trend, feeder bar chart by loss % | Where are we losing money? |
| 2. Loss heatmap | Feeder × month matrix with conditional colour; map of DTs coloured by loss % | Which feeders and DTs are worst, and since when? |
| 3. Inspection list | Top 5% meters: score, DT, est. kWh lost, top reasons; slicers for feeder and score threshold | Which meters do we inspect today? |
| 4. Meter drill-through | Daily consumption vs DT neighbours' median; SHAP reason bars | Why is this meter flagged? |
| 5. What-if | Parameters for inspections/day and hit rate → projected Rs recovered/month | What is it worth? |

Key DAX measures (full list in [`powerbi/dax_measures.md`](powerbi/dax_measures.md)):

```DAX
Loss % = 1 - DIVIDE ( [Billed kWh], [Input kWh] )
Revenue at Risk = [Lost kWh] * [Avg Tariff]
```

## 8. Repository structure

```text
losslens-powerwave-hackathon/
├── README.md                  ← You are here. Problem, solution, architecture, plan
├── requirements.txt           ← Python dependencies
├── pyproject.toml             ← Package setup so `src/losslens` can be imported
├── .gitignore                 ← Keeps raw data, models and secrets out of Git
│
├── data/                      ← All data (only small samples and READMEs are committed)
│   ├── README.md              ← How to download SGCC and where each file goes
│   ├── raw/                   ← Original downloads, never edited (git-ignored)
│   ├── interim/               ← Cleaned, intermediate tables (git-ignored)
│   ├── synthetic/             ← Generated feeder / DT hierarchy and energy audit
│   └── output/                ← Final scored tables that Power BI reads
│
├── notebooks/                 ← Exploration and experiments (numbered in run order)
│   └── README.md              ← What each notebook covers
│
├── src/losslens/              ← Production pipeline code, one file per stage
│   ├── config.py              ← Paths, thresholds, model parameters in one place
│   ├── ingest.py              ← Stage 1: load raw data into DuckDB staging
│   ├── clean.py               ← Stage 2: missing values, outliers
│   ├── synth_hierarchy.py     ← Builds synthetic feeders, DTs and DT input energy
│   ├── energy_audit.py        ← Stage 3: DT loss % and rule-based flags
│   ├── features.py            ← Stage 4: per-meter feature table
│   ├── train.py               ← Stage 5: train and evaluate LightGBM + Isolation Forest
│   ├── score.py               ← Stage 6: score meters, estimate lost kWh
│   ├── explain.py             ← Stage 6: SHAP top 3 reasons as plain text
│   └── pipeline.py            ← Runs all stages end to end
│
├── sql/                       ← Table definitions and analysis queries
│   └── schema.sql             ← Star schema used by Power BI
│
├── powerbi/                   ← Dashboard files
│   ├── README.md              ← How to open, refresh and present the dashboard
│   └── dax_measures.md        ← All DAX measures with explanations
│
├── models/                    ← Saved model files (git-ignored, recreated by train.py)
│
├── docs/                      ← Everything that is not code
│   ├── problem_statement.md   ← Final submission text (as submitted)
│   ├── data_dictionary.md     ← Column definitions + SGCC to Indian MDM mapping
│   ├── model_card.md          ← Model purpose, metrics, limits, fairness notes
│   └── pitch/                 ← Deck, demo script, backup demo video link
│
└── tests/                     ← Basic checks on data and pipeline outputs
    └── test_pipeline.py
```

**Rules of thumb for the team**

- Notebooks are for exploring. Once something works, move it into `src/losslens/`.
- Never commit raw data, `.pbix` files over 50 MB, or any credentials.
- Power BI reads **only** from `data/output/`. If it is not there, it is not in the demo.

## 9. Getting started

```bash
# 1. Clone
git clone https://github.com/Omkyao1998/losslens-powerwave-hackathon.git
cd losslens-powerwave-hackathon

# 2. Create a virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .                 # makes the losslens package importable

# 3. Download the SGCC dataset into data/raw/ (see data/README.md)

# 4. Run the full pipeline
python -m losslens.pipeline

# 5. Open powerbi/LossLens.pbix and click Refresh
```

## 10. 48-hour build plan

| Hours | Data engineer | ML lead | Power BI lead (Omkar) | Pitch lead |
| --- | --- | --- | --- | --- |
| 0–6 | Load SGCC, clean, build feeder/DT synthetic tables | Explore data, baseline rules | Data model and theme, page 1 mock | Problem slide, AT&C facts |
| 6–18 | Feature tables | LightGBM v1, metrics | Pages 1–3 on real outputs | Storyboard, business value numbers |
| 18–30 | Scoring pipeline, output tables | Tune, SHAP reasons | Pages 4–5, drill-through | Demo script |
| 30–40 | Refresh test, data checks | Final model, freeze | Polish, bookmarks for demo flow | Deck draft |
| 40–48 | Backup video of demo | Model card (1 slide) | Final checks | Rehearse twice |

## 11. Success criteria

- [ ] PR-AUC above **0.5**
- [ ] Precision above **40%** in the top 5% of ranked meters (base theft rate 8.5%, so ~5× better than random)
- [ ] Power BI dashboard shows the loss heatmap by feeder and DT
- [ ] An inspection list a field officer can act on today, with reasons per meter
- [ ] End-to-end pipeline runs with one command

## 12. Risks and fallbacks

| Risk | Fallback |
| --- | --- |
| Judges question Chinese data | Say it is a stand-in; show the schema mapping to Indian MDM/billing fields |
| Model scores poorly | Lead with the DT energy audit rule plus anomaly score; still a working inspection list |
| Synthetic hierarchy looks fake | Keep it simple and labelled synthetic; inject theft where SGCC labels say theft |
| Too many features, no time | Stop at 15 features; CNN is optional |
| Live demo fails | Recorded backup video in `docs/pitch/` |

## 13. Team and roles

| Role | Name | Owns |
| --- | --- | --- |
| Power BI lead | Omkar Gokhale | Data model, dashboard, DAX, demo flow |
| Data engineer | TBD | Ingest, clean, synthetic hierarchy, output tables |
| ML lead | TBD | Features, model, SHAP, model card |
| Pitch lead | TBD | Deck, business value, demo script |

## 14. Sources

- [SGCC electricity theft dataset (GitHub)](https://github.com/henryRDlab/ElectricityTheftDetection/)
- [Zheng et al., electricity theft detection on SGCC data (arXiv)](https://arxiv.org/pdf/2002.06219)
- [PIB, Ministry of Power: AT&C loss figures](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2215761)
