"""Regression checks for V12 reference tables using only the standard library."""
import csv
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'research' / 'new'

def rows(name):
    with (DATA / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))

class Results(unittest.TestCase):
    def test_sampling(self):
        fields = rows('fields.csv')
        self.assertEqual(len(fields), 1920)
        for keys, size in [(('L','field'),48), (('L','field','K','degree'),384),
                           (('L','field','K','degree','step'),1920)]:
            self.assertEqual(len({tuple(row[k] for k in keys) for row in fields}), size)

    def test_cancellation(self):
        summary = rows('edges_summary.csv')
        observed = {}
        for row in summary:
            self.assertAlmostEqual(sum(float(row[k]) for k in ('pair','same','mismatch')),1)
            observed[float(row['beta']),int(row['degree'])] = 100*float(row['pair'])
        for key,expected in {(0,4):94.36,(0,8):36.47,(.75,4):59.61,(.75,8):24.30}.items():
            self.assertAlmostEqual(observed[key],expected,delta=.005)

    def test_decisions(self):
        groups = {r['group']: r for r in rows('sign.csv')}
        for name,expected in [('all',(20000,18055,8)),('near',(1046,183,8))]:
            row = groups[name]
            self.assertEqual(tuple(int(row[k]) for k in ('n','decisions','wrong')),expected)
            self.assertAlmostEqual(float(row['wrong_per_decision']),expected[2]/expected[1])
