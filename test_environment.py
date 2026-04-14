"""
Test script to verify that the browser environment is properly set up
"""

import os
from dotenv import load_dotenv
import torch
import transformers
from transformers import pipeline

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
    except Exception as e:
        print(f"✗ PyTorch error: {e}")
    
    # Test Transformers
    try:
        transformers_version = transformers.__version__
        print(f"✓ Transformers version: {transformers_version}")
    except Exception as e:
        print(f"✗ Transformers error: {e}")
    
    # Test if we can load a simple model (this will use the local model if available)
    try:
        # This is a lightweight test that doesn't require downloading large models
        pipe = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")
        result = pipe("I love this browser project!")
        print(f"✓ Hugging Face pipeline test: {result[0]['label']} ({result[0]['score']:.2f})")
    except Exception as e:
        print(f"⚠ Hugging Face pipeline test skipped: {e}")
        print("  This is normal if you haven't downloaded models yet")
    
    print("\nEnvironment test completed!")

if __name__ == "__main__":
    test_environment()