@echo off
REM ========================================
REM 8-Puzzle Web App Installation Script
REM ========================================

echo.
echo ========================================
echo   8-PUZZLE WEB APP INSTALLER
echo ========================================
echo.

REM Check if Python is installed
echo [1/4] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Python is not installed!
    echo.
    echo Please install Python from:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: Check "Add Python to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo Python found!
python --version
echo.

REM Upgrade pip
echo [2/4] Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install dependencies
echo [3/4] Installing Streamlit and NumPy...
python -m pip install streamlit numpy
echo.

REM Check installation
echo [4/4] Verifying installation...
python -m pip show streamlit >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Streamlit installation failed!
    echo Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   INSTALLATION SUCCESSFUL!
echo ========================================
echo.
echo To run the web app, use:
echo   streamlit run app.py
echo.
echo Or:
echo   python -m streamlit run app.py
echo.
pause
