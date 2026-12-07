import unittest

from checkout import receipt_total_cents


class CheckoutTests(unittest.TestCase):
    def test_standard_receipt_uses_the_delivery_fee(self):
        self.assertEqual(receipt_total_cents(2000, "standard"), 2450)

    def test_express_receipt_uses_the_delivery_fee(self):
        self.assertEqual(receipt_total_cents(2000, "express"), 3000)

    def test_rush_receipt_uses_the_rush_total(self):
        self.assertEqual(receipt_total_cents(2000, " express ", rush=True), 3200)
