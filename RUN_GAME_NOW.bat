@echo off
title 8-Puzzle Game Runner
color 0A
echo ========================================
echo     COMPILING 8-PUZZLE GAME...
echo ========================================
g++ src/main.cpp -o 8puzzle_game.exe
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Compilation failed!
    echo Make sure MinGW/GCC is installed.
    pause
    exit /b
)
echo.
echo [SUCCESS] Compilation complete.
echo.
echo Starting game...
timeout /t 2 >nul
cls
8puzzle_game.exe
pause
