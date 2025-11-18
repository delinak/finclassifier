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

## Project Structure

- `backend/` - Core application logic (models, services, ML)
- `data/samples/` - Sample transaction CSV files
- `scripts/` - CLI analysis scripts
- `docs/` - Design documentation

