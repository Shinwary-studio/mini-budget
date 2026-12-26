"""Small helpers to track a monthly budget."""


def total_spent(expenses):
    """Return the sum of all expense amounts."""
    total = 0
    for amount in expenses:
        total += amount
    return total


def remaining(budget, expenses):
    """Return the money left after all expenses."""
    return budget - total_spent(expenses)


def is_over_budget(budget, expenses):
    """Return True when expenses exceed the budget."""
    return total_spent(expenses) >= budget


def largest_expense(expenses):
    """Return the largest expense, or 0 when there are none."""
    if not expenses:
        return 0
    largest = expenses[0]
    for amount in expenses[1:]:
        if amount > largest:
            largest = amount
    return largest
