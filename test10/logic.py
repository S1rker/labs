from typing import Dict

from gui import *


# Application-wide tax constant (10% tax on the meal subtotal).
TAX_RATE = 0.10

#convert a text input into a validated float amount.
def parse_amount(value: str) -> float:
    if value is None:
        # Missing entirely (e.g., widget returned None) is considered
        # an invalid/missing input for our purposes.
        raise ValueError("Missing input")
    s = str(value).strip()
    if s == "":
        # Empty string after stripping whitespace.
        raise ValueError("Missing input")
    try:
        val = float(s)
    except Exception:
        # Any conversion problem -> provide a clear error for the user.
        raise ValueError(f"Invalid numeric value: {value}")
    if val < 0:
        # Negative values do not make sense for amounts in this app.
        raise ValueError("Amount cannot be negative")
    return val


# Purpose: format a float as a currency string with two decimals and
def fmt_currency(value: float) -> str:
    return f"${value:,.2f}"



def compute_bill(food_str: str, drink_str: str, dessert_str: str, tip_percent) -> Dict[str, object]:
    try:
        # Convert the tip percentage into a fraction (e.g., 10 -> 0.10).
        pct = float(tip_percent) / 100.0
    except Exception:
        # Normalized error message consumers/UI code can show.
        raise ValueError("Invalid tip percentage")

    # Parse and validate each amount using the helper above. Any
    # ValueError bubbles up to callers so UI code can present it.
    food = parse_amount(food_str)
    drink = parse_amount(drink_str)
    dessert = parse_amount(dessert_str)

    # Subtotals and charges. We round after computing each derived
    # value to avoid floating point presentation surprises in the UI.
    meal_total = round(food + drink + dessert, 2)
    tax = round(meal_total * TAX_RATE, 2)

    # Tip is calculated on the sum of the meal and its tax.
    tip = round((meal_total + tax) * pct, 2)
    total = round(meal_total + tax + tip, 2)

    # Return both raw numbers and nicely formatted strings for display.
    return {
        'food': round(food, 2),
        'drink': round(drink, 2),
        'dessert': round(dessert, 2),
        'meal_total': meal_total,
        'tax': tax,
        'tip': tip,
        'total': total,
        'food_s': fmt_currency(food),
        'drink_s': fmt_currency(drink),
        'dessert_s': fmt_currency(dessert),
        'meal_total_s': fmt_currency(meal_total),
        'tax_s': fmt_currency(tax),
        'tip_s': fmt_currency(tip),
        'total_s': fmt_currency(total),
    }



class Logic(gui):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Wire button clicks to the corresponding handler methods.
        self.submit_button.clicked.connect(self.on_submit)
        self.clear_button.clicked.connect(self.on_clear)


    def fmt_currency(self, value: float) -> str:
        # Keep a small instance helper for formatting; it delegates to
        # the module-level helper. This keeps the UI code succinct.
        return fmt_currency(value)

   
    def compute_bill(self, food_str: str, drink_str: str, dessert_str: str, tip_percent: float):
        # This instance method wraps the module-level compute function
        # so other parts of the code that expect an instance method can
        # use it without changing call sites.
        return compute_bill(food_str, drink_str, dessert_str, tip_percent)

    def on_submit(self):
        # Fetch the raw inputs from the GUI widgets. `get_inputs` is a
        # simple accessor on the view that returns (food, drink, dessert, tip).
        food, drink, dessert, tip = self.get_inputs()

        try:
            # Use the pure compute function. Any validation errors raise
            # ValueError which we catch and show to the user.
            result = self.compute_bill(food, drink, dessert, tip)
        except ValueError as e:
            # Show a user-friendly error message in the view's message area.
            self.set_error(str(e))
            return

        # Compose the summary text lines for display in the summary area.
        lines = [
            f"Food:\t{result['food_s']}",
            f"Drink:\t{result['drink_s']}",
            f"Dessert:\t{result['dessert_s']}",
            f"Tax:\t{result['tax_s']}",
            f"Tip:\t{result['tip_s']}",
            "",
            f"TOTAL:\t{result['total_s']}",
        ]
        # Update the view in one operation (clears any previous error message).
        self.set_summary('\n'.join(lines))

    def on_clear(self):
        # Reset the form to its initial state (clears inputs, resets tip,
        # clears summary and error messages).
        self.clear_form()


if __name__ == '__main__':
    app = Logic()



