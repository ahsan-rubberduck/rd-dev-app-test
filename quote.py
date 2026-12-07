"""A small delivery quote calculator for the RubberDuck GitHub App demo."""

import unittest

STANDARD_FEE_CENTS = 450
EXPRESS_FEE_CENTS = 1000
RUSH_PROCESSING_CENTS = 200


def normalize_shipping_method(method: str) -> str:
    """Accept method names irrespective of case or extra whitespace."""
    return method.strip().lower()


def delivery_fee_cents(method: str) -> int:
    method = normalize_shipping_method(method)
    if method == "standard":
        return STANDARD_FEE_CENTS
    if method == "express":
        return EXPRESS_FEE_CENTS
    raise ValueError(f"Unknown shipping method: {method}")


def order_total_cents(subtotal_cents: int, method: str) -> int:
    if subtotal_cents < 0:
        raise ValueError("The subtotal cannot be negative")
    return subtotal_cents + delivery_fee_cents(method)


def rush_total_cents(subtotal_cents: int) -> int:
    return order_total_cents(subtotal_cents, "express") + RUSH_PROCESSING_CENTS


class QuoteTests(unittest.TestCase):
    def test_standard_quote(self):
        self.assertEqual(order_total_cents(2000, " STANDARD "), 2450)

    def test_express_quote(self):
        self.assertEqual(order_total_cents(2000, "express"), 3000)

    def test_rush_quote(self):
        self.assertEqual(rush_total_cents(2000), 3200)

    def test_rejects_unknown_shipping_method(self):
        with self.assertRaisesRegex(ValueError, "Unknown shipping method"):
            delivery_fee_cents("overnight")

    def test_rejects_negative_subtotal(self):
        with self.assertRaisesRegex(ValueError, "subtotal cannot be negative"):
            order_total_cents(-1, "standard")
