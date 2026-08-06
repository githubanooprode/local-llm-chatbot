import ollama
from config import MODEL_NAME


client = ollama.Client()

def chat(conversation):
    response = client.chat(
        model=MODEL_NAME,
        messages=conversation
    )
    return response
    