# Day 1 — Data understanding

- Original data: 284,807 rows and 31 columns (30 source predictors plus target).
- Non-fraud: 284,315; fraud: 492 (0.1727%).
- Missing values: 0; infinite values: 0.
- Exact duplicate extra rows: 1,081; rows in repeated serving-predictor groups: 14,293.
- Same serving predictor groups with conflicting labels: 0.
- Source SHA-256: 76274b691b16a6c49d3f159c883398e03ccd6d1ee12d9d8ee38f4b4b98551a89.
- No rows removed, splits created, features fitted, models trained, or holdout evaluated.

Future cutoff and duplicate handling decisions are documented in [fraud_modeling_plan.json](fraud_modeling_plan.json). No target-feature correlations or period-specific fraud rates were emitted at this stage.
