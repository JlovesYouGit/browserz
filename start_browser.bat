@echo off
REM Browser Startup Script for Windows

echo Advanced Information Aggregation Browser
echo ========================================
echo.

REM Check if we're already in the virtual environment
if defined VIRTUAL_ENV (
    echo ✓ Already in virtual environment: %VIRTUAL_ENV%
) else (
    echo Activating virtual environment...
    call browser_env\Scripts\activate.bat
    if errorlevel 1 (
        echo ✗ Failed to activate virtual environment
        echo Please ensure browser_env directory exists
        pause
        exit /b 1
    )
    echo ✓ Virtual environment activated
)

echo.
echo Environment Status:
echo ==================
python browser_test.py

echo.
echo Starting Browser API Server...
echo =============================
echo Press Ctrl+C to stop the server
echo.
python api.py