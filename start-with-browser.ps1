#!/usr/bin/env pwsh

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  🛡️ Phishing Security Detection System" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Flask server and opening browser..." -ForegroundColor Green
Write-Host ""

# Start Flask server in background
$flaskJob = Start-Job -ScriptBlock {
    Set-Location $using:PWD
    python app.py
}

Write-Host "⏳ Waiting for Flask server to start..." -ForegroundColor Yellow

# Wait a few seconds for server to fully start
Start-Sleep -Seconds 3

# Open browser
Write-Host "🌐 Opening browser..." -ForegroundColor Green
Start-Process "http://localhost:5000"

Write-Host ""
Write-Host "✅ Flask server started on: http://localhost:5000" -ForegroundColor Green
Write-Host "✅ Browser opened automatically" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Keep script running and show logs
try {
    # Show the job output
    Receive-Job $flaskJob -Wait
} finally {
    # Clean up job when script ends
    Remove-Job $flaskJob -Force -ErrorAction SilentlyContinue
}
