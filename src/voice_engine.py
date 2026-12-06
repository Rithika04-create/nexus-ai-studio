from io import BytesIO

def make_speech(text: str, lang: str = "en", slow: bool = False):
    """Create multilingual MP3 audio with gTTS. Requires internet access."""
    try:
        from gtts import gTTS
        buffer = BytesIO()
        gTTS(text=text, lang=lang, slow=slow).write_to_fp(buffer)
        buffer.seek(0)
        return buffer.read()
    except Exception:
        return None