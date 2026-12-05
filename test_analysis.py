"""Basic output consistency checks; run after `python analyze.py`."""
from pathlib import Path
import csv, math
root=Path(__file__).resolve().parent
out=root/'data/processed'
def read(name):
    with (out/name).open(newline='') as f:return list(csv.DictReader(f))
matched=read('matched_forecasts_actuals.csv')
latest=read('latest_vintage_by_outcome.csv')
metrics=read('latest_vintage_error_metrics.csv')
assert len(matched)==31, 'Source workbook or parsing changed: inspect matching before publishing'
assert len({(r['sheet'],r['target_year'],r['forecast_vintage']) for r in matched})==len(matched)
assert len(latest)==12
assert len({(r['sheet'],r['target_year']) for r in latest})==len(latest)
assert sum(r['sheet']=='RTO' for r in latest)==3
assert len([r for r in latest if r['sheet']!='RTO'])==9
assert len(read('paired_vintage_comparisons.csv'))==7
for r in latest:
    f,a,e=map(float,(r['forecast_mw'],r['actual_mw'],r['error_mw']))
    assert math.isclose(a-f,e,abs_tol=.00001)
by_group={r['group']:r for r in metrics}
assert int(by_group['RTO_ONLY']['n'])==3
assert int(by_group['PARENT_ZONES_POOLED']['n'])==9
assert (root/'figures/latest_zone_forecast_errors_mw.png').exists()
print('All consistency checks passed.')
