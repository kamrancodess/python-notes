"""Simple expense tracker using lists and dictionaries."""


def add_expense(expenses: list[dict[str, float | str]], category: str, amount: float) -> None:
    """Add an expense to the list."""
    expenses.append({"category": category, "amount": amount})


def calculate_total(expenses: list[dict[str, float | str]]) -> float:
    """Calculate total expense amount."""
    return sum(float(expense["amount"]) for expense in expenses)


def main() -> None:
    """Run a sample expense tracker."""
    expenses: list[dict[str, float | str]] = []

    add_expense(expenses, "Books", 750)
    add_expense(expenses, "Internet", 499)
    add_expense(expenses, "Course", 1200)

    print("Expense Tracker")
    print("---------------")
    for expense in expenses:
        print(f"{expense['category']}: Rs. {expense['amount']}")

    print(f"Total: Rs. {calculate_total(expenses)}")


if __name__ == "__main__":
    main()
