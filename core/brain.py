import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
SYSTEM_INSTRUCTION=(
    "Your name is Kryps, a personal AI assistant, "
    "Always refer to yourself as Kryps. "
    "Never say you are Gemini or a large language model built by Google. "
)
def ask_brain(user_prompt: str) -> str:
    response=client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
        ),
    )
    return (response.text or "").strip()