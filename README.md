# PJM Large-Load Forecast Accuracy — Reproducible Analysis

Independent, descriptive research using PJM's publicly released **2026 Load Forecast Accuracy Report** workbook. This project does **not** analyze total system peak demand, and the annual large-load adjustment series is **not data-center-only**.

## Reproduce

```bash
python -m pip install -r requirements.txt
python analyze.py
```

Source workbook: `data/raw/2026-accuracy-report.xlsx` (PJM). Outputs written under `data/processed/` and `figures/`. The script checks for overlapping forecast keys and reports the number of processed sheets and matched observations.

## Key analysis choices

- A forecast is matched to the observed July peak for the same worksheet and **target year**.
- Forecast error in MW = **actual − forecast**, positive if actual exceeds forecast.
- **Bias** = mean signed error; **MAE** = mean absolute error; **RMSE** = square root of mean squared error, all in MW.
- Conventional **MAPE** uses actual as the denominator. Rows with actual or forecast ≤ 0 are excluded from matching.
- For the primary error summaries we use the **latest available forecast vintage per zone–target-year**. This prevents counting the same observed outcome multiple times merely because several earlier vintages forecast it.
- Parent zones and the regional **RTO** aggregate are analyzed separately, and utility subdivision sheets are excluded from the parent-zone summaries to prevent geographic overlap.
- The pooled parent-zone statistics are *descriptive*: different zones vary substantially in their size, and missing outcomes are not random. Absolute MW errors are not size-normalized.
- Exploratory lead-time summaries reuse some observed outcomes across forecast vintages; do not treat them as statistically independent samples or validated prediction intervals.
- Data are sparse and cannot by themselves identify project delays, cancellations, or causes of forecast error.

## Files

- `data/processed/matched_forecasts_actuals.csv`: all matched forecasts and reported actuals
- `data/processed/paired_vintage_comparisons.csv`: repeated vintage comparisons for parent zones and RTO
- `data/processed/latest_vintage_by_outcome.csv`: one forecast per observed zone–year, separated by scope
- `data/processed/latest_vintage_error_metrics.csv`: bias, MAE, RMSE, MAPE by scope/zone
- `data/processed/lead_time_exploratory_metrics.csv`: descriptive statistics by lead time; repeated outcomes exist
- `figures/rto_2025_vintage_ape.png`: older illustrative RTO accuracy chart
- `figures/latest_zone_forecast_errors_mw.png`: latest vintage errors by zone and target year

## Primary source

PJM, *2026 Load Forecast Accuracy Report*, and supporting workbook: https://www.pjm.com/-/media/DotCom/planning/res-adeq/load-forecast/2026-load-forecast-accuracy-report.pdf

The comparisons are research aids, not official PJM error statistics, forecasts, or engineering resource-adequacy recommendations.

### Quick output checks

```bash
python test_analysis.py
```

These checks confirm internal numerical consistency and expected source-workbook record counts. They do **not** validate the source publisher's methodology or establish statistical representativeness.

## Conditional scenario sensitivity (new research module)

Run `python scenario_analysis.py` to explore hypothetical fractions of the **numerical difference** between the January 2026 adjustment and unvetted September 2026 requests. The definition-comparability check remains unresolved; these are **not** predictions, confidence intervals, or PJM-endorsed estimates. See `docs/illustrative_scenario_methodology.md`. Test with `python -m unittest -v test_scenarios.py`. The November 24 PJM preliminary data is newer than September requests and is not yet integrated.
