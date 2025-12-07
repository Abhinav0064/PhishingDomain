@echo off
echo.
echo ========================================
echo   🛡️ Phishing Security Detection System
echo ========================================
echo.
echo Starting Flask server and opening browser...
echo.

REM Start Flask in background and open browser after delay
start /B python app.py

REM Wait 3 seconds for server to start
timeout /t 3 /nobreak >nul

REM Open browser
start http://localhost:5000

echo.
echo ✅ Flask server started on: http://localhost:5000
echo ✅ Browser opened automatically
echo.
echo Press Ctrl+C to stop the server
echo.

REM Keep the window open and show server logs
pause
