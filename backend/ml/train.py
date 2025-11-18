"""
Training script for ML categorization models.

This script loads the transaction CSV, trains the three ML models (Logistic
Regression, Naive Bayes, Linear SVM), evaluates them, and saves the best
performing model for use in inference.

Run this script to train models before using the categorization service.

Usage:
    python backend/ml/train.py data/samples/transactions_data.csv
"""

import sys
from backend.ml.rules import preprocess_data, split_data, train_models, evaluate_models, save_models, best_performance

def main():
    csv_path = 'data/samples/transactions_data.csv'

    X, y = preprocess_data(csv_path)
    X_train, X_val, X_test, y_train, y_val, y_test= split_data(X,y)
    
    results = train_models(X_train, y_train)
    eval_results = evaluate_models(results, X_test, y_test)
    save_models(results)
    
    for name, metrics in eval_results.items():
        print(f"{name}: Accuracy = {metrics['accuracy']:.4f}")
    
    best_model = best_performance(eval_results)
    print(f"\nBest model: {best_model}")

if __name__ == "__main__": 
    main()

