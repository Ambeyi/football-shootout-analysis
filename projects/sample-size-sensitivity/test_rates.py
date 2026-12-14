import unittest
from io import StringIO
from rates import estimate, read_teams, compare
from run import summarise


class Rates(unittest.TestCase):
    def test_kenya(self):
        self.assertAlmostEqual(estimate(10, 15, 10), .6)

    def test_raw(self):
        self.assertEqual(estimate(1, 4, 0), .25)

    def test_symmetry(self):
        self.assertAlmostEqual(estimate(2, 9, 2) + estimate(7, 9, 2), 1)

    def test_sample_size(self):
        self.assertLess(estimate(1, 1, 10), estimate(10, 10, 10))

    def test_bad_counts(self):
        for args in [(0, 0, 2), (3, 2, 2), (1, 2, -1)]:
            with self.assertRaises(ValueError):
                estimate(*args)

    def test_input(self):
        for body in ['', 'X,3,1,1', 'X,2,1,1\nX,2,1,1']:
            with self.assertRaises(ValueError):
                read_teams(StringIO('team,appearances,wins,losses\n'+body))

    def test_group_boundary(self):
        row = summarise(list(compare({'A': (5, 5), 'B': (3, 6)}, [10])))[0]
        self.assertEqual(row['small_teams'], 1)
        self.assertAlmostEqual(row['small_shift_pp'], 100/3)
        self.assertEqual(row['larger_shift_pp'], 0)
