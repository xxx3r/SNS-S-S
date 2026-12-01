#!/usr/bin/env python3
"""Check persisted SNS-MOIRE-001 receipts, not a physical model validation."""
import csv
import json
from pathlib import Path
p=Path(__file__).resolve().parent
a=json.loads((p/'summary.json').read_text())
b=json.loads((p/'convergence_384_summary.json').read_text())
r=list(csv.DictReader((p/'results.csv').open()))
assert len(r)==45, len(r)
assert {v['design'] for v in r}=={'gaussian','bessel24','untwisted6','moire13','moire28'}
assert {v['condition'] for v in r}=={'clear','center_block','offcenter_block'}
assert {v['pointing_offset_mm'] for v in r}=={'0.0','0.25','0.5'}
for v in r:
    assert abs(float(v['source_energy'])-1)<1e-10
    assert -1e-9 <= float(v['received_energy_fraction']) <= float(v['surviving_total_energy'])+1e-8
    assert 0<=float(v['ber_ook'])<=0.5
assert a['center_block_zero_offset']['gaussian']['fraction'] > a['center_block_zero_offset']['moire13']['fraction']
assert a['center_block_zero_offset']['moire13']['fraction'] > a['center_block_zero_offset']['untwisted6']['fraction']
max_change=0
for state in ['clean_zero_offset','center_block_zero_offset']:
    for key in a[state]:
        v=a[state][key]['fraction'];w=b[state][key]['fraction']
        max_change=max(max_change,abs(v-w)/v)
assert max_change<.005,max_change
print(f'PASS: 45 rows, conserved/received energy bounds, ranking, convergence max relative change = {100*max_change:.3f}%')
