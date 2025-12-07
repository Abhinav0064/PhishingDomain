#!/usr/bin/env pwsh

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " 🛡️  Phishing Domain - Security System" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Initializing AI-powered phishing detection..." -ForegroundColor Green
Write-Host ""

# Check if model exists
if (!(Test-Path "model\model.joblib")) {
    Write-Host "🤖 Training machine learning model..." -ForegroundColor Blue
    py train.py
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Model training failed!" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host ""
} else {
    Write-Host "✅ Model already trained and ready!" -ForegroundColor Green
}

Write-Host "🚀 Starting Flask server..." -ForegroundColor Blue
Write-Host ""
Write-Host "📱 The application will be available at:" -ForegroundColor Yellow
Write-Host "   👉 http://localhost:5000" -ForegroundColor White
Write-Host ""
Write-Host "💡 Press Ctrl+C to stop the server" -ForegroundColor Gray
Write-Host ""

# Start the Flask application
try {
    py app.py
} catch {
    Write-Host "❌ Failed to start the application: $_" -ForegroundColor Red
    Read-Host "Press Enter to exit"
}
