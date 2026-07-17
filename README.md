# Cash Register Lab

This project models a simple cash register in Python. It supports adding items, tracking the running total, applying percentage discounts, and voiding the most recent transaction.

## Features

- Create a cash register with an optional discount percentage.
- Add items with an optional quantity.
- Keep a running total and a list of purchased items.
- Record previous transactions for undoing the last purchase.
- Apply discounts to the current total.
- Void the most recent transaction and update the total accordingly.

## Example

```python
from cash_register import CashRegister

register = CashRegister(20)
register.add_item("macbook air", 1000)
register.apply_discount()
```

## Screenshot

![Cash register demo](docs/images/cash-register-demo.svg)

## Running the Tests

Run the test suite with:

```bash
pipenv run pytest -q
```
