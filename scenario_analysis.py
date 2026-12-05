#!/usr/bin/env python3
"""Illustrative sensitivity analysis, NOT a prediction interval or PJM forecast.

The September 2026 submissions are unvetted and may differ in measurement
or cumulative definitions from the January 2026 published adjustments.
Source: 2026-11-03 FERC filing Table 4, as transcribed in source CSV.
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / 'data' / 'raw' / '2025_2026_2027_requests_comparison.csv'
OUT = ROOT / 'data' / 'processed'
OUT.mkdir(parents=True, exist_ok=True)
FRACTIONS = (0.0, 0.25, 0.5, 0.75, 1.0)

def load_inputs(path=INPUT):
    with Path(path).open(newline='', encoding='utf-8-sig') as f:
        records=list(csv.DictReader(f))
    if not records:
        raise ValueError('No inputs')
    rows=[]
    for record in records:
        year=int(record['Target year'])
        baseline=float(record['2026 forecast B9 MW'])
        requested=float(record['September 2026 requested MW (unvetted)'])
        if baseline <= 0 or requested < baseline:
            raise ValueError(f'Unexpected values: {year}: {baseline}, {requested}')
        rows.append((year,baseline,requested))
    if len({r[0] for r in rows}) != len(rows):
        raise ValueError('Repeated target years')
    return sorted(rows)

def calculate(rows, fractions=FRACTIONS):
    result=[]
    for year,baseline,requested in rows:
        gap=requested-baseline
        for fraction in fractions:
            if not 0<=fraction<=1:
                raise ValueError('fraction must be within [0,1]')
            # Deliberate conditional assumption, NOT observed realization rate.
            hypothetical=baseline+fraction*gap
            result.append(dict(target_year=year,existing_2026_adjustment_mw=round(baseline,3),
                submitted_requests_mw=round(requested,3),unvetted_difference_mw=round(gap,3),
                hypothetical_increment_fraction=fraction,scenario_mw=round(hypothetical,3),
                increment_vs_baseline_mw=round(hypothetical-baseline,3)))
    return result

def export(rows, destination=OUT/'illustrative_gap_scenarios.csv'):
    with Path(destination).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)

if __name__=='__main__':
    rows=calculate(load_inputs())
    export(rows)
    print('Source years:',len({r['target_year'] for r in rows}),'scenario rows:',len(rows))
    for r in rows:
        if r['target_year']==2031:
            print('2031',f"{r['hypothetical_increment_fraction']:.0%}",r['scenario_mw'])
    try:
        import matplotlib.pyplot as plt
        (ROOT/'figures').mkdir(exist_ok=True)
        fig,ax=plt.subplots(figsize=(9,5))
        for fraction in FRACTIONS:
            selection=[r for r in rows if r['hypothetical_increment_fraction']==fraction]
            ax.plot([r['target_year'] for r in selection],[r['scenario_mw']/1000 for r in selection],
                    marker='o',label=f'{fraction:.0%} of submitted gap')
        ax.set(xlabel='Target year',ylabel='Hypothetical large-load adjustment (GW)',
            title='Illustrative scenarios: 2026 adjustment + share of unvetted difference')
        ax.legend(fontsize=8)
        ax.grid(alpha=.2)
        fig.text(.04,.01,'Not PJM projections or calibrated uncertainty intervals. Comparison assumes definitions are compatible.',fontsize=8)
        fig.tight_layout(rect=(0,.04,1,1))
        fig.savefig(ROOT/'figures'/'illustrative_gap_sensitivity.png',dpi=180)
        plt.close(fig)
    except ImportError:
        print('matplotlib not installed; CSV still created')
