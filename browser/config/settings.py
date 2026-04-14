import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    # Hugging Face Token
    HF_TOKEN = os.getenv("HF_TOKEN", "")
    
    # Browser Settings
    BROWSER_DEBUG = os.getenv("BROWSER_DEBUG", "false").lower() == "true"
    TOR_ENABLED = os.getenv("TOR_ENABLED", "true").lower() == "true"
    
    # Security Settings
    ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY", "")
    
    # Model Settings
    DEFAULT_MODEL = "mistralai/Mistral-7B-v0.1"
    FALLBACK_MODEL = "google/flan-t5-base"
    
    # API Settings (for local models, no external APIs)
    USE_EXTERNAL_APIS = False
    
    # Directory Settings
    MODELS_DIR = "models/"
    EXTENSIONS_DIR = "extensions/"
    CACHE_DIR = "cache/"

settings = Settings()