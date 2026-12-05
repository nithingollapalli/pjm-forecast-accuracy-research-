# Phase 7: Illustrative submitted-gap sensitivity analysis (December 5, 2026)

## Question
If the January 2026 PJM adjustment is held as a reference baseline, how does the *hypothetical* future adjustment change when an assumed share of the numerical difference between unvetted September 2026 submitted requests and that baseline is added?

## Source and definitions
The comparison CSV transcribes Table 4 of the November 3, 2026 FERC filing: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261103-el27-11-000.pdf . Columns: January 2026 PJM published large-load adjustment, September 2026 submitted requests for consideration in the 2027 forecast, and target year. **The categories have not been conclusively reconciled for unit, coincidence/peak definition, or cumulative inclusion.** Therefore adding the difference is a *conditional arithmetic exercise*, not a scientifically validated load projection.

The November 24, 2026 PJM presentation reports **preliminary** adjustments (https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261124/20261124-item-04---pjm-preliminary-large-load-adjustments-2027-load-forecast.pdf). This model intentionally does not incorporate the preliminary values pending a separately verified extraction. The September requests are not the most recent vetting output.

## Mathematical scenario
For target year t and a user-specified hypothetical increment share p between 0 and 1:

`S(t,p) = A_2026(t) + p * [R_Sept(t) - A_2026(t)]`

`p` is not estimated from PJM's historical forecasting errors; it is not an empirically measured project realization rate, acceptance rate, confidence level, or probability. 0%, 25%, 50%, 75% and 100% indicate sensitivity endpoints only. The 100% endpoint is the *submitted* level, not PJM's acceptance estimate.

## Example, target year 2031
Baseline 41,477 MW; submitted 75,507 MW; difference 34,030 MW.

| Hypothetical fraction of gap | Scenario MW | GW |
|---:|---:|---:|
| 0% | 41,477 | 41.477 |
| 25% | 49,984.5 | 49.9845 |
| 50% | 58,492 | 58.492 |
| 75% | 66,999.5 | 66.9995 |
| 100% | 75,507 | 75.507 |

## What this can and cannot support
- **Can:** transparently demonstrate arithmetic sensitivity to proposed-versus-included numerical differences.
- **Cannot:** infer electricity demand that will actually materialize, reliability shortfalls, capacity procurement obligations, future load forecasts, or a statistically valid uncertainty band.
- **Cannot:** infer the effect of weather or individual data-center projects from the historical accuracy report.
- **Next research:** retrieve the November 24 preliminary PJM adjustments directly, reconcile definitions, and build validated baseline/alternatives from comparable series. Separate this from historical forecast-error analysis, which has only a small, overlapping set of outcomes.

## Reproduce
`python scenario_analysis.py` and `python -m unittest -v test_scenarios.py`. Outputs: `data/processed/illustrative_gap_scenarios.csv` and `figures/illustrative_gap_sensitivity.png`.
