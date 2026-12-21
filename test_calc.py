import unittest

from calc import add


class AdditionTests(unittest.TestCase):
    def test_integers(self):
        self.assertEqual(add(17, 25), 42)

    def test_opposite_numbers(self):
        self.assertEqual(add(-9, 9), 0)

    def test_negative_sum(self):
        self.assertEqual(add(-7, 2), -5)

    def test_fractions(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)
