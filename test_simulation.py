import unittest
from decimal import Decimal
from simulation import compare

D = Decimal

class CompareTests(unittest.TestCase):
    def test_example(self):
        r = compare("10000", "8000", "5000", "0.15")
        self.assertEqual(r["loss"], D("2000"))
        self.assertEqual(r["tax_before"], D("750"))
        self.assertEqual(r["tax_after"], D("450"))
        self.assertEqual(r["current_tax_difference"], D("300"))

    def test_offset_is_capped_at_gain(self):
        r = compare("10000", "8000", "500", "0.15")
        self.assertEqual(r["offset"], D("500"))
        self.assertEqual(r["loss_not_modeled"], D("1500"))
        self.assertEqual(r["tax_after"], D("0"))

    def test_no_loss_assumes_no_sale(self):
        r = compare("10000", "11000", "5000", "0.15")
        self.assertEqual(r["loss"], D("0"))
        self.assertEqual(r["current_tax_difference"], D("0"))

    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            compare("10000", "8000", "5000", "1.5")

if __name__ == "__main__":
    unittest.main()
