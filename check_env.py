import os
from dotenv import load_dotenv

load_dotenv()
print("ENV KEY =", os.getenv("GEMINI_API_KEY"))
