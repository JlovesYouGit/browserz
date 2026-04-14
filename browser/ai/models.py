from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from huggingface_hub import login
import torch
from ..config.settings import settings
import os

class ModelManager:
    def __init__(self):
        # Login to Hugging Face with token
        if settings.HF_TOKEN:
            login(token=settings.HF_TOKEN)
        
        self.models = {}
        self.pipelines = {}
        
    def load_model(self, model_name, model_path=None):
        """Load a model from Hugging Face or local storage"""
        try:
            if model_path and os.path.exists(model_path):
                # Load from local storage
                tokenizer = AutoTokenizer.from_pretrained(model_path)
                model = AutoModelForCausalLM.from_pretrained(model_path)
            else:
                # Load from Hugging Face
                tokenizer = AutoTokenizer.from_pretrained(model_name)
                model = AutoModelForCausalLM.from_pretrained(model_name)
            
            # Store model
            self.models[model_name] = {
                'tokenizer': tokenizer,
                'model': model
            }
            
            print(f"Model {model_name} loaded successfully")
            return True
        except Exception as e:
            print(f"Error loading model {model_name}: {e}")
            return False
    
    def create_pipeline(self, model_name, task="text-generation"):
        """Create a pipeline for a loaded model"""
        if model_name not in self.models:
            if not self.load_model(model_name):
                return None
        
        try:
            model_data = self.models[model_name]
            pipe = pipeline(
                task,
                model=model_data['model'],
                tokenizer=model_data['tokenizer'],
                device=0 if torch.cuda.is_available() else -1
            )
            
            self.pipelines[model_name] = pipe
            print(f"Pipeline for {model_name} created successfully")
            return pipe
        except Exception as e:
            print(f"Error creating pipeline for {model_name}: {e}")
            return None
    
    def generate_text(self, model_name, prompt, max_length=100):
        """Generate text using a model pipeline"""
        if model_name not in self.pipelines:
            if not self.create_pipeline(model_name):
                return None
        
        try:
            pipe = self.pipelines[model_name]
            result = pipe(prompt, max_length=max_length, num_return_sequences=1)
            return result[0]['generated_text']
        except Exception as e:
            print(f"Error generating text with {model_name}: {e}")
            return None