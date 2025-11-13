import os
from dotenv import load_dotenv
import google.generativeai as genai

def check_available_models():
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in environment variables.")
        return
    
    genai.configure(api_key=api_key)
    
    print("Available Gemini models:")
    print("-" * 40)
    
    try:
        models = genai.list_models()
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                print(f"Model: {model.name}")
                print(f"Display Name: {model.display_name}")
                print(f"Description: {model.description}")
                print("-" * 40)
    except Exception as e:
        print(f"Error listing models: {e}")

if __name__ == "__main__":
    check_available_models()
