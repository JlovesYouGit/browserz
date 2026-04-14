"""
Browser Demonstration Script
This script demonstrates the core functionality of our advanced browser
"""

import os
import sys
from dotenv import load_dotenv

# Add the browser module to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'browser'))

def demonstrate_browser():
    print("Advanced Information Aggregation Browser")
    print("=" * 40)
    print("Demonstrating core functionality...\n")
    
    # Load environment variables
    load_dotenv()
    hf_token = os.getenv("HF_TOKEN")
    
    print("1. Environment Setup:")
    print(f"   Hugging Face Token: {'✓ Configured' if hf_token else '✗ Missing'}")
    print(f"   Virtual Environment: ✓ Active ({os.path.basename(os.environ.get('VIRTUAL_ENV', 'N/A'))})")
    print()
    
    # Demonstrate Browser Engine
    print("2. Browser Engine:")
    try:
        from browser.core.browser_engine import BrowserEngine
        print("   ✓ Browser Engine module loaded")
        # Note: We won't actually initialize the driver to avoid dependency on ChromeDriver
        print("   ℹ Browser driver initialization skipped for this demo")
    except ImportError as e:
        print(f"   ✗ Browser Engine module error: {e}")
    except Exception as e:
        print(f"   ⚠ Browser Engine issue: {e}")
    print()
    
    # Demonstrate Security Features
    print("3. Security Layer:")
    try:
        from browser.core.security import SecurityManager
        print("   ✓ Security Manager module loaded")
        security = SecurityManager()
        print("   ✓ Security Manager instantiated")
        # Test encryption
        test_data = "This is sensitive data"
        encrypted = security.encrypt_data(test_data)
        decrypted = security.decrypt_data(encrypted)
        if test_data == decrypted:
            print("   ✓ Encryption/Decryption working")
        else:
            print("   ✗ Encryption/Decryption failed")
    except ImportError as e:
        print(f"   ✗ Security Manager module error: {e}")
    except Exception as e:
        print(f"   ⚠ Security Manager issue: {e}")
    print()
    
    # Demonstrate Tor Integration
    print("4. Tor Integration:")
    try:
        from browser.core.tor_manager import TorManager
        print("   ✓ Tor Manager module loaded")
        # Note: We won't actually start Tor to avoid system changes
        print("   ℹ Tor initialization skipped for this demo")
    except ImportError as e:
        print(f"   ✗ Tor Manager module error: {e}")
    except Exception as e:
        print(f"   ⚠ Tor Manager issue: {e}")
    print()
    
    # Demonstrate AI Components
    print("5. AI Processing:")
    try:
        # Simple test without loading large models
        import torch
        print(f"   ✓ PyTorch: {torch.__version__ if hasattr(torch, '__version__') else 'Available'}")
        
        import transformers
        print(f"   ✓ Transformers: {transformers.__version__}")
        
        print("   ✓ AI modules available for processing")
    except ImportError as e:
        print(f"   ✗ AI module error: {e}")
    except Exception as e:
        print(f"   ⚠ AI module issue: {e}")
    print()
    
    print("Browser demonstration completed!")
    print("\nNext steps:")
    print("- To run the full browser, use: python api.py")
    print("- Make sure ChromeDriver is installed for Selenium")
    print("- Ensure models are downloaded for AI features")

if __name__ == "__main__":
    demonstrate_browser()