"""Controls for the reproduction guide and the order comparison tool."""
import unittest
from fractions import Fraction
from compare import matching_orders
from check import orders


class ComparisonTests(unittest.TestCase):
    def test_example_and_reversal(self):
        numbers = (33, 75, 110, 198, 275)
        result = matching_orders(numbers)
        self.assertEqual(result, matching_orders(numbers[::-1]))
        self.assertEqual(result, (59, [[(75,110,33,275,198), (110,33,75,198,275)]]))

    def test_neighbors_change_the_result(self):
        for end in (274, 276):
            self.assertEqual(matching_orders((33,75,110,198,end)), (60, []))

    def test_different_lengths(self):
        self.assertEqual(matching_orders((1,2,3)), (3, []))
        self.assertEqual(matching_orders((1,2,3,4)), (12, []))

    def test_whole_family_samples(self):
        for t in (4, Fraction(7,2), 7):
            first, second = orders(t)
            _, groups = matching_orders(map(str, first))
            self.assertTrue(any(first in g and second in g for g in groups))

    def test_invalid(self):
        for values in [(1,2), (0,1,2), (1,2,2), (-1,1,2), range(1,9)]:
            with self.assertRaises(ValueError):
                matching_orders(values)


if __name__ == "__main__":
    unittest.main()
