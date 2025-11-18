"""
Budget Service - Business Logic

Responsibilities:
  • Map raw categories to grouped budget categories
  • Provide budget percentages per category group
  • Calculate actual budget amounts based on paycheck
  • Calculate budget usage summaries

Note: Budgets are percentage-based (of paycheck), not fixed amounts.
"""

from typing import Dict

# Category grouping: Map raw ML categories to budget groups

CATEGORY_GROUPS = {
    # Fixed Expenses (must pay every month)
    "Mortgage & Rent": "Fixed Expenses",
    "Utilities": "Fixed Expenses",
    "Mobile Phone": "Fixed Expenses",
    "Internet": "Fixed Expenses",
    "Gas & Fuel": "Fixed Expenses",
    
    # Entertainment (grouped together)
    "Movies & Dvds": "Entertainment",
    "Music": "Entertainment",
    
    # Shopping (grouped together)
    "Home Improvement": "Shopping",
    "Shopping": "Shopping",
    
    # Treats (grouped together)
    "Fast Food": "Treats",
    "Coffee Shops": "Treats",
    
    # Other categories (keep as-is)
    "Groceries": "Groceries",
    "Restaurants": "Restaurants",
    # Add more mappings as needed
}

# Budget percentages per category group (as decimal, e.g., 0.15 = 15%)
# WHY: Percentages allow budgets to scale with paycheck amount
BUDGET_PERCENTAGES = {
    "Groceries": 0.15,           # 15% of paycheck
    "Restaurants": 0.10,         # 10% of paycheck
    "Shopping": 0.10,            # 10% of paycheck
    "Entertainment": 0.10,       # 10% of paycheck
    "Fixed Expenses": 0.25,      # 25% of paycheck
    "Treats": 0.05,              # 5% of paycheck
    "Savings": 0.20,             # 20% of paycheck
    "default": 0.05              # 5% default for unmapped categories
}

# maps a raw ml category to a budget group
def map_category_to_group(category: str) -> str:
    return CATEGORY_GROUPS.get(category, category)



def get_budget_percentage(grouped_category: str) -> float:
    return BUDGET_PERCENTAGES.get(grouped_category, BUDGET_PERCENTAGES.get("default", 0.0))


def group_spending_by_category(spending_by_category: "Dict[str, float]") -> "Dict[str, float]":
    grouped_spending = {}
    
    for raw_category, amount in spending_by_category.items():
        grouped_category = map_category_to_group(raw_category)
        grouped_spending[grouped_category] = grouped_spending.get(grouped_category, 0.0) + amount
    
    return grouped_spending


# combines spending totals with percentage=based budgets by calcualting actual budet abouts from paycheck perentages
def get_usage_summary(user_id: int, month: str, spending_by_category: "Dict[str, float]", paycheck_amount: float) -> "Dict[str, Dict[str, float]]":
    grouped_spending = group_spending_by_category(spending_by_category)
    summary = {}
    total_spent = 0.0
    
    for grouped_category, spent in grouped_spending.items():
        budget_percentage = get_budget_percentage(grouped_category)
        budget_amount = paycheck_amount * budget_percentage
        paycheck_percentage_used = (spent / paycheck_amount * 100) if paycheck_amount > 0 else 0.0
        
        summary[grouped_category] = {
            "spent": spent,
            "budget_amount": budget_amount,           # Actual dollar amount
            "budget_percentage": budget_percentage * 100,  # Percentage of paycheck
            "paycheck_percentage_used": paycheck_percentage_used  # % of paycheck used
        }
        
        total_spent += spent
    summary["_TOTAL"] = {
        "spent": total_spent,
        "budget_amount": paycheck_amount,
        "budget_percentage": 100.0,
        "paycheck_percentage_used": (total_spent / paycheck_amount * 100) if paycheck_amount > 0 else 0.0
    }
    
    return summary
