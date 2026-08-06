from chatbot import chat
from config import SYSTEM_PROMPT


assistant_response = ""

#so basically conversation variable communicate user and model
#discussion to chatbot.py and back to app.py.
conversation = []

#This is the system message which is sent to model to set the 
#context of the conversation.

conversation.append(
    {
    "role": "system", 
    "content": SYSTEM_PROMPT
    }
)

while True:

    question = input("\nEnter your question? : ")

    if question == "exit":
        print("Goodbye!")
        break
#Here question from user is get stored in conversation variable
#and sending whole conversation with previous responses to 
#chatbot.py to get response from model.

    conversation.append(
        {
        "role": "user", 
        "content": question
        }
    )

#You get the response from model and store it in 
#response variable.


    response = chat(conversation)
    for chunk in response:
        print(chunk.message.content, end="", flush=True)
        assistant_response += chunk.message.content

#Final response is stored in conversation variable to 
#keep track of the whole conversation.

    conversation.append(
        {
        "role": "assistant", 
        "content": assistant_response
        }
    )