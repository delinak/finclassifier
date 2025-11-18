"""
entry point, orchestrates microservices.

Services:
1. Transactions Service - process CSV and store transactions
2. Categorization Service - categorize transactions using ML models
3. Budget Service - calculate spending vs hardcoded budgets
"""

import sys
from database.session import init_db
from transactions_service.service import process_csv, store_transactions, get_transactions_by_month, get_totals_by_category
from categorization_service.service import update_transaction_categories
from budget_service.service import get_usage_summary


def main() -> None:
    """
    High-level orchestration for a demo run.

    Flow:
      1. Parse CLI arguments (CSV path).
      2. Call init_db() once to ensure tables exist.
      3. Use transactions_service.process_csv(...) to normalize rows.
      4. Store the rows via transactions_service.store_transactions(user_id=1, rows).
      5. Fetch stored transactions and run categorization_service to assign categories.
      6. Persist updated categories back to database.
      7. Compute spending totals with transactions_service.get_totals_by_category(user_id=1, month).
      8. Get usage summaries via budget_service.get_usage_summary().
      9. Print a friendly report to stdout.
    """
    # Parse CSV file path (default to sample data)
    csv_file = sys.argv[1] if len(sys.argv) > 1 else "data/samples/transactions_data.csv"
    
    print("=" * 70)
    print("BUDGET APP - Transaction Analysis")
    print("=" * 70)
    
    # Initialize database
    print("\nInitializing database...")
    init_db()
    
    print(f"\nProcessing CSV: {csv_file}")
    transaction_rows = process_csv(csv_file)
    print(f"Processed {len(transaction_rows)} transactions")
    
    print("\nStoring transactions...")
    stored_transactions = store_transactions(user_id=1, transaction_rows=transaction_rows)
    print(f"Stored {len(stored_transactions)} transactions")
    
    print("\nCategorizing transactions using ML models...")
    update_transaction_categories(stored_transactions)
    
    from database.session import get_session
    with get_session() as session:
        for txn in stored_transactions:
            session.merge(txn)
    print("Saved categories to database")
    
    if stored_transactions:
        month = stored_transactions[0].date.strftime("%Y-%m")
        
        # Get paycheck amount for the month
        from transactions_service.service import get_paycheck_amount
        paycheck_amount = get_paycheck_amount(user_id=1, month=month)
        print(f"\nPaycheck amount for {month}: ${paycheck_amount:,.2f}")
        
        print(f"\nCalculating spending for {month}...")
        spending_by_category = get_totals_by_category(user_id=1, month=month)
        
        print("\nCalculating budget usage (percentage-based)...")
        usage_summary = get_usage_summary(user_id=1, month=month, spending_by_category=spending_by_category, paycheck_amount=paycheck_amount)
        
        # Separate total from category summaries
        total_info = usage_summary.pop("_TOTAL", {})
        
        print("\n" + "=" * 70)
        print("SPENDING SUMMARY - Percentage of Paycheck")
        print("=" * 70)
        print(f"\nPaycheck: ${paycheck_amount:,.2f}")
        print(f"\n{'Category':<25} | {'Spent':<12} | {'Budget':<12} | {'% of Paycheck':<15}")
        print("-" * 70)
        
        # Sort categories (excluding total)
        for category in sorted([c for c in usage_summary.keys() if c != "_TOTAL"]):
            usage = usage_summary[category]
            spent = usage['spent']
            budget_amount = usage['budget_amount']
            budget_pct = usage['budget_percentage']
            paycheck_pct = usage['paycheck_percentage_used']
            
            print(f"{category:<25} | ${spent:>10.2f} | ${budget_amount:>10.2f} ({budget_pct:>5.1f}%) | {paycheck_pct:>13.1f}%")
        
        # Print total
        print("-" * 70)
        total_spent = total_info.get('spent', 0.0)
        total_pct = total_info.get('paycheck_percentage_used', 0.0)
        remaining = paycheck_amount - total_spent
        remaining_pct = 100.0 - total_pct
        
        print(f"{'TOTAL SPENT':<25} | ${total_spent:>10.2f} | ${paycheck_amount:>10.2f} (100.0%) | {total_pct:>13.1f}%")
        print(f"{'REMAINING':<25} | ${remaining:>10.2f} | {'':<12} | {remaining_pct:>13.1f}%")
        
        print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
