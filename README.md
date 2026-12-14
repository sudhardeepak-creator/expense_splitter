# Expense Splitter

A command-line Python tool that splits shared expenses among friends, roommates or colleagues and works out who should pay whom to settle up.

## Features

- Add any number of expenses, shared by everyone or by selected people
- Money is stored as integer cents, so totals always add up exactly
- Leftover cents go one each to the first people listed for that expense
- Settles all debts in at most (number of people − 1) payments
- Interactive mode and a built-in demo
- No external dependencies

## Requirements

Python 3.9 or later

## Usage

```bash
python expense_splitter.py          # interactive mode
python expense_splitter.py --demo   # sample trip
```

In interactive mode:

1. Enter at least two names, separated by commas.
2. For each expense, enter the description, payer, amount and participants (leave participants blank for everyone).
3. Leave the description blank to finish and see the report.

Names are case-sensitive and should be unique.

## Demo output

```text
========================================
EXPENSES
========================================
- Hotel: 12,000.00 paid by Asha (split 4 ways)
- Dinner: 3,200.00 paid by Ravi (split 4 ways)
- Cab: 1,500.00 paid by Meena (split 2 ways)
- Snacks: 800.50 paid by Karthik (split 3 ways)

Total spent: 17,500.50

========================================
BALANCES
========================================
Asha         is owed 7,933.16
Ravi         owes 866.83
Meena        owes 3,050.00
Karthik      owes 4,016.33

========================================
HOW TO SETTLE UP
========================================
Karthik pays Asha  4,016.33
Meena pays Asha  3,050.00
Ravi pays Asha  866.83
```

## How it works

1. **Balances:** each payer is credited the full amount, and each participant is debited their share.
2. **Settlement:** a greedy algorithm matches the largest debtor with the largest creditor, then continues down both lists until everyone is settled.

The greedy method keeps the number of payments low, but it does not guarantee the smallest possible number for every group.

## Limitations

- Equal splits only
- Single currency
- Data is not saved between sessions
- No graphical or web interface, and no payment integration

## Future enhancements

- Percentage and exact-amount splits
- Save and load data (JSON or CSV)
- Export reports to PDF or a shareable message
- Web or mobile interface
- Unit tests
