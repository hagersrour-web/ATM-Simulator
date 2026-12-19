# ATM Simulator – Test Report

## 1. Project Overview

This document summarizes the testing process performed for the Python-based ATM Simulator. The purpose of testing was to verify that all ATM operations work correctly, handle invalid inputs, and maintain accurate account information throughout a single session.

## 2. Testing Environment

- **Programming Language:** Python
- **Application Type:** Console-based application
- **Testing Method:** Manual testing
- **Initial Account PIN:** `1234`
- **Initial Account Balance:** EGP 1,000

## 3. Test Cases and Results

| Feature | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| Login | Enter correct PIN | Login successful | As expected | Passed |
| Login | Enter incorrect PIN | Retry prompt displayed | As expected | Passed |
| Login | Exceed maximum login attempts | Access denied | As expected | Passed |
| Login | Display remaining attempts | Remaining attempts displayed | As expected | Passed |
| Balance | Check account balance | Current balance displayed | As expected | Passed |
| Deposit | Deposit a valid amount | Deposit completed successfully | As expected | Passed |
| Deposit | Display proposed amount | Amount displayed before confirmation | As expected | Passed |
| Deposit | Confirm deposit with Y/y | Deposit confirmed | As expected | Passed |
| Deposit | Cancel deposit with N | Deposit cancelled without account changes | As expected | Passed |
| Deposit | Enter invalid amount | Invalid input rejected | As expected | Passed |
| Deposit | Exceed deposit limit | Deposit rejected | As expected | Passed |
| Deposit | Display deposit receipt | Deposited amount and updated balance displayed | As expected | Passed |
| Withdrawal | Withdraw a valid amount | Withdrawal completed successfully | As expected | Passed |
| Withdrawal | Check cash breakdown | Correct banknote denominations displayed | As expected | Passed |
| Withdrawal | Cancel withdrawal | Withdrawal cancelled without account changes | As expected | Passed |
| Withdrawal | Exceed account balance | Withdrawal rejected | As expected | Passed |
| Withdrawal | Enter an amount not divisible by 50 | Withdrawal rejected | As expected | Passed |
| Withdrawal | Exceed session withdrawal limit | Withdrawal rejected | As expected | Passed |
| Change PIN | Enter correct current PIN | Current PIN accepted | As expected | Passed |
| Change PIN | Enter incorrect current PIN | PIN change rejected | As expected | Passed |
| Change PIN | Enter invalid new PIN | Invalid PIN rejected | As expected | Passed |
| Change PIN | Confirm a different PIN | PIN confirmation rejected | As expected | Passed |
| Change PIN | Successfully change PIN | New PIN saved for the current session | As expected | Passed |
| Transaction History | View transaction history | Successful transactions displayed in order | As expected | Passed |
| Transaction History | View empty history | No transactions message displayed | As expected | Passed |
| Filter Transactions | Filter deposits | Only deposit transactions displayed | As expected | Passed |
| Filter Transactions | Filter withdrawals | Only withdrawal transactions displayed | As expected | Passed |
| Filter Transactions | Calculate count and total | Correct count and total displayed | As expected | Passed |
| Filter Transactions | Enter invalid filter choice | Invalid choice rejected | As expected | Passed |
| Session Summary | Display session statistics | Correct transaction totals and counts displayed | As expected | Passed |
| Session Summary | Identify largest transactions | Largest deposit and withdrawal displayed correctly | As expected | Passed |
| Session Summary | Calculate remaining withdrawal allowance | Correct remaining allowance displayed | As expected | Passed |
| Exit | Select Exit option | Final summary and farewell message displayed | As expected | Passed |
| Main Menu | Enter invalid menu choice | Error message displayed and menu repeated | As expected | Passed |

## 4. Overall Test Results

- All tested features behaved as expected.
- Valid inputs were accepted.
- Invalid inputs were rejected appropriately.
- Transaction history was updated only after successful transactions.
- Account balance and session limits were maintained correctly.
- Deposit and withdrawal confirmations worked as expected.

## 5. Final Testing Status

**Result: All manual test cases passed.**

The ATM Simulator successfully completed the tested scenarios and met the functional requirements of the project.

