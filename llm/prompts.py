from pathlib import Path
from util import load_file  
from .csvdata import USER_PROFILE, PRODUCT_CATALOG

PROMPT_DIR = Path(__file__).parent / "prompt"

def load_prompt(file_name: str) -> str:
    return load_file(PROMPT_DIR / file_name)

PROMPT = load_prompt("specsenseprompt.md")


def generate_prompt(user_input: str) -> str:
    try:
        full_prompt = f"{PROMPT}\n\nUser Input:\n{user_input.strip()}\n\nUser Profile:\n{USER_PROFILE.to_string(index=False)}\n\nProduct Catalog:\n{PRODUCT_CATALOG.to_string(index=False)}"
        return full_prompt
    except Exception as e:
        print(f"Error generating prompt: {e}")
        return ""  # Return an empty string or handle the error as needed   

