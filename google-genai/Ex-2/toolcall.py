from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

search_tool = types.Tool(
    google_search=types.GoogleSearch()
)

response = client.models.generate_content(
        model='gemini-3.5-flash',
        contents = "who won IPL in 2026",
        config=types.GenerateContentConfig(
            tools=[search_tool]
        )
    )

print("response is: ",response.text)

""" 
--------with tool------------
response is:  **Royal Challengers Bengaluru (RCB)** won the IPL in 2026. 

# They defeated the **Gujarat Titans (GT)** by 5 wickets in the final to claim their second consecutive IPL trophy. Gujarat Titans batted first and set a target of 155/8, which RCB successfully chased down in 18 overs by reaching 161/5.
# (Agents) PS D:\Agents\google-genai> uv run .\Ex-2\toolcall.py
# response is:  As of now, the **2026 IPL (Indian Premier League) season has not taken place yet**, so a winner has not been determined. 

---------without tool--------
For reference, here are the winners of the most recent IPL seasons:
* **2024:** Kolkata Knight Riders (KKR)
* **2023:** Chennai Super Kings (CSK)
* **2022:** Gujarat Titans (GT)
"""