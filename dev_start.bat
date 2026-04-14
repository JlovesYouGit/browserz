@echo off
REM Advanced Browser Development Startup Script

echo Advanced Information Aggregation Browser - Development Mode
echo ==========================================================
echo.

REM Check if we're in the virtual environment
if not defined VIRTUAL_ENV (
    echo Activating Python virtual environment...
    call browser_env\Scripts\activate.bat
    if errorlevel 1 (
        echo ✗ Failed to activate virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment activated
) else (
    echo ✓ Already in virtual environment
)

echo.
echo Starting API server in background...
start "API Server" /min cmd /c "python api.py"

echo.
echo Waiting for API server to start...
timeout /t 5 /nobreak >nul

echo.
echo Starting Electron application...
npm start

echo.
echo Shutdown complete