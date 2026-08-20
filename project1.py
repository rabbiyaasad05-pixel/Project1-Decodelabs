print("Chatbox:Hello! I am your AI chatbox.")
print("type 'bye' or 'exist' to end the chat.")
while True :
    user=input("You: ").lower()
    if user =="hello" or user=="hi":
        print("Chatbox: Hello! How are you?")
    elif user=="how are you":
        print("Chatbox: I am doing great! Thanks for asking.")
    elif user=="what is your name":
        print("Chatbox:my name is rulebox.")
    elif user=="what can you do":
        print("Chatbox: I can respond to simple predefined questions.")
    elif user=="thankyou" or user =="thanks":
        print("Chatbox:you are welcome!")
    elif user=="bye" or user=="exist":
        print("Chatbox:Goodbye!have a great day!")
        break
    else:
        print("Chatbox:Sorry,I dont understand that.")