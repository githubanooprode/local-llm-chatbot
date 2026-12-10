from chatbot import chat
from config import SYSTEM_PROMPT, MAX_HISTORY

# The conversation list carries the whole discussion between the user and
# the model. It is sent to chatbot.py on every turn so the model "remembers"
# earlier messages (conversation memory).
conversation = [
    # The system message sets the context and personality of the assistant.
    {"role": "system", "content": SYSTEM_PROMPT}
]


def trim_history(messages, max_messages):
    """Keep the system prompt plus the last `max_messages` messages so the
    conversation never grows beyond the model's context window."""
    system, rest = messages[:1], messages[1:]
    return system + rest[-max_messages:]


while True:
    question = input("\nEnter your question? : ").strip()

    if question.lower() in ("exit", "quit"):
        print("Goodbye!")
        break
    if not question:
        continue

    # Store the user's question in the conversation.
    conversation.append({"role": "user", "content": question})
    conversation = trim_history(conversation, MAX_HISTORY)

    # Stream the answer chunk by chunk and build the full response.
    # Reset for every turn so each answer is stored on its own.
    assistant_response = ""
    for chunk in chat(conversation):
        print(chunk.message.content, end="", flush=True)
        assistant_response += chunk.message.content
    print()

    # Store the final answer so the model keeps track of the conversation.
    conversation.append({"role": "assistant", "content": assistant_response})
