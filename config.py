from dotenv import load_dotenv
import os

load_dotenv()

LANGSMITH_API_KEY = os.getenv('LANGSMITH_API_KEY')
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
UNSTRUCTURED_API_KEY = os.getenv('UNSTRUCTURED_API_KEY')