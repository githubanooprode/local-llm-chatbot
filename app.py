from chatbot import chat

#so basically conversation variable communicate user and model
#discussion to chatbot.py and back to app.py.
conversation = []

while True:
    question = input("Enter your qustion?")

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


#Final response is stored in conversation variable to 
#keep track of the whole conversation.


    conversation.append(
        {
        "role": "assistant", 
        "content": response.message.content
        }
    )

    print (response.message.content)       