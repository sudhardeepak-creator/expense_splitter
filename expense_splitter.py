"""
Expense Splitter
----------------
Split shared expenses among friends/roommates and find the fewest
payments needed to settle up.

Run:
    python expense_splitter.py          # interactive mode
    python expense_splitter.py --demo   # sample trip
"""

import sys
from dataclasses import dataclass


@dataclass
class Expense:
    description: str
    payer: str
    amount_cents: int          # money stored in cents to avoid float errors
    participants: list[str]    # who shares this expense


def to_cents(amount: str) -> int:
    return round(float(amount) * 100)


def fmt(cents: int) -> str:
    return f"{cents / 100:,.2f}"


def calculate_balances(people: list[str], expenses: list[Expense]) -> dict[str, int]:
    """Positive balance = is owed money. Negative = owes money."""
    balances = {p: 0 for p in people}

    for e in expenses:
        balances[e.payer] += e.amount_cents

        share, remainder = divmod(e.amount_cents, len(e.participants))
        for i, person in enumerate(e.participants):
            # spread leftover cents so the total always adds up exactly
            balances[person] -= share + (1 if i < remainder else 0)

    return balances


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    """Greedy: repeatedly make the biggest debtor pay the biggest creditor."""
    debtors = sorted([[p, -b] for p, b in balances.items() if b < 0], key=lambda x: -x[1])
    creditors = sorted([[p, b] for p, b in balances.items() if b > 0], key=lambda x: -x[1])

    payments = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        pay = min(debtors[i][1], creditors[j][1])
        payments.append((debtors[i][0], creditors[j][0], pay))
        debtors[i][1] -= pay
        creditors[j][1] -= pay
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1
    return payments


def print_report(people, expenses):
    print("\n" + "=" * 40)
    print("EXPENSES")
    print("=" * 40)
    for e in expenses:
        print(f"- {e.description}: {fmt(e.amount_cents)} paid by {e.payer} "
              f"(split {len(e.participants)} ways)")
    print(f"\nTotal spent: {fmt(sum(e.amount_cents for e in expenses))}")

    balances = calculate_balances(people, expenses)
    print("\n" + "=" * 40)
    print("BALANCES")
    print("=" * 40)
    for person, bal in balances.items():
        status = "is owed" if bal > 0 else "owes" if bal < 0 else "is settled"
        print(f"{person:<12} {status} {fmt(abs(bal)) if bal else ''}".rstrip())

    print("\n" + "=" * 40)
    print("HOW TO SETTLE UP")
    print("=" * 40)
    payments = settle_up(balances)
    if not payments:
        print("Everyone is even!")
    for debtor, creditor, cents in payments:
        print(f"{debtor} pays {creditor}  {fmt(cents)}")


def demo():
    people = ["Asha", "Ravi", "Meena", "Karthik"]
    expenses = [
        Expense("Hotel", "Asha", to_cents("12000"), people),
        Expense("Dinner", "Ravi", to_cents("3200"), people),
        Expense("Cab", "Meena", to_cents("1500"), ["Meena", "Karthik"]),
        Expense("Snacks", "Karthik", to_cents("800.50"), ["Asha", "Ravi", "Karthik"]),
    ]
    print_report(people, expenses)


def ask_amount(prompt: str) -> int:
    while True:
        try:
            value = to_cents(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("  Please enter a positive number.")


def interactive():
    raw = input("Enter names separated by commas: ")
    people = [p.strip() for p in raw.split(",") if p.strip()]
    if len(people) < 2:
        print("You need at least 2 people.")
        return

    expenses = []
    print("\nAdd expenses (leave description blank to finish).")
    while True:
        desc = input("\nWhat was it for? ").strip()
        if not desc:
            break

        payer = input(f"Who paid? {people}: ").strip()
        if payer not in people:
            print("  Unknown person, try again.")
            continue

        amount = ask_amount("Amount: ")

        raw = input("Split between (comma-separated, blank = everyone): ")
        chosen = [p.strip() for p in raw.split(",") if p.strip()] or people
        if any(p not in people for p in chosen):
            print("  Unknown name in the list, try again.")
            continue

        expenses.append(Expense(desc, payer, amount, chosen))

    if expenses:
        print_report(people, expenses)
    else:
        print("No expenses entered.")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        interactive()
