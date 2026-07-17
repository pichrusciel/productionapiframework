import langchain
from dotenv import load_dotenv
import os

def check_env():
    load_dotenv()
    print(f"LangChain version: {langchain.__version__}")
    print(f"API Key found: {'Yes' if os.getenv('OPENAI_API_KEY') else 'No'}")

if __name__ == "__main__":
    check_env()