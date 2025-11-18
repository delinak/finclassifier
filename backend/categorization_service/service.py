"""
Categorization Service - Business Logic

Uses trained ML models to categorize transaction descriptions.
Stateless service - loads models and makes predictions.
"""

from typing import List
import sys
import os

# Add backend to path to import ML module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from ml.rules import predict_category


def categorize_transaction(description: str, model_name: str = "logistic_regression") -> str:
    return predict_category(description, model_name)


def categorize_batch(descriptions: List[str], model_name: str = "logistic_regression") -> List[str]:
    return [categorize_transaction(desc, model_name) for desc in descriptions]


"""
Updates Transaction objects by filling in the `category` field.
Caller saves changes.
"""
def update_transaction_categories(transactions: List, model_name: str = "logistic_regression") -> None:
    descriptions = [txn.description for txn in transactions]
    categories = categorize_batch(descriptions, model_name)
    for txn, category in zip(transactions, categories):
        txn.category = category
