"""Reconcile exports to the source using exact rational weights."""
import csv
import sys
from fractions import Fraction
from math import isclose
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parent / 'results'


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


source = read(sys.argv[1])
expected = {}
for row in source:
    n, w = int(row['appearances']), int(row['wins'])
    for s in (0, 2, 10, 20):
        weight = Fraction(n, n+s)
        rate = weight * Fraction(w, n) + (1-weight) / 2
        expected[row['team'].strip(), s] = (n, rate, 100*(rate-Fraction(w, n)))
detail = read(root/'estimates.csv')
assert len(detail) == len(expected) == 4*len(source)
assert {(r['team'], int(r['strength'])) for r in detail} == set(expected)
for row in detail:
    n, rate, shift = expected[row['team'], int(row['strength'])]
    assert isclose(float(row['adjusted']), rate, abs_tol=1e-12, rel_tol=0)
    assert isclose(float(row['shift_pp']), shift, abs_tol=1e-12, rel_tol=0)
summary = read(root/'sensitivity.csv')
assert [int(r['strength']) for r in summary] == [0, 2, 10, 20]
for row in summary:
    for key, group in [('small_shift_pp', True), ('larger_shift_pp', False), ('mean_absolute_shift_pp', None)]:
        values = [abs(d) for (_, s), (n, _, d) in expected.items()
                  if s == int(row['strength']) and (group is None or (n <= 5) == group)]
        if values:
            assert isclose(float(row[key]), mean(values), abs_tol=1e-12, rel_tol=0)
        else:
            assert row[key] == ''
print(f'Checked {len(detail)} estimates and {len(summary)} summaries')
