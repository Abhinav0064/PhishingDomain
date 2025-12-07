#!/usr/bin/env python3
"""
Phishing Security - AI-Powered Phishing Detection System

A Flask web application that uses machine learning to detect phishing websites in real-time.
The system analyzes URLs using multiple features and provides instant security assessments.

Author: Your Name
Version: 1.0.0
License: MIT
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np
import re
from urllib.parse import urlparse
import logging
from datetime import datetime
import os
from dotenv import load_dotenv
from typing import Dict, Optional, Tuple, Any

# =============================================================================
# CONFIGURATION
# =============================================================================

# Load environment variables
load_dotenv()

# Flask application setup
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

# Application constants
MODEL_DIR = 'model'
LOGS_DIR = 'logs'
PREDICTION_LOG_FILE = os.path.join(LOGS_DIR, 'predictions.log')
CONTACT_LOG_FILE = os.path.join(LOGS_DIR, 'contacts.log')

# =============================================================================
# LOGGING CONFIGURATION
# =============================================================================

# Ensure logs directory exists
os.makedirs(LOGS_DIR, exist_ok=True)

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(PREDICTION_LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================

# ML Model components (loaded at startup)
model: Optional[Any] = None
scaler: Optional[Any] = None
feature_names: Optional[list] = None

# =============================================================================
# MODEL LOADING FUNCTIONS
# =============================================================================

def load_model() -> bool:
    """
    Load the trained machine learning model and preprocessing components.
    
    This function loads the serialized model, feature scaler, and feature names
    from the model directory. These components are required for making predictions
    on new URLs.
    
    Returns:
        bool: True if all components loaded successfully, False otherwise
        
    Raises:
        FileNotFoundError: If model files are missing
        Exception: If there's an error during loading
    """
    global model, scaler, feature_names
    
    model_files = {
        'model': os.path.join(MODEL_DIR, 'model.joblib'),
        'scaler': os.path.join(MODEL_DIR, 'scaler.joblib'),
        'feature_names': os.path.join(MODEL_DIR, 'feature_names.joblib')
    }
    
    try:
        # Check if all required files exist
        missing_files = [name for name, path in model_files.items() 
                        if not os.path.exists(path)]
        
        if missing_files:
            logger.error(f"Missing model files: {missing_files}")
            logger.info("Please run 'python train.py' to train and save the model.")
            return False
        
        # Load model components
        model = joblib.load(model_files['model'])
        scaler = joblib.load(model_files['scaler'])
        feature_names = joblib.load(model_files['feature_names'])
        
        logger.info("✅ Model components loaded successfully!")
        logger.info(f"   - Model: {type(model).__name__}")
        logger.info(f"   - Features: {len(feature_names)} features")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Error loading model components: {str(e)}")
        logger.info("Please ensure model files are properly trained and saved.")
        return False

def extract_url_features(url):
    """Extract features from URL for phishing detection (same as in train.py)"""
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

def log_prediction(url, prediction, probability, user_ip=None):
    """Log prediction to file"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    result = "Phishing" if prediction == 1 else "Safe"
    
    log_message = f"{timestamp} | URL: {url} | Prediction: {result} | Probability: {probability:.4f}"
    if user_ip:
        log_message += f" | IP: {user_ip}"
    
    logging.info(log_message)

def log_contact(name, email, message, user_ip=None):
    """Log contact form submission"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    contact_log_path = 'logs/contacts.log'
    log_message = f"{timestamp} | Name: {name} | Email: {email} | Message: {message[:100]}..."
    if user_ip:
        log_message += f" | IP: {user_ip}"
    
    # Write to contacts log file
    with open(contact_log_path, 'a', encoding='utf-8') as f:
        f.write(log_message + '\n')

@app.route('/')
def home():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Predict if a URL is phishing or safe"""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({'error': 'URL is required'}), 400
        
        url = data['url'].strip()
        
        if not url:
            return jsonify({'error': 'URL cannot be empty'}), 400
        
        # Add http:// if no protocol is specified
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url
        
        # Extract features
        features = extract_url_features(url)
        
        # Convert to DataFrame with correct column order
        features_df = pd.DataFrame([features])
        features_df = features_df.reindex(columns=feature_names, fill_value=0)
        
        # Scale features
        features_scaled = scaler.transform(features_df)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0][1]  # Probability of being phishing
        
        # Get user IP for logging
        user_ip = request.remote_addr
        
        # Log the prediction
        log_prediction(url, prediction, probability, user_ip)
        
        # Prepare response
        result = {
            'url': url,
            'prediction': int(prediction),
            'probability': float(probability),
            'result': 'Phishing' if prediction == 1 else 'Safe',
            'confidence': float(max(probability, 1 - probability)) * 100
        }
        
        return jsonify(result)
        
    except Exception as e:
        logging.error(f"Error in prediction: {str(e)}")
        return jsonify({'error': 'An error occurred during prediction'}), 500

@app.route('/contact', methods=['POST'])
def contact():
    """Handle contact form submission"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message = data.get('message', '').strip()
        
        # Basic validation
        if not name or not email or not message:
            return jsonify({'error': 'All fields are required'}), 400
        
        # Simple email validation
        email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
        if not email_pattern.match(email):
            return jsonify({'error': 'Invalid email format'}), 400
        
        # Get user IP for logging
        user_ip = request.remote_addr
        
        # Log the contact form submission
        log_contact(name, email, message, user_ip)
        
        return jsonify({'message': 'Thank you for your message! We will get back to you soon.'})
        
    except Exception as e:
        logging.error(f"Error in contact form: {str(e)}")
        return jsonify({'error': 'An error occurred while submitting your message'}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.now().isoformat()
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# Load model on import for Vercel serverless functions
model_loaded = load_model()
if not model_loaded:
    logger.warning("⚠️ Model not loaded. Some features may not work.")

# Vercel serverless handler
app_handler = app

if __name__ == '__main__':
    # Local development mode
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    
    logger.info("🚀 Starting PhishingSecurity Flask server (Local Development)...")
    logger.info(f"📡 Server will be available at: http://localhost:{port}")
    
    app.run(
        debug=debug_mode,
        host='0.0.0.0',
        port=port,
        threaded=True
    )
