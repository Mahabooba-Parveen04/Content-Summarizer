import google.generativeai as genai
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# Configure Gemini
GEMINI_API_KEY = "AIzaSyCucyHw-2O4IAnmlxN290HiAQ0SZLl-Vhk"
genai.configure(api_key=GEMINI_API_KEY)

app = FastAPI()

# Allow all frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class InputText(BaseModel):
    text: str
    mode: str

def generate(text, mode):
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompts = {
        "summary_short": f"Summarize this in 2 lines:\n{text}",
        "summary_medium": f"Summarize this in 4-5 lines:\n{text}",
        "summary_long": f"Give a detailed summary:\n{text}",
        "paraphrase": f"Paraphrase this text in simple English:\n{text}",
        "grammar": f"Correct grammar and rewrite this:\n{text}",
        "translate": f"Translate this to Tamil:\n{text}",
    }

    prompt = prompts.get(mode, text)

    try:
        response = model.generate_content(prompt)
        return response.text or "⚠ No output generated."
    except Exception as e:
        return f"⚠ Error: {str(e)}"

@app.post("/process")
def process(req: InputText):
    output = generate(req.text, req.mode)
    return {"output": output}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=5001)
