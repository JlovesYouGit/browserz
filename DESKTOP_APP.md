# Desktop Application Setup

## Overview
This document explains how to set up and run the Advanced Information Aggregation Browser as a standalone desktop application on Windows using Electron.

## Prerequisites

1. **Node.js**: Download and install from [nodejs.org](https://nodejs.org/)
2. **Python Virtual Environment**: Already set up in `browser_env/`
3. **All Python dependencies**: Already installed

## Installation

### Automatic Installation
Run the installation script:
```
install_app.bat
```

This will:
1. Verify Node.js installation
2. Install Electron dependencies
3. Build the application
4. Create a Windows installer

### Manual Installation
1. Install Electron dependencies:
   ```
   npm install
   ```

2. Start the application in development mode:
   ```
   npm start
   ```

3. Build the application for distribution:
   ```
   npm run build
   ```

4. Create Windows installer:
   ```
   npm run dist
   ```

## Development

### Starting the Development Environment
Run the development startup script:
```
dev_start.bat
```

This will:
1. Activate the Python virtual environment
2. Start the API server in the background
3. Launch the Electron application

### Manual Development Start
1. Activate the virtual environment:
   ```
   browser_env\Scripts\activate
   ```

2. Start the API server:
   ```
   python api.py
   ```

3. In another terminal, start the Electron app:
   ```
   npm start
   ```

## Application Structure

- `main.js`: Main Electron process
- `preload.js`: Secure communication layer
- `frontend.html`: Application frontend
- `package.json`: Application configuration and dependencies

## Building for Distribution

To create a distributable package:
```
npm run dist
```

The installer will be created in the `dist/` folder.

## Troubleshooting

### Common Issues

1. **Node.js not found**: Install Node.js from https://nodejs.org/

2. **API server not starting**: 
   - Ensure the virtual environment is activated
   - Check that all Python dependencies are installed
   - Verify port 8000 is available

3. **Electron not starting**:
   - Run `npm install` to ensure dependencies are installed
   - Check Node.js version compatibility

### Logs
- API server logs: Visible in the terminal where it was started
- Electron logs: Visible in the terminal or Developer Tools (Ctrl+Shift+I)