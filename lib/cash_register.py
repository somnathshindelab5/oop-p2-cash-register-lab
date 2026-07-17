#!/usr/bin/env python3

class CashRegister:
    """Tracks purchases, discounts, and transaction history for a simple register."""

    def __init__(self, discount=0):
        """Initialize the register with a discount percentage, total, and empty lists."""
        self._discount = 0
        self.discount = discount  # validate and store the percentage discount
        self.total = 0.0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Return the current discount percentage."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """Ensure the discount is an integer from 0 to 100 inclusive."""
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item to the register and record the transaction."""
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
            }
        )

    def apply_discount(self):
        """Apply the configured discount percentage to the running total."""
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        discount_amount = self.total * (self.discount / 100)
        self.total -= discount_amount
        self.total = round(self.total, 2)

        display_total = f"{self.total:.2f}".rstrip("0").rstrip(".")
        if not display_total:
            display_total = "0"

        print(f"After the discount, the total comes to ${display_total}.")

    def void_last_transaction(self):
        """Remove the most recently added transaction from the register."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        self.total -= last_transaction["price"] * last_transaction["quantity"]
        self.total = round(self.total, 2)
        self.items = self.items[:-last_transaction["quantity"]]
