# 🛡️ PhishingSecurity - AI-Powered Phishing Detection System

> *Protecting users from malicious websites through intelligent URL analysis*

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**PhishingSecurity** is a real-time phishing detection system that combines machine learning with an intuitive web interface to help users identify malicious websites. Built as a cybersecurity project, it demonstrates the power of AI in protecting against online threats.

## ✨ Why I Built This

As cybersecurity threats continue to evolve, I wanted to create a tool that could help everyday users stay safe online. This project combines my interests in machine learning, web development, and cybersecurity to create something genuinely useful.

![PhishingSecurity Demo](https://via.placeholder.com/800x400/4A90F2/FFFFFF?text=PhishingSecurity+Demo)

## 🚀 Key Features

### Core Functionality
- **AI-Powered Detection**: Advanced machine learning model for URL analysis
- **Real-time Analysis**: Instant phishing detection with confidence scores
- **Feature Extraction**: Multiple URL characteristics analysis including:
  - Domain structure and properties
  - Suspicious keyword detection
  - TLD analysis and security indicators
  - URL entropy and randomness measures
  - Network patterns and behavioral analysis

### User Interface
- **Responsive Design**: Mobile-first design that works on all devices
- **CSS Animations**: Smooth animated interface with modern effects
- **Modern UI**: Clean, professional interface with smooth animations
- **Accessibility**: WCAG compliant with keyboard navigation support
- **Cross-browser**: Compatible with all modern browsers

### Technical Features
- **Multiple ML Models**: Supports Logistic Regression, Random Forest, Decision Tree, and SVM
- **Model Persistence**: Trained models saved for fast inference
- **Logging System**: Comprehensive logging for predictions and contact forms
- **Error Handling**: Robust error handling and user feedback
- **Performance Optimized**: Lazy loading and efficient resource management

## 🛠️ Technology Stack

### Backend
- **Flask**: Python web framework
- **scikit-learn**: Machine learning library
- **pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **joblib**: Model serialization

### Frontend
- **HTML5**: Modern semantic markup
- **CSS3**: Advanced styling with custom properties
- **JavaScript (ES6+)**: Modern JavaScript with classes and async/await
- **CSS3**: Modern styling with custom properties and animations
- **Font Awesome**: Professional icon library

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Modern web browser

## 🛠️ Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/PhishingSecurity.git
   cd PhishingSecurity
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate it
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the ML model** (first time only)
   ```bash
   python train.py
   ```

5. **Run the application**
   ```bash
   # Option 1: Use npm script (recommended)
   npm run dev
   
   # Option 2: Run Flask directly
   python app.py
   ```

6. **Open your browser** and go to:
   - **http://localhost:5000** (main application)
   - The browser should open automatically with the npm script

### 🎯 Usage

### Features Available:

1. **Real-time URL Analysis** - Enter any URL to check for phishing
2. **Example URLs** - Pre-loaded safe and phishing examples
3. **Contact Form** - Send messages and feedback
4. **CSS Animations** - Smooth interface animations (React version)
5. **Responsive Design** - Works on all device sizes

## 📁 Project Structure

```
phishing-domain/
├── project/
│   └── data/
│       └── phishing_sites_url.csv    # Training dataset
├── model/
│   ├── model.joblib                  # Trained ML model
│   ├── scaler.joblib                 # Feature scaler
│   └── feature_names.joblib          # Feature names
├── logs/
│   ├── predictions.log               # Prediction logs
│   └── contacts.log                  # Contact form logs
├── static/
│   ├── css/
│   │   └── styles.css               # Main stylesheet
│   └── js/
│       └── script.js               # Main application logic
├── templates/
│   └── index.html                   # Main HTML template
├── app.py                           # Flask application
├── train.py                         # ML model training
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🔍 How It Works

### Machine Learning Pipeline

1. **Data Loading**: Reads URL dataset with labels (0=safe, 1=phishing)
2. **Feature Extraction**: Extracts 17+ features from each URL:
   - Basic properties (length, character counts)
   - Domain analysis (subdomains, TLD, HTTPS)
   - Suspicious patterns (keywords, IP addresses)
   - Entropy and randomness measures
3. **Model Training**: Trains multiple algorithms and selects best performer
4. **Model Evaluation**: Uses cross-validation and test sets for accuracy
5. **Persistence**: Saves trained model and preprocessing components

### Web Application Flow

1. **User Input**: User enters URL through web interface
2. **Preprocessing**: URL is cleaned and normalized
3. **Feature Extraction**: Same features extracted as during training
4. **Prediction**: ML model classifies URL as safe or phishing
5. **Response**: Results displayed with confidence score and explanation
6. **Logging**: All predictions logged for analysis

## 🎨 UI/UX Features

### Responsive Design
- Mobile-first approach with breakpoints at 768px, 1024px
- Flexible grid layouts that adapt to screen size
- Touch-friendly buttons and navigation

### Animations
- CSS gradient background with smooth animations
- Smooth scroll navigation between sections
- Fade-in animations for cards and components
- Loading states and micro-interactions

### Accessibility
- Semantic HTML structure
- ARIA labels and roles
- Keyboard navigation support
- High contrast colors and readable fonts

## 📊 Model Performance

The ML model achieves high accuracy through:
- **Feature Engineering**: 17+ carefully selected URL features
- **Multiple Algorithms**: Comparison of Logistic Regression, Random Forest, Decision Tree, SVM
- **Cross-validation**: Robust evaluation methodology
- **Regular Retraining**: Easy model updates with new data

Example features analyzed:
- URL length and character distribution
- Domain structure and suspicious TLDs
- Presence of suspicious keywords
- HTTPS usage and security indicators
- URL entropy and randomness patterns

## 🔧 Configuration

### Environment Variables (optional)
```bash
FLASK_ENV=development          # For development mode
FLASK_DEBUG=1                  # Enable debug mode
```

### Model Configuration
Edit `train.py` to modify:
- Feature extraction parameters
- ML algorithm selection
- Training/test split ratio
- Cross-validation settings

## 📝 API Endpoints

### POST /predict
Analyze a URL for phishing detection
```json
{
  "url": "https://example.com"
}
```

Response:
```json
{
  "url": "https://example.com",
  "prediction": 0,
  "probability": 0.1234,
  "result": "Safe",
  "confidence": 87.66
}
```

### POST /contact
Submit contact form
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "message": "Great tool!"
}
```

### GET /health
Health check endpoint
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2025-01-01T12:00:00"
}
```

## 🐛 Troubleshooting

### Common Issues

1. **Model not loading**
   - Ensure you've run `python train.py` first
   - Check that `model/model.joblib` exists

2. **Animations not working**
   - Ensure your browser supports modern CSS features
   - Update your browser to the latest version

3. **Port already in use**
   - Change the port in `app.py`: `app.run(port=5001)`
   - Or kill the process using port 5000

4. **Dependencies installation fails**
   - Update pip: `python -m pip install --upgrade pip`
   - Use Python 3.8+ for best compatibility

## 🤝 Contributing

I welcome contributions from the community! Whether it's bug reports, feature requests, or code contributions, all help is appreciated.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Cybersecurity research community for phishing datasets
- Open source ML community for inspiration
- Flask and scikit-learn teams for excellent frameworks
- Font Awesome for professional icons
- Everyone who tests and provides feedback

## 🔮 Future Roadmap

- [ ] 🧠 Reinforcement Learning integration for adaptive detection
- [ ] 📱 Browser extension for automatic protection
- [ ] 📡 Real-time threat intelligence feeds
- [ ] 🖼️ Website screenshot analysis
- [ ] 🌍 Multi-language support
- [ ] 📊 Analytics dashboard
- [ ] 🔄 Bulk URL analysis
- [ ] 🤖 Advanced neural network models

## 📞 Support & Contact

If you have questions, suggestions, or just want to say hi:

- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/PhishingSecurity/issues)
- 📧 **Email**: your.email@domain.com
- 🐦 **Twitter**: [@YourHandle](https://twitter.com/yourhandle)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/PhishingSecurity/discussions)

## ⭐ Star History

If you found this project helpful, please consider giving it a star! 🌟

---

<div align="center">

**Built with ❤️ by [Your Name](https://github.com/yourusername) for a safer internet**

*"Protecting users, one URL at a time"* 🛡️

[⬆ Back to Top](#-phishingsecurity---ai-powered-phishing-detection-system)

</div>
