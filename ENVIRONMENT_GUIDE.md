# Browser Environment Setup Guide

## Overview
This document explains how to use the properly configured Python interpreter environment for our advanced information aggregation browser.

## Environment Setup

### Virtual Environment
The browser uses a dedicated virtual environment to avoid conflicts with system packages:

- **Location**: `browser_env/` directory
- **Activation**: 
  ```bash
  # Windows
  browser_env\Scripts\activate
  
  # macOS/Linux
  source browser_env/bin/activate
  ```

### Key Dependencies
All required packages have been installed in the virtual environment:

1. **Web Automation**: Selenium 4.15.0
2. **AI Processing**: 
   - Transformers 4.34.0
   - PyTorch 2.1.0
   - Tokenizers 0.14.0
3. **Web Framework**: FastAPI 0.104.1
4. **Security**: Cryptography 41.0.7
5. **Privacy**: Stem 1.8.2 (Tor integration)

### Environment Variables
The `.env` file contains important configuration:

- **HF_TOKEN**: Hugging Face access token for AI models
- **TOR_ENABLED**: Enable/disable Tor integration
- **BROWSER_DEBUG**: Enable/disable debug mode

## Testing the Environment

### Core Components Test
Run the browser test to verify all components:
```bash
python browser_test.py
```

### Simple Module Test
Verify individual modules can be imported:
```bash
python simple_test.py
```

## Running the Browser

### Main API Server
Start the browser's API server:
```bash
python api.py
```

### Browser Components
The browser is organized into modular components:

1. **Browser Engine** (`browser/core/browser_engine.py`): Web automation and navigation
2. **Security Manager** (`browser/core/security.py`): Encryption and security features
3. **Tor Manager** (`browser/core/tor_manager.py`): Privacy and anonymous browsing
4. **AI Processor** (`browser/ai/`): Information processing and analysis

## Troubleshooting

### Common Issues

1. **Import Errors**: If you see import errors, try reinstalling the problematic package:
   ```bash
   pip install --force-reinstall package_name==version
   ```

2. **Missing ChromeDriver**: Selenium requires ChromeDriver for browser automation. Download from:
   https://chromedriver.chromium.org/

3. **Tor Issues**: Ensure Tor is installed on your system if using privacy features.

### Verifying Installation
Check that all packages are properly installed:
```bash
pip list
```

## Next Steps

1. Run the demonstration: `python demo.py`
2. Start the API server: `python api.py`
3. Access the browser interface through the web API
4. For development, modify files in the `browser/` directory

## Development Notes

- All new code should be developed within the virtual environment
- Use `pip` to install additional packages as needed
- Keep the virtual environment isolated from system Python
- Regularly test core functionality after making changes