"""
Shared database models.

Single-user MVP: Only Transaction model needed.
Budgets are hardcoded constants, not stored in database.
"""
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Transaction(Base):
    """
    Transaction model - stores imported CSV transaction data.
    Category is predicted by ML model and stored here.
    """
    __tablename__ = 'transactions'
    
    id = Column(Integer, primary_key=True)
    date = Column(DateTime, nullable=False)  # Parsed from Month column in CSV
    amount = Column(Float, nullable=False)
    description = Column(String, nullable=False)
    category = Column(String, nullable=True)  # Set by ML categorization service
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Transaction(id={self.id}, date={self.date}, amount={self.amount}, description='{self.description}', category='{self.category}')>"