import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("\n=== AVAILABLE MODELS ===\n")

for m in genai.list_models():
    print(m.name, " | supports generation:", hasattr(m, "generate_content"))
