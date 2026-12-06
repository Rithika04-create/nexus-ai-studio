from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.prompts import PROMPTS, PERSONAS

def test_prompt_count():
    assert len(PROMPTS) == 20

def test_persona_count():
    assert len(PERSONAS) == 5

def test_prompt_shape():
    assert all({'id','title','category','prompt','description','emoji'} <= set(p) for p in PROMPTS)