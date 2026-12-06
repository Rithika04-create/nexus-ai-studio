import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Initialize Gemini
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.8-flash"

def generate_summary(text: str, summary_length: str = "Medium") -> str:
    """Generate an AI-powered document summary."""

    if not text or not text.strip():
        raise ValueError("Please enter text to summarize.")

    instructions = {
        "Short": "Summarize in 3-5 concise bullet points.",
        "Medium": "Create a balanced summary with key points.",
        "Detailed": "Create a detailed summary with headings and important information."
    }

    if summary_length not in instructions:
        summary_length = "Medium"

    prompt = f"""
    You are an expert AI text summarization assistant.

    Task: {instructions[summary_length]}

    Maintain factual accuracy.
    Do not invent information.

    DOCUMENT:
    {text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()