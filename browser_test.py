"""
Browser Core Functionality Test
This script tests the core components of our advanced browser
"""

import os
from dotenv import load_dotenv

def test_core_components():
    print("Testing Browser Core Components")
    print("=" * 35)
    
    # Load environment variables
    load_dotenv()
    hf_token = os.getenv("HF_TOKEN")
    
    # Test 1: Environment Variables
    print("1. Environment Variables:")
    if hf_token and hf_token.startswith("hf_"):
        print("   ✓ Hugging Face token is properly configured")
    else:
        print("   ✗ Hugging Face token is missing or invalid")
    
    # Test 2: Virtual Environment
    print("\n2. Virtual Environment:")
    venv_path = os.environ.get('VIRTUAL_ENV')
    if venv_path:
        print(f"   ✓ Virtual environment active: {os.path.basename(venv_path)}")
    else:
        print("   ✗ Not running in a virtual environment")
    
    # Test 3: Python Path
    print("\n3. Python Environment:")
    import sys
    print(f"   ✓ Python version: {sys.version.split()[0]}")
    print(f"   ✓ Python executable: {sys.executable}")
    
    # Test 4: Key Dependencies (import tests)
    print("\n4. Core Dependencies:")
    
    # Test Selenium
    try:
        import selenium
        print(f"   ✓ Selenium: {selenium.__version__}")
    except ImportError:
        print("   ✗ Selenium not found")
    except Exception as e:
        print(f"   ⚠ Selenium found but has issues: {e}")
    
    # Test FastAPI
    try:
        import fastapi
        print(f"   ✓ FastAPI: {fastapi.__version__}")
    except ImportError:
        print("   ✗ FastAPI not found")
    except Exception as e:
        print(f"   ⚠ FastAPI found but has issues: {e}")
    
    # Test BeautifulSoup
    try:
        import bs4
        print(f"   ✓ BeautifulSoup: {bs4.__version__}")
    except ImportError:
        print("   ✗ BeautifulSoup not found")
    except Exception as e:
        print(f"   ⚠ BeautifulSoup found but has issues: {e}")
    
    # Test Requests
    try:
        import requests
        print(f"   ✓ Requests: {requests.__version__}")
    except ImportError:
        print("   ✗ Requests not found")
    except Exception as e:
        print(f"   ⚠ Requests found but has issues: {e}")
    
    # Test Cryptography
    try:
        import cryptography
        print(f"   ✓ Cryptography: {cryptography.__version__}")
    except ImportError:
        print("   ✗ Cryptography not found")
    except Exception as e:
        print(f"   ⚠ Cryptography found but has issues: {e}")
    
    # Test Stem (Tor)
    try:
        import stem
        print(f"   ✓ Stem (Tor): {stem.__version__}")
    except ImportError:
        print("   ✗ Stem (Tor) not found")
    except Exception as e:
        print(f"   ⚠ Stem found but has issues: {e}")
    
    print("\nCore component test completed!")

if __name__ == "__main__":
    test_core_components()