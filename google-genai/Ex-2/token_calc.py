from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

prompt = input("enter your prompt :")
response = client.models.generate_content(
    model='gemini-3.5-flash',
    contents = prompt
)

print("response is: ",response.text)

usage = response.usage_metadata
print("input tokens: ",usage.prompt_token_count)
print("thinking tokens: ",usage.thoughts_token_count or 0)
print("output tokens: ",usage.candidates_token_count or 0)
print("total tokens: ",usage.total_token_count)
