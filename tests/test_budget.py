import unittest

from budget import is_over_budget, largest_expense, remaining, total_spent


class TestTotalSpent(unittest.TestCase):
    def test_sums_all_expenses(self):
        self.assertEqual(total_spent([10, 25.5, 4.5]), 40)

    def test_empty_list_is_zero(self):
        self.assertEqual(total_spent([]), 0)


class TestRemaining(unittest.TestCase):
    def test_returns_money_left(self):
        self.assertEqual(remaining(100, [30, 20]), 50)


class TestIsOverBudget(unittest.TestCase):
    def test_false_when_below_budget(self):
        self.assertFalse(is_over_budget(100, [20, 30]))

    def test_false_when_spent_equals_budget(self):
        # Spending exactly the budget is not over budget.
        self.assertFalse(is_over_budget(100, [40, 60]))

    def test_true_when_above_budget(self):
        self.assertTrue(is_over_budget(100, [101]))


class TestLargestExpense(unittest.TestCase):
    def test_returns_largest(self):
        self.assertEqual(largest_expense([3, 9, 4]), 9)

    def test_empty_list_is_zero(self):
        self.assertEqual(largest_expense([]), 0)


if __name__ == "__main__":
    unittest.main()
