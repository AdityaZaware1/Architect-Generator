from dotenv import load_dotenv
import os

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

model = "mistral-small"
embeddings = "all-MiniLM-L6-v2"