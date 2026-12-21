from unittest import TestCase
from mining import kmeans, silhouette, shares
from sources import TYPES


class MiningChecks(TestCase):
    def test_two_pairs(self):
        points = [(0,), (1,), (10,), (11,)]
        fit = kmeans(points, 2)
        self.assertEqual(fit.sizes, [2, 2])
        self.assertAlmostEqual(fit.inertia, 1)
        self.assertAlmostEqual(fit.score, 1 - (1/10.5 + 1/9.5)/2)
        self.assertEqual(fit, kmeans(points, 2))

    def test_singleton_scored_zero(self):
        self.assertAlmostEqual(silhouette([(0,), (0,), (2,)], (1, 1, 2)), 2/3)

    def test_scale_invariance(self):
        def district(n):
            return dict(dict.fromkeys(TYPES, n), Emergency_Calls=7*n)
        self.assertEqual(shares(district(1)), shares(district(900)))

    def test_too_few_unique_points(self):
        with self.assertRaises(ValueError):
            kmeans([(1,)] * 4, 2)
