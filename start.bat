@echo off
echo.
echo ========================================
echo  🛡️ Phishing Domain - Security System
echo ========================================
echo.
echo Initializing AI-powered phishing detection...
echo.

REM Check if model exists
if not exist "model\model.joblib" (
    echo 🤖 Training machine learning model...
    py train.py
    if errorlevel 1 (
        echo ❌ Model training failed!
        pause
        exit /b 1
    )
    echo.
) else (
    echo ✅ Model already trained and ready!
)

echo 🚀 Starting Flask server...
echo.
echo 📱 The application will be available at:
echo    👉 http://localhost:5000
echo.
echo 💡 Press Ctrl+C to stop the server
echo.

REM Start the Flask application
py app.py
