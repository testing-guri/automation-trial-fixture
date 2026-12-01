import time
import unittest

from calculations import average, clamp


class CalculationContracts(unittest.TestCase):
    def test_exact_upper_bound(self):
        self.assertEqual(clamp(12, 0, 10), 10)

    def test_empty_average(self):
        self.assertEqual(average([]), 0)

    def test_nonempty_average(self):
        # Keep the disposable repair active long enough to exercise live steering.
        time.sleep(40)
        self.assertEqual(average([2, 4]), 3)
