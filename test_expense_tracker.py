import unittest
from expense_tracker import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):  # provide testing method
    def test_initial_budget(self):
        tracker = ExpenseTracker()
        self.assertEqual(tracker.budget, 0)


if __name__ == "__main__":
    unittest.main()
