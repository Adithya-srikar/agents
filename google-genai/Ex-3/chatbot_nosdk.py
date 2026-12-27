from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()
client = genai.Client()

print("L to exit")

chat=[]
userinput=input("Type your message :")


while userinput!="L":
    chat.append({"role": "user", "parts": [{"text": userinput}]})
    systemoutput=client.models.generate_content(
        contents= chat,
        model="gemini-3.5-flash-lite",
        config= types.GenerateContentConfig(
            system_instruction="answer in one line,50-30 characters max"
        )
    )
    chat.append({"role": "model", "parts": [{"text": systemoutput.text}]})

    print("Friday : ", systemoutput.text)
    userinput=input("User : ")

print(chat)