from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

## chats.create method given by google instead of us storing it on the go
chat=client.chats.create(model='gemini-3.5-flash-lite')

print("L to exit")
userinput=input("Type your message :")

while userinput!='L':
    response = chat.send_message(userinput)
    print("Friday : ",response.text)
    userinput=input("User : ")

## get message history ones the convo ends
for message in chat.get_history():
    print(f"role - {message.role}")
    print(message.parts[0].text)