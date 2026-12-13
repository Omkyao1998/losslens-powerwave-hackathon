# Problem statement (submission text)

| Field | Text |
| --- | --- |
| Title | LossLens: AI-driven detection of power theft and AT&C losses at meter and feeder level |
| Domain | Power (Distribution) |
| Problem | Indian DISCOMs lose 15.04% of energy input to AT&C losses (FY 2024-25). A large share is commercial loss: meter tampering, direct hooking, bypassing and billing errors. Inspection teams check meters at random or on tip-offs, so hit rates are low and theft continues for months. Smart meters under RDSS now produce interval data, but most DISCOMs do not yet use it to find theft. |
| Business value | Every 1 percentage point cut in AT&C loss saves a mid-size DISCOM (about 20,000 MU input a year) roughly 200 MU, worth about Rs 1,200 crore at Rs 6 per unit (assumption). Targeted inspections raise hit rates, cut field cost, and support RDSS loss targets. |
| Data/access | Public: SGCC labelled smart meter dataset (42,372 customers, daily kWh, 2014 to 2016, 3,615 confirmed thieves). Synthetic feeder and DT energy audit data built to match. In production: the DISCOM's MDM, billing, feeder/DT energy audit and inspection history. |
| Success looks like | PR-AUC above 0.5 and precision above 40% in the top 5% of ranked meters (about 5x better than random). A Power BI dashboard shows the loss heatmap by feeder and DT and an inspection list a field officer can act on today. |
