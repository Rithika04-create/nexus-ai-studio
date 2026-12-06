import json
from pathlib import Path
from src.prompt_library import PROMPT_CATALOG, PERSONAS

def test_twenty_prompt_templates():
    assert len(PROMPT_CATALOG) == 20
    assert len({p["id"] for p in PROMPT_CATALOG}) == 20

def test_five_personas():
    assert len(PERSONAS) == 5

def test_templates_have_content():
    assert all(p["name"] and p["template"] for p in PROMPT_CATALOG)