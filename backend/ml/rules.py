"""
ML-based transaction categorization.

This module handles training and inference for transaction categorization using
supervised learning. Uses the existing Category labels from the CSV data.
Implements three models: Logistic Regression, Naive Bayes, and Linear SVM.

Responsibilities:
- Load and preprocess transaction data
- Split data into train/validation/test sets
- Train multiple ML models
- Evaluate model performance
- Save/load trained models for inference

Dependencies: scikit-learn, pandas, joblib
Used by: Categorization Service
"""

import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Constants
MODEL_DIR = "backend/ml/models/"


# loads and extracts features and labels, handles missing values
def preprocess_data(csv_path: str, min_samples_per_class: int = 5) -> tuple:
    df = pd.read_csv(csv_path)
    df = df.dropna(subset=['Description', 'Category'])
    df = df[['Description', 'Category']]
    df = df.rename(columns={'Description': 'description', 'Category': 'category'})
    
    return df['description'].values, df['category'].values
  
# splits data into train and test, uses cross validation 
def split_data(X, y) -> tuple:
    X_full, X_test, y_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    X_train, X_val, y_train, y_val = train_test_split(X_full, y_full, test_size=0.2,  random_state=42)
   #dropping validation for cross validation within x_train
    return X_train,  X_val, X_test, y_train, y_val, y_test

# feature extraction using TfidfVectorizer and trains 3 modles
def train_models(X_train, y_train) -> dict:
    # Adding random_state=42 to ensure deterministic/reproducible results
    models = {
        "logistic_regression": LogisticRegression(max_iter=1000, multi_class='multinomial', random_state=42),
        "naive_bayes": MultinomialNB(),
        "linear_svm": LinearSVC(max_iter=1000, random_state=42)
    }
    # kf = KFold(n_splits=5, shuffle=True, random_state=42)
    res = {}  # Initialize result dictionary

    for name, clf in models.items():
        pipeline = Pipeline([
            ('tfidf', TfidfVectorizer()),
            ('clf', clf)
        ])
        
        # scores = cross_val_score(pipeline, X_train, y_train, cv=kf, scoring='accuracy')
        pipeline.fit(X_train,y_train)

        res[name] = {
            "model": pipeline
        }   

    return res

# saves trained models to disk for later inference
def save_models(models_dict: dict, model_dir: str = MODEL_DIR) -> None:
    os.makedirs(model_dir, exist_ok=True)

    for name, model_info in models_dict.items():
        pipeline = model_info["model"] 
        filename = os.path.join(model_dir, f"{name}_pipeline.joblib")
        joblib.dump(pipeline, filename)
        print(f"saved {name} to {filename}")

# loads saved model pipeline from disk
def load_model(model_name: str, model_dir: str = MODEL_DIR) -> Pipeline:
    filename = os.path.join(model_dir, f"{model_name}_pipeline.joblib")
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Model not found: {filename}.run train.py first ")
    return joblib.load(filename)


# predicts category for a transaction description
def predict_category(description: str, model_name: str = "logistic_regression") -> str:
    pipeline = load_model(model_name, MODEL_DIR)
    return pipeline.predict([description])[0]

# evaluates all models on test set and returns metrics
def evaluate_models(models_dict: dict, X_test, y_test) -> dict:
    res = {}

    for name, model_info in models_dict.items():
        pipeline = model_info["model"]
        y_pred = pipeline.predict(X_test)
        accuracy = accuracy_score(y_test,y_pred)
        report = classification_report(y_test,y_pred, output_dict=True)
        res[name] ={
            "model": model_info,
            "accuracy": accuracy,
            "classification_report": report
        }
    return res

# uses weighted avg f1_score to determine best model for imbalanced dataset
def best_performance(eval_models_dict: dict) -> str:
    
    best_model_name = ""
    best_f1_score = 0.0
    
    for name, model_info in eval_models_dict.items():
        class_report = model_info["classification_report"]
        
        f1_score = class_report["weighted avg"]["f1-score"]
        best_model_name, best_f1_score = (name, f1_score) if f1_score > best_f1_score else (best_model_name, best_f1_score)

    return best_model_name

def delete_models(model_dir: str = MODEL_DIR) -> None:
    if not os.path.exists(model_dir):
        print(f"Model directory {model_dir} does not exist. Nothing to delete.")
        return
    
    deleted_files = 0
    for file in os.listdir(model_dir):
        if file.endswith('.joblib'):
            file_path = os.path.join(model_dir, file)
            if os.path.isfile(file_path):
                os.remove(file_path)
                deleted_files += 1
                print(f"Deleted: {file}")

    if deleted_files == 0:
        print("No model files found to delete.")
    else:
        print(f" Deleted {deleted_files} files from '{model_dir}'.")