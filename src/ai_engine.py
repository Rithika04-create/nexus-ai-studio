import os
import streamlit as st

DEMO_RESPONSES = {
    "blog": "## The Future of Intelligent Creativity\n\nArtificial intelligence is changing how people turn ideas into useful work. The strongest tools do not replace human imagination; they help people explore, refine and communicate ideas more effectively.\n\n### Key perspectives\n- **Start with a clear goal:** define the audience and desired outcome.\n- **Iterate with intention:** review, refine and validate generated content.\n- **Keep humans in control:** use AI as a collaborator, not an unquestioned source.\n\n*Demo response — add your Gemini API key to enable live generation.*",
    "email": "Subject: Following Up on Our Discussion\n\nHello,\n\nI hope you are doing well. I wanted to follow up on our recent discussion and share the next steps. Please let me know a convenient time to connect.\n\nBest regards",
    "code": "```python\ndef greet(name: str) -> str:\n    return f'Hello, {name}!'\n\nprint(greet('NEXUS'))\n```\n\n**Explanation:** This function accepts a name and returns a personalized greeting.",
    "default": "## NEXUS Demo Output\n\nYour request has been received. This is a sample response so you can explore the interface before configuring the Gemini API.\n\n**To enable live AI:** add `GEMINI_API_KEY` to your `.env` file and restart Streamlit."
}

def get_api_key():
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key:
        try:
            key = st.secrets.get("GEMINI_API_KEY", "").strip()
        except Exception:
            key = ""
    return key

def is_demo_mode():
    return not bool(get_api_key())

def generate_response(prompt: str, temperature: float = 0.7) -> str:
    key = get_api_key()
    if not key:
        low = prompt.lower()
        if "blog" in low: return DEMO_RESPONSES["blog"]
        if "email" in low: return DEMO_RESPONSES["email"]
        if "code" in low or "python" in low: return DEMO_RESPONSES["code"]
        return DEMO_RESPONSES["default"]
    try:
        from google import genai
        from google.genai import types
        client = genai.Client(api_key=key)
        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=float(temperature),
                max_output_tokens=2048,
            ),
        )
        text = getattr(response, "text", None)
        return text.strip() if text else "The model returned an empty response. Please try again."
    except Exception as exc:
        return f"**Gemini connection error:** {exc}\n\nCheck your API key, internet connection and model access, then try again."

def summarize_text(text: str, style: str = "Bullet points") -> str:
    prompt = f"Summarize the following text as {style}. Preserve the important facts and do not invent details:\n\n{text}"
    return generate_response(prompt, 0.3)