import os
from google import genai
from dotenv import load_dotenv

load_dotenv(r"D:\Agents\.env")
api = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)

prompt = input("enter your prompt :")
response = client.models.generate_content(
    model='gemini-3.5-flash',
    contents = prompt
)

print("response is: ",response.text)