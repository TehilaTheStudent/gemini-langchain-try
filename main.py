import os
import ssl
import urllib3
import argparse
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

def create_llm(model_provider):
    """Create and return the appropriate LLM based on provider"""
    load_dotenv()
    
    # Disable SSL verification (use with caution)
    ssl._create_default_https_context = ssl._create_unverified_context
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    if model_provider == "gemini":
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            print("Error: GOOGLE_API_KEY not found in environment variables.")
            print("Please set your Google API key in the .env file or environment.")
            return None
        
        return ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=api_key,
            temperature=0.7
        )
    
    elif model_provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Error: OPENAI_API_KEY not found in environment variables.")
            print("Please set your OpenAI API key in the .env file or environment.")
            return None
        
        return ChatOpenAI(
            model="gpt-3.5-turbo",
            openai_api_key=api_key,
            temperature=0.7
        )
    
    else:
        print(f"Error: Unsupported model provider '{model_provider}'")
        print("Supported providers: gemini, openai")
        return None

def main():
    parser = argparse.ArgumentParser(description="LangChain Chat Bot with multiple model support")
    parser.add_argument("--model", choices=["gemini", "openai"], default="gemini", 
                       help="Choose the model provider (default: gemini)")
    args = parser.parse_args()
    
    llm = create_llm(args.model)
    if not llm:
        return
    
    print(f"LangChain + {args.model.title()} Chat Bot")
    print("Type 'quit' to exit\n")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        try:
            message = HumanMessage(content=user_input)
            response = llm.invoke([message])
            print(f"Gemini: {response.content}\n")
            
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()
