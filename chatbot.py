import ollama
from config import MODEL_NAME, TEMPERATURE


client = ollama.Client()


def chat(conversation):
    """Send the conversation to the local model and yield the streamed
    response chunks (producer side of the producer-consumer pattern)."""
    response = client.chat(
        model=MODEL_NAME,
        messages=conversation,
        stream=True,
        options={"temperature": TEMPERATURE},
    )
    for chunk in response:
        yield chunk
