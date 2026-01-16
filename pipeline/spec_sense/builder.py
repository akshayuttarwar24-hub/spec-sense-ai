from llm.prompts import generate_prompt

def build_prompt(user_input: str) -> str:
    return generate_prompt(user_input)