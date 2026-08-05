import ollama


client = ollama.Client()

while True:
    question = input("Enter your qustion?")
    if question == "exit":
        print("Goodbye!")
        break

    response = client.chat(
        model="qwen3:4b",
        messages=[
        {"role": "user", "content": question},
        ]
    )

    print (response.message.content)            