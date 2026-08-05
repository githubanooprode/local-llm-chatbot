import ollama

client = ollama.Client()

def chat(conversation):
    response = client.chat(
        model="qwen3:4b",
        messages=conversation
    )
    return response
    