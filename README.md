# mini-budget

Small Python helpers to track a monthly budget.

## Functions

- `total_spent(expenses)` – sum of all expenses.
- `remaining(budget, expenses)` – money left after expenses.
- `is_over_budget(budget, expenses)` – `True` when expenses exceed the budget.
- `largest_expense(expenses)` – largest expense, or `0` when the list is empty.

## Run the tests

```bash
python -m unittest discover -s tests -t . -v
```
