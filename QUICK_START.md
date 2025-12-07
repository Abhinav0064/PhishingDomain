# 🚀 Quick Start Guide - Phishing Domain Detection System

This guide helps you get up and running with the AI-powered phishing detection system quickly.

## 📋 Prerequisites

- **Node.js** 16+ (Download from [nodejs.org](https://nodejs.org/))
- **Python** 3.8+ (Download from [python.org](https://python.org/))
- Modern web browser

## ⚡ Fastest Way to Start

### Windows

**Option 1: Full-Stack Development Mode (Recommended)**
```cmd
# Run this from the project root directory
start-fullstack.bat
```

**Option 2: PowerShell**
```powershell
.\start-fullstack.ps1
```

### Manual Setup (Cross-Platform)

1. **Install React dependencies:**
   ```bash
   # From the main project directory
   npm install
   ```

2. **Start the application:**
   ```bash
   # This will automatically:
   # - Train the ML model if needed
   # - Start Flask backend on port 5000  
   # - Start React frontend on port 3000
   npm start
   ```

## 🌐 Access Points

After startup, access the application at:
- **React Frontend**: http://localhost:3000 (recommended)
- **Flask Backend API**: http://localhost:5000

## 🎯 What's Included

### Modern Features
- ✅ **CSS Animations**: Smooth, responsive interface
- ✅ **Real-time Detection**: Instant phishing analysis
- ✅ **Mobile-Friendly**: Responsive design for all devices
- ✅ **Auto-Training**: ML model trains automatically if needed
- ✅ **Concurrent Servers**: Frontend and backend run together

### No Longer Included
- ❌ **Three.js**: Removed heavy 3D graphics library
- ❌ **WebGL**: Removed complex 3D animations
- ❌ **Heavy Dependencies**: Streamlined for performance

## 🛠️ Development Commands

From the main project directory:

```bash
# Start full-stack (frontend + backend)
npm start

# Start only React frontend
npm run frontend

# Start only Flask backend
npm run backend

# Train ML model manually
npm run backend:train

# Build for production
npm run build

# Run linting
npm run lint
```

## 🔧 Troubleshooting

### Common Issues

**Port already in use:**
- Kill processes on ports 3000 and 5000
- Or change ports in the configuration

**Dependencies missing:**
```bash
# From the main project directory
npm install
```

**Model training fails:**
- Check Python dependencies: `pip install -r requirements.txt`
- Ensure dataset exists: `project/data/phishing_sites_url.csv`

**React build fails:**
- Update Node.js to version 16+
- Clear npm cache: `npm cache clean --force`

### Getting Help

1. Check the full [README.md](README.md) for detailed documentation
2. Review the [project structure](#project-structure) below
3. Check log files in the `logs/` directory

## 📁 Project Structure

```
phishing-domain/
├── src/                     # React components and logic
├── static/                  # Flask static files (fallback)
├── templates/               # Flask HTML templates (fallback)
├── model/                   # Trained ML models
├── logs/                    # Application logs
├── package.json             # Node.js dependencies & scripts
├── start-backend.js         # Smart backend startup script
├── start-fullstack.*        # Full-stack startup scripts
├── app.py                   # Flask backend server
├── train.py                 # ML model training
└── README.md                # Full documentation
```

## 🎨 UI Features

The modern React interface includes:
- **Gradient Backgrounds**: Beautiful CSS animations replace heavy 3D graphics
- **Smooth Transitions**: Performant CSS-based animations
- **Responsive Layout**: Works perfectly on mobile, tablet, and desktop
- **Accessibility**: WCAG compliant with keyboard navigation
- **Fast Loading**: Optimized bundle size without Three.js overhead

---

**Ready to detect phishing websites with AI? Run `start-fullstack.bat` and you're good to go! 🛡️**
