#!/usr/bin/env python3
"""
PhishingSecurity Model Training Script

This script trains and evaluates multiple machine learning models for phishing detection.
It extracts features from URLs, trains different algorithms, and saves the best performing model.

Author: Your Name
Version: 1.0.0
License: MIT
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, 
    classification_report, 
    confusion_matrix,
    precision_recall_fscore_support
)
from sklearn.preprocessing import StandardScaler
import joblib
import re
from urllib.parse import urlparse
import os
import logging
from typing import Dict, Tuple, Any, List
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def extract_url_features(url):
    """Extract features from URL for phishing detection"""
    features = {}
    
    # Basic URL properties
    features['url_length'] = len(url)
    features['num_dots'] = url.count('.')
    features['num_hyphens'] = url.count('-')
    features['num_underscores'] = url.count('_')
    features['num_slashes'] = url.count('/')
    features['num_questionmarks'] = url.count('?')
    features['num_equals'] = url.count('=')
    features['num_ats'] = url.count('@')
    features['num_ampersands'] = url.count('&')
    
    # URL parsing
    try:
        parsed = urlparse(url)
        domain = parsed.netloc
        path = parsed.path
        
        # Domain features
        features['domain_length'] = len(domain)
        features['has_subdomain'] = 1 if domain.count('.') > 1 else 0
        features['domain_has_numbers'] = 1 if any(char.isdigit() for char in domain) else 0
        
        # Path features
        features['path_length'] = len(path)
        features['path_has_numbers'] = 1 if any(char.isdigit() for char in path) else 0
        
        # Suspicious TLD check
        suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.cc']
        features['suspicious_tld'] = 1 if any(url.endswith(tld) for tld in suspicious_tlds) else 0
        
        # HTTPS check
        features['is_https'] = 1 if parsed.scheme == 'https' else 0
        
    except:
        # If URL parsing fails, set default values
        features['domain_length'] = 0
        features['has_subdomain'] = 0
        features['domain_has_numbers'] = 0
        features['path_length'] = 0
        features['path_has_numbers'] = 0
        features['suspicious_tld'] = 0
        features['is_https'] = 0
    
    # Suspicious keywords in URL
    suspicious_keywords = [
        'verify', 'account', 'update', 'confirm', 'login', 'signin', 'secure',
        'suspended', 'limited', 'expired', 'renewal', 'unlock', 'alert',
        'warning', 'urgent', 'immediate', 'click', 'here', 'now', 'free',
        'bonus', 'prize', 'winner', 'congratulations', 'selected'
    ]
    
    features['suspicious_keywords_count'] = sum(1 for keyword in suspicious_keywords if keyword in url.lower())
    
    # URL entropy (randomness measure)
    def calculate_entropy(string):
        prob = [float(string.count(c)) / len(string) for c in dict.fromkeys(list(string))]
        entropy = -sum([p * np.log2(p) for p in prob])
        return entropy
    
    features['url_entropy'] = calculate_entropy(url)
    
    # IP address in URL
    ip_pattern = re.compile(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b')
    features['has_ip_address'] = 1 if ip_pattern.search(url) else 0
    
    # Shortened URL indicators
    shortening_services = ['bit.ly', 'tinyurl', 'goo.gl', 't.co', 'short.link']
    features['is_shortened'] = 1 if any(service in url for service in shortening_services) else 0
    
    return features

def prepare_dataset(csv_path):
    """Load and prepare the dataset"""
    print("Loading dataset...")
    df = pd.read_csv(csv_path)
    print(f"Dataset loaded with {len(df)} samples")
    
    # Extract features for each URL
    print("Extracting features from URLs...")
    features_list = []
    for url in df['URL']:
        features = extract_url_features(url)
        features_list.append(features)
    
    # Convert to DataFrame
    features_df = pd.DataFrame(features_list)
    
    # Combine with labels
    X = features_df
    y = df['Label']
    
    print(f"Feature extraction complete. Shape: {X.shape}")
    print(f"Features: {list(X.columns)}")
    
    return X, y

def train_models(X_train, X_test, y_train, y_test):
    """Train multiple models and select the best one"""
    models = {
        'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
        'Random Forest': RandomForestClassifier(random_state=42, n_estimators=100),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'SVM': SVC(random_state=42, probability=True)
    }
    
    best_model = None
    best_score = 0
    best_name = ""
    
    print("\nTraining models...")
    print("-" * 50)
    
    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"Accuracy: {accuracy:.4f}")
        print(f"Classification Report:\n{classification_report(y_test, y_pred)}")
        
        if accuracy > best_score:
            best_score = accuracy
            best_model = model
            best_name = name
    
    print(f"\nBest Model: {best_name} with accuracy: {best_score:.4f}")
    return best_model, best_name, best_score

def main():
    # Create model directory if it doesn't exist
    if not os.path.exists('model'):
        os.makedirs('model')
    
    # Load and prepare dataset
    dataset_path = 'project/data/phishing_sites_url.csv'
    
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset file {dataset_path} not found!")
        return
    
    X, y = prepare_dataset(dataset_path)
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nDataset split:")
    print(f"Training set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Scale the features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train models
    best_model, best_name, best_score = train_models(X_train_scaled, X_test_scaled, y_train, y_test)
    
    # Save the best model and scaler
    print(f"\nSaving model and scaler...")
    joblib.dump(best_model, 'model/model.joblib')
    joblib.dump(scaler, 'model/scaler.joblib')
    
    # Save feature names for later use
    feature_names = list(X.columns)
    joblib.dump(feature_names, 'model/feature_names.joblib')
    
    print(f"Model saved as model/model.joblib")
    print(f"Scaler saved as model/scaler.joblib")
    print(f"Feature names saved as model/feature_names.joblib")
    
    # Test with some examples
    print("\nTesting with example URLs:")
    test_urls = [
        "https://www.google.com",
        "http://secure-paypal-verification.tk/login",
        "https://www.amazon.com",
        "http://phishing-site-123.ml/signin"
    ]
    
    for url in test_urls:
        features = extract_url_features(url)
        features_df = pd.DataFrame([features])
        features_scaled = scaler.transform(features_df)
        prediction = best_model.predict(features_scaled)[0]
        probability = best_model.predict_proba(features_scaled)[0][1]
        result = "Phishing" if prediction == 1 else "Safe"
        print(f"URL: {url[:50]}...")
        print(f"Prediction: {result} (Probability: {probability:.4f})")
        print()

if __name__ == "__main__":
    main()
