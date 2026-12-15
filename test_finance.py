"""Calculation tests for the break-even finance engine.

Run locally with:
    python -m unittest test_finance.py
"""

import unittest

from finance import calculate_financials


class BreakEvenCalculationTests(unittest.TestCase):
    def test_default_bakery(self):
        result = calculate_financials(
            fixed_costs=240_000,
            selling_price=450,
            variable_cost=260,
            quantity=1_800,
        )
        self.assertEqual(result.contribution_margin, 190)
        self.assertAlmostEqual(result.break_even_quantity_exact, 1263.157894736842, places=9)
        self.assertEqual(result.break_even_quantity, 1264)
        self.assertEqual(result.total_revenue, 810_000)
        self.assertEqual(result.total_cost, 708_000)
        self.assertEqual(result.profit, 102_000)
        self.assertTrue(result.is_valid_break_even)

    def test_coffee_shop_preset(self):
        result = calculate_financials(
            fixed_costs=320_000,
            selling_price=650,
            variable_cost=380,
            quantity=1_600,
        )
        self.assertEqual(result.contribution_margin, 270)
        self.assertEqual(result.break_even_quantity, 1186)
        self.assertEqual(result.profit, 112_000)

    def test_price_equal_to_variable_cost_has_no_break_even(self):
        result = calculate_financials(
            fixed_costs=100_000,
            selling_price=300,
            variable_cost=300,
            quantity=500,
        )
        self.assertFalse(result.is_valid_break_even)
        self.assertIsNone(result.break_even_quantity)
        self.assertIsNone(result.break_even_revenue)

    def test_price_below_variable_cost_has_no_break_even(self):
        result = calculate_financials(
            fixed_costs=100_000,
            selling_price=250,
            variable_cost=300,
            quantity=500,
        )
        self.assertFalse(result.is_valid_break_even)
        self.assertLess(result.contribution_margin, 0)
        self.assertIsNone(result.break_even_quantity)

    def test_negative_inputs_are_rejected(self):
        valid = {
            "fixed_costs": 240_000,
            "selling_price": 450,
            "variable_cost": 260,
            "quantity": 1_800,
        }
        for field in valid:
            with self.subTest(field=field):
                values = {**valid, field: -1}
                with self.assertRaises(ValueError):
                    calculate_financials(**values)


if __name__ == "__main__":
    unittest.main()
