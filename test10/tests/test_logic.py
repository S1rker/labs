import unittest

from logic import compute_bill


class TestLogic(unittest.TestCase):
    def test_compute_bill_basic(self):
        r = compute_bill('10', '10', '10', 10)
        # meal total 30, tax 3.00, tip 10% of 33 => 3.30, total 36.3
        self.assertAlmostEqual(r['meal_total'], 30.00)
        self.assertAlmostEqual(r['tax'], 3.00)
        self.assertAlmostEqual(r['tip'], 3.30)
        self.assertAlmostEqual(r['total'], 36.30)

    def test_invalid_input_raises(self):
        with self.assertRaises(ValueError):
            compute_bill('', '10', '5', 10)


if __name__ == '__main__':
    unittest.main()
import unittest

from logic import compute_bill


class TestLogic(unittest.TestCase):
    def test_compute_bill_basic(self):
        r = compute_bill('10', '10', '10', 10)
        # meal total 30, tax 3.00, tip 10% of 33 => 3.30, total 36.3
        self.assertAlmostEqual(r['meal_total'], 30.00)
        self.assertAlmostEqual(r['tax'], 3.00)
        self.assertAlmostEqual(r['tip'], 3.30)
        self.assertAlmostEqual(r['total'], 36.30)

    def test_invalid_input_raises(self):
        with self.assertRaises(ValueError):
            compute_bill('', '10', '5', 10)


if __name__ == '__main__':
    unittest.main()
