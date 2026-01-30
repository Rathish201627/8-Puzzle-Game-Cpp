@echo off
echo Compiling the game...
g++ src/main.cpp -o 8puzzle.exe
if %errorlevel% neq 0 (
    echo Error during compilation!
    pause
    exit /b
)
echo Compilation successful! Starting game...
cls
8puzzle.exe
pause
