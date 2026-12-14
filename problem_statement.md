# Problem Statement: Shared Expense Splitter

## 1. Background

When friends travel together, roommates share a flat, or colleagues organise a team outing, different people end up paying for different things. One person books the hotel, another pays for dinner, a third covers the cab. At the end, nobody is sure who owes whom, and how much.

## 2. Problem

Tracking these payments by hand or in a chat thread leads to:

- **Confusion:** It is hard to see each person's true share when expenses are split unevenly (for example, a cab shared by only two of four people).
- **Rounding errors:** Dividing amounts by hand or with floating-point numbers produces mismatched totals (for example, 100 split three ways).
- **Too many transactions:** Without planning, people end up paying each other back in circles, with far more transfers than necessary.
- **Awkwardness:** Disagreements about who owes what strain friendships and working relationships.

## 3. Objective

Build a simple Python program that takes a list of shared expenses and tells every person exactly what they owe or are owed, along with the **minimum set of payments** needed to settle all debts.

## 4. Scope

### In scope
- A group of two or more people.
- Multiple expenses, each with a description, a payer, an amount, and the list of people sharing it.
- Equal splitting among the chosen participants.
- A command-line interface (interactive mode and a demo mode).
- A clear report of expenses, balances, and settlement payments.

### Out of scope (for this version)
- Unequal splits (percentages or exact amounts).
- Multiple currencies.
- Saving data between sessions.
- A graphical or web interface.
- Payment integration (UPI, bank transfers, etc.).

## 5. Inputs and Outputs

### Input
| Field | Description |
|-------|-------------|
| People | Names of everyone in the group |
| Description | What the expense was for |
| Payer | The person who paid |
| Amount | Total amount paid |
| Participants | People sharing the cost (default: everyone) |

### Output
1. A list of all expenses and the total spent.
2. Each person's balance: owed, owes, or settled.
3. A list of payments in the form "A pays B ₹X" that clears all debts.

## 6. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR1 | The user can enter a group of at least two people. |
| FR2 | The user can add any number of expenses. |
| FR3 | Each expense can be shared by all members or a selected subset. |
| FR4 | The system calculates each person's net balance (paid minus owed). |
| FR5 | The system generates a settlement plan that clears all balances. |
| FR6 | Invalid input (unknown names, non-numeric or negative amounts) is rejected with a clear message. |

## 7. Non-Functional Requirements

- **Accuracy:** Money is stored as integer cents so totals always add up exactly. Leftover cents from uneven divisions are distributed fairly.
- **Simplicity:** A single Python file with no external dependencies.
- **Readability:** Clean, commented code and a clear text report.
- **Usability:** A first-time user can run it without reading documentation.

## 8. Approach

1. **Balance calculation:** For each expense, credit the payer the full amount and debit each participant their share. A positive balance means the person is owed money; a negative balance means they owe money.
2. **Settlement:** Use a greedy algorithm. Repeatedly match the person who owes the most with the person who is owed the most, transfer the smaller of the two amounts, and continue until all balances are zero.

## 9. Example

**People:** Asha, Ravi, Meena, Karthik

| Expense | Paid by | Amount | Shared by |
|---------|---------|--------|-----------|
| Hotel | Asha | 12,000.00 | Everyone |
| Dinner | Ravi | 3,200.00 | Everyone |
| Cab | Meena | 1,500.00 | Meena, Karthik |
| Snacks | Karthik | 800.50 | Asha, Ravi, Karthik |

**Expected settlement:**
- Karthik pays Asha 4,016.33
- Meena pays Asha 3,050.00
- Ravi pays Asha 866.83

## 10. Success Criteria

- The sum of all balances is exactly zero.
- Following the settlement plan leaves every person with a zero balance.
- The number of payments is never more than (number of people − 1).
- The program handles uneven splits and odd amounts without rounding errors.

## 11. Future Enhancements

- Unequal splits (percentage or exact amounts).
- Saving and loading data (JSON or CSV).
- Web or mobile interface.
- Export of the report to PDF or a shareable message.
- Unit tests for the balance and settlement logic.
