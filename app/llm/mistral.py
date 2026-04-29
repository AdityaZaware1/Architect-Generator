
from mistralai import Mistral

from app.config import MISTRAL_API_KEY, model

client = Mistral(api_key=MISTRAL_API_KEY)

def generate_response(prompt: str) -> str:
    response = client.chat.complete(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content