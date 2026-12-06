import os
import base64
from io import BytesIO
from pathlib import Path
from google.genai import types

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


# ============================================================
# GEMINI CLIENT
# ============================================================

@st.cache_resource
def get_client():
    key = os.getenv("GEMINI_API_KEY", "").strip()

    if not key:
        try:
            key = st.secrets.get("GEMINI_API_KEY", "").strip()
        except Exception:
            key = ""

    if not key:
        raise RuntimeError("Gemini API key is missing.")

    return genai.Client(
        api_key=key,
        http_options=types.HttpOptions(
            api_version="v1beta",
            timeout=120000
        )
    )
    
# ============================================================
# TEXT GENERATION
# ============================================================

def generate_image(prompt, aspect="1:1"):
    try:
        client = get_client()

        model = os.getenv(
            "GEMINI_IMAGE_MODEL",
            "gemini-3.1-flash-lite-image"
        ).strip()

        interaction = client.interactions.create(
            model=model,
            input=prompt,
            response_modalities=["image"]
        )

        generated = getattr(interaction, "output_image", None)

        if generated is None or not generated.data:
            raise RuntimeError(
                "Gemini completed without returning image data."
            )

        return base64.b64decode(generated.data)

    except Exception as exc:
        raise RuntimeError(
            f"Image generation failed: {exc}"
        ) from exc
    
# ============================================================
# IMAGE GENERATION - NANO BANANA
# ============================================================

def generate_image(prompt, aspect="1:1"):
    try:
        client = get_client()

        model = os.getenv(
            "GEMINI_IMAGE_MODEL",
            "gemini-3.1-flash-lite-image"
        ).strip()

        interaction = client.interactions.create(
            model=model,
            input=prompt,
            response_modalities=["image"]
        )

        generated = getattr(interaction, "output_image", None)

        if generated is None or not generated.data:
            raise RuntimeError("Gemini returned no image.")

        return base64.b64decode(generated.data)

    except Exception as exc:
        raise RuntimeError(
            f"Image generation failed: {exc}"
        ) from exc

# ============================================================
# VOICE GENERATION
# ============================================================

def make_speech(text, lang="en"):

    try:
        from gtts import gTTS

        buffer = BytesIO()

        gTTS(
            text=text,
            lang=lang,
            slow=False
        ).write_to_fp(buffer)

        return buffer.getvalue()

    except Exception as exc:
        raise RuntimeError(
            f"Voice generation failed. Check internet and language support: {exc}"
        ) from exc


# ============================================================
# DOCUMENT TEXT EXTRACTION
# ============================================================

def extract_text(uploaded):

    name = uploaded.name.lower()

    if name.endswith(".txt"):
        return uploaded.getvalue().decode(
            "utf-8",
            errors="replace"
        )

    if name.endswith(".pdf"):
        from pypdf import PdfReader

        reader = PdfReader(uploaded)

        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    if name.endswith(".docx"):
        from docx import Document

        document = Document(uploaded)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    raise ValueError(
        "Supported files: TXT, PDF and DOCX."
    )