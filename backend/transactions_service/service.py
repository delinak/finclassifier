"""
Transactions Service - Business Logic

responsible for:
  • ingesting CSV files
  • storing transactions in the shared database
  • querying transactions and spending summaries for a specific user
"""

import pandas as pd
from typing import List, Dict, Any
from database.session import get_session
from database.models import Transaction
from datetime import datetime
from sqlalchemy import func


def process_csv(file_path: str) -> "List[Dict[str, Any]]":
    df = pd.read_csv(file_path)
    columns_to_drop = ['Category', 'Account Name', 'Date', 'Transaction Type']
    df = df.drop(columns=[col for col in columns_to_drop if col in df.columns], errors='ignore')
    df = df.rename(columns={'Month': 'date', 'Amount': 'amount', 'Description': 'description'})
    
    # Parse as first day of month since we only have YYYY-MM
    df['date'] = pd.to_datetime(df['date'] + '-01', errors='coerce')
    
    df = df.dropna(subset=['date', 'description', 'amount'])
    return df.to_dict(orient='records')


def store_transactions(user_id: int, transaction_rows: "List[Dict[str, Any]]") -> "List[Transaction]":
    stored_transactions = []
    with get_session() as session:
        for row in transaction_rows:
            transaction = Transaction(**row)
            session.add(transaction)
            stored_transactions.append(transaction)
    return stored_transactions


def get_transactions_by_month(user_id: int, month: str) -> "List[Transaction]":
    with get_session() as session:
        # Filter by month: date like 'YYYY-MM%'
        return session.query(Transaction).filter(
            Transaction.date.like(f"{month}%")
        ).all()


def get_paycheck_amount(user_id: int, month: str) -> float:    
    with get_session() as session:
        result = session.query(
            func.sum(Transaction.amount).label('total')
        ).filter(
            Transaction.date.like(f"{month}%"),
            Transaction.category == "Paycheck"
        ).scalar()
        
        # Return absolute value since paychecks should be positive
        return float(abs(result)) if result else 0.0

def get_totals_by_category(user_id: int, month: str) -> "Dict[str, float]":    
    with get_session() as session:
        results = session.query(
            Transaction.category,
            func.sum(func.abs(Transaction.amount)).label('total')  # Use absolute value for spending
        ).filter(
            Transaction.date.like(f"{month}%"),
            Transaction.category.isnot(None),
            Transaction.category != "Credit Card Payment",  # Exclude credit card payments
            Transaction.category != "Paycheck"              # Exclude paychecks (income)
        ).group_by(Transaction.category).all()
        
        return {category: float(total) for category, total in results}