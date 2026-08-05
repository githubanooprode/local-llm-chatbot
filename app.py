import ollama


client = ollama.Client()

conversation = []

while True:
    question = input("Enter your qustion?")
    
    conversation.append(
        {
        "role": "user", 
        "content": question
        }
    )

    if question == "exit":
        print("Goodbye!")
        break

    response = client.chat(
        model="qwen3:4b",
        messages=conversation

    )   

    conversation.append(
        {
        "role": "assistant", 
        "content": response.message.content
        }
    )

    print (response.message.content)         