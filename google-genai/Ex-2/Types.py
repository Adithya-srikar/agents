from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

#controlled prompt generation

prompt = input("enter your prompt :")
ask = input("g or s :")

if ask == 'g':
## ----------no stream ---------##
    response = client.models.generate_content(
        model='gemini-3.5-flash',
        contents = prompt,
        config=types.GenerateContentConfig(
            system_instruction= "your response should in be only 2 wordsin one line do not give additional words for any question",
            temperature= 0.2
        )
    )

    print("response is: ",response.text)

elif ask == 's':
    ## ----------stream ---------##
    response = client.models.generate_content_stream(
        model='gemini-3.5-flash',
        contents = prompt,
        config=types.GenerateContentConfig(
            system_instruction= "your response should in be only 2 wordsin one line do not give additional words for any question",
            temperature= 0.2
        )
    )

    for chunk in response:
        print(chunk.text,end="\n")
else:
    print("fuck ass is it that hard to select btw 2? s or g")