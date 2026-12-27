from google import genai
from pydantic import BaseModel
import enum 
from dotenv import load_dotenv

class LeadStage(enum.Enum):
    just_landed='Landed'
    active = 'Active'
    slot_booked = 'Booked'
    closed = 'Deal done'
    
class reply(BaseModel):
    user: str
    agent: str
    lead_stage: LeadStage

load_dotenv()
client = genai.Client()

prompt = input("what was the recent interaction with our sales agent : ")

response= client.models.generate_content(
    contents= prompt,
    model = 'gemini-3.5-flash-lite',
    config={
        "response_mime_type" : "application/json",
        "response_schema" : reply
    }
)

print(response.text)