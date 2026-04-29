
from app.llm.mistral import generate_response

from app.prompts.architect_prompt import build_prompt


def generate_architecture(user_input: str, context: str = ""):
    prompt = build_prompt(user_input, context)
    response = generate_response(prompt)
    return response