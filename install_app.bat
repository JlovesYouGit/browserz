@echo off
REM Advanced Browser Installation Script for Windows

echo Advanced Information Aggregation Browser - Installation
echo ======================================================
echo.

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ✗ Node.js is not installed
    echo Please download and install Node.js from https://nodejs.org/
    echo Then run this script again
    pause
    exit /b 1
)

echo ✓ Node.js is installed
node --version

echo.
echo Installing Electron dependencies...
npm install

if %errorlevel% neq 0 (
    echo ✗ Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Building the application...
npm run build

if %errorlevel% neq 0 (
    echo ✗ Failed to build the application
    pause
    exit /b 1
)

echo.
echo Creating Windows installer...
npm run dist

if %errorlevel% neq 0 (
    echo ✗ Failed to create installer
    pause
    exit /b 1
)

echo.
echo ✓ Installation completed successfully!
echo The installer can be found in the 'dist' folder
echo.
echo To run the application during development:
echo npm start
echo.
pause