# How to Run the Advanced Information Aggregation Browser

## Prerequisites

Before running the browser, ensure you have:
- Python 3.8 or higher installed
- pip package manager
- Git (for cloning the repository)

## Installation Steps

### 1. Clone the Repository
```bash
git clone <repository-url>
cd browserz
```

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create a `.env` file in the root directory with your Hugging Face token:
```
HF_TOKEN=your_hugging_face_token_here
```

## Running the Browser

### Method 1: Command Line Interface
```bash
python -m browser.main
```

### Method 2: Web API Interface
```bash
# Start the API server
python api.py

# Access the web interface at:
# http://localhost:8000

# Or use the HTML frontend:
# Open frontend.html in a web browser
```

## Using the Browser

### Basic Research
1. Start the browser using one of the methods above
2. Enter a research query in the search box
3. The browser will:
   - Process your query using AI
   - Conduct research on relevant topics
   - Synthesize findings into a comprehensive summary
   - Present results with credibility scores

### Secure Browsing
1. Switch to "Browse" mode
2. Enter a URL to visit
3. The browser will:
   - Navigate to the site through Tor (if enabled)
   - Extract relevant content
   - Verify source credibility
   - Filter out noise and advertisements
   - Register content on the blockchain

## Extension Development

To create a new extension:

1. Create a new directory in `extensions/`
2. Create a `manifest.json` file:
```json
{
  "name": "extension_name",
  "version": "1.0.0",
  "description": "Extension description",
  "main": "main.py"
}
```

3. Implement functionality in `main.py`:
```python
# Plugin interface functions
def init():
    """Initialize the plugin"""
    pass

def your_function_name(parameters):
    """Your custom functionality"""
    pass
```

4. The extension will be automatically discovered and loaded

## Troubleshooting

### Common Issues

1. **Missing Dependencies**
   - Run `pip install -r requirements.txt` again
   - Ensure virtual environment is activated

2. **Hugging Face Token Issues**
   - Verify your HF_TOKEN in the .env file
   - Check token permissions at https://huggingface.co/settings/tokens

3. **Tor Connection Problems**
   - Ensure Tor is installed on your system
   - Check if port 9050 is available

4. **Model Download Failures**
   - Check internet connection
   - Ensure sufficient disk space
   - Verify Hugging Face token permissions

### Getting Help

For issues not covered in this guide:
1. Check the documentation in `DOCUMENTATION.md`
2. Review error messages in the `logs/` directory
3. Submit an issue to the project repository

## Advanced Configuration

### Environment Variables
- `HF_TOKEN`: Hugging Face API token
- `BROWSER_DEBUG`: Enable debug logging (true/false)
- `TOR_ENABLED`: Enable Tor integration (true/false)
- `ENCRYPTION_KEY`: Custom encryption key (optional)

### Model Configuration
Modify `browser/config/settings.py` to:
- Change default AI models
- Adjust model parameters
- Configure caching settings

## Performance Considerations

- Initial model downloads may take significant time
- AI processing requires substantial RAM (8GB+ recommended)
- Tor browsing may be slower than regular browsing
- Blockchain operations require network connectivity

## Privacy & Security

- All AI processing happens locally
- No data is sent to external servers
- Tor provides anonymous browsing
- Encryption protects stored data
- Blockchain registration is optional