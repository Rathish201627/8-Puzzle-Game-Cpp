@echo off
REM ========================================
REM 8-Puzzle Web App Runner
REM ========================================

echo.
echo ========================================
echo   STARTING 8-PUZZLE WEB APP
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed!
    echo Please run install.bat first
    pause
    exit /b 1
)

REM Check if in correct directory
if not exist "app.py" (
    echo ERROR: app.py not found!
    echo Please run this script from the web_app folder
    pause
    exit /b 1
)

REM Run the app
echo Starting Streamlit app...
echo.
echo The app will open in your browser automatically.
echo If not, open: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

python -m streamlit run app.py

pause
