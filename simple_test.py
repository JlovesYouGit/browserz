"""
Simple test script to verify that the browser environment is properly set up
"""

import os
from dotenv import load_dotenv
import torch
import transformers

def test_environment():
    print("Testing Browser Environment Setup")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    hf_token = os.getenv("HF_TOKEN")
    if hf_token:
        print("✓ Hugging Face token found")
    else:
        print("✗ Hugging Face token not found")
    
    # Test PyTorch
    try:
        torch_version = torch.__version__
        print(f"✓ PyTorch version: {torch_version}")
        # Test basic PyTorch functionality
        x = torch.tensor([1, 2, 3])
        y = torch.tensor([4, 5, 6])
        z = x + y
        print(f"✓ PyTorch basic operation: {z}")
    except Exception as e:
        print(f"✗ PyTorch error: {e}")
    
    # Test Transformers
    try:
        transformers_version = transformers.__version__
        print(f"✓ Transformers version: {transformers_version}")
    except Exception as e:
        print(f"✗ Transformers error: {e}")
    
    print("\nEnvironment test completed!")

if __name__ == "__main__":
    test_environment()