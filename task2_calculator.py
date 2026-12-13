"""
Task 2: Simple Calculator
Prompts for two numbers and an operation, then displays the result.
"""

OPERATIONS = {
    "1": ("+", "Addition", lambda a, b: a + b),
    "2": ("-", "Subtraction", lambda a, b: a - b),
    "3": ("*", "Multiplication", lambda a, b: a * b),
    "4": ("/", "Division", lambda a, b: a / b),
}


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a valid number. Please try again.")


def format_number(value):
    """Show whole numbers without a trailing .0 (e.g. 5.0 -> 5)."""
    return f"{value:.10g}"


def main():
    print("=========== SIMPLE CALCULATOR ===========")

    while True:
        first = get_number("\nEnter the first number: ")
        second = get_number("Enter the second number: ")

        print("\nChoose an operation:")
        for key, (symbol, name, _) in OPERATIONS.items():
            print(f"  {key}. {name} ({symbol})")

        choice = input("Enter your choice (1-4): ").strip()

        if choice not in OPERATIONS:
            print("Invalid operation choice. Please start again.")
        else:
            symbol, name, operation = OPERATIONS[choice]

            if choice == "4" and second == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = operation(first, second)
                print(f"\nResult: {format_number(first)} {symbol} {format_number(second)} = {format_number(result)}")

        again = input("\nDo you want to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
