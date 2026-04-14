import subprocess
import sys
import os

def install_dependencies():
    """Install required dependencies"""
    print("Installing browser dependencies...")
    
    # Read requirements from requirements.txt
    requirements_file = "requirements.txt"
    
    if not os.path.exists(requirements_file):
        print(f"Error: {requirements_file} not found!")
        return False
        
    try:
        # Install requirements using pip
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", requirements_file
        ])
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False

def setup_virtual_environment():
    """Set up a virtual environment"""
    print("Setting up virtual environment...")
    
    try:
        # Create virtual environment
        subprocess.check_call([
            sys.executable, "-m", "venv", "venv"
        ])
        print("Virtual environment created successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error creating virtual environment: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False

def download_models():
    """Download required AI models"""
    print("Downloading AI models...")
    
    try:
        # Import here to ensure dependencies are installed
        from browser.config.settings import settings
        from transformers import AutoTokenizer, AutoModelForCausalLM
        
        # Download default model
        print(f"Downloading {settings.DEFAULT_MODEL}...")
        tokenizer = AutoTokenizer.from_pretrained(settings.DEFAULT_MODEL)
        model = AutoModelForCausalLM.from_pretrained(settings.DEFAULT_MODEL)
        
        # Save model locally
        model_path = os.path.join(settings.MODELS_DIR, settings.DEFAULT_MODEL.replace("/", "_"))
        os.makedirs(model_path, exist_ok=True)
        tokenizer.save_pretrained(model_path)
        model.save_pretrained(model_path)
        
        print("Models downloaded successfully!")
        return True
    except Exception as e:
        print(f"Error downloading models: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    directories = [
        "logs",
        "cache",
        "models",
        "extensions"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")

if __name__ == "__main__":
    print("Setting up Advanced Information Aggregation Browser...")
    
    # Create directories
    create_directories()
    
    # Setup virtual environment
    if setup_virtual_environment():
        print("Virtual environment setup complete!")
    else:
        print("Virtual environment setup failed!")
        
    # Install dependencies
    if install_dependencies():
        print("Dependency installation complete!")
    else:
        print("Dependency installation failed!")
        
    # Download models
    if download_models():
        print("Model download complete!")
    else:
        print("Model download failed or skipped!")
        
    print("\nSetup complete! To run the browser:")
    print("1. Activate virtual environment: source venv/bin/activate (Linux/Mac) or venv\\Scripts\\activate (Windows)")
    print("2. Run: python -m browser.main")