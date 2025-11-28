import google.generativeai as genai
from autogen import AssistantAgent, UserProxyAgent
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Read API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Gemini summarize function
def gemini_summarize(text):
    model = genai.GenerativeModel("gemini-2.5-flash")  # UPDATED MODEL
    response = model.generate_content(f"Summarize this:\n{text}")
    return response.text

# Autogen assistant
assistant = AssistantAgent(
    name="summarizer_agent",
    system_message="You summarize content using Gemini."
)

# Disable docker to avoid errors
user = UserProxyAgent(
    name="user",
    code_execution_config={"use_docker": False}
)

# Run summary
def run_summary():
    print("=== Autogen + Gemini Summarizer ===")
    content = input("\nEnter content to summarize:\n")
    summary = gemini_summarize(content)
    print("\n--- SUMMARY ---\n")
    print(summary)

if __name__ == "__main__":
    run_summary()
