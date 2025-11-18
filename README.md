# Budget App MVP

Personal budgeting application that imports and auto-categorizes banking transactions using ML + rules, and tracks spending vs monthly budgets.

## Phase 1 MVP Scope

- CSV transaction import
- Rule-based categorization
- Spending analysis and budget comparison
- CLI interface

## Usage

```bash
python scripts/analyze.py data/samples/transactions.csv
```

## Output:first month calc
======================================================================
BUDGET APP - Transaction Analysis
======================================================================

Initializing database...

Processing CSV: data/samples/transactions_data.csv
Processed 806 transactions

Storing transactions...
Stored 806 transactions

Categorizing transactions using ML models...
Saved categories to database

Paycheck amount for 2018-01: $8,000.00

Calculating spending for 2018-01...

Calculating budget usage (percentage-based)...

======================================================================
SPENDING SUMMARY - Percentage of Paycheck
======================================================================

Paycheck: $8,000.00

Category                  | Spent        | Budget       | % of Paycheck  
----------------------------------------------------------------------
Entertainment             | $     44.90 | $    800.00 ( 10.0%) |           0.6%
Fixed Expenses            | $   3224.36 | $   2000.00 ( 25.0%) |          40.3%
Groceries                 | $    175.46 | $   1200.00 ( 15.0%) |           2.2%
Restaurants               | $    313.60 | $    800.00 ( 10.0%) |           3.9%
Shopping                  | $    303.16 | $    800.00 ( 10.0%) |           3.8%
Treats                    | $     71.82 | $    400.00 (  5.0%) |           0.9%
----------------------------------------------------------------------
TOTAL SPENT               | $   4133.30 | $   8000.00 (100.0%) |          51.7%
REMAINING                 | $   3866.70 |              |          48.3%

## Project Structure

- `backend/` - Core application logic (models, services, ML)
- `data/samples/` - Sample transaction CSV files
- `scripts/` - CLI analysis scripts
- `docs/` - Design documentation

