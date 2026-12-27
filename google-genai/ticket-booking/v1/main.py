from google import genai
from google.genai import types
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Optional
import json

load_dotenv()

class PlanSteps(BaseModel):
    step_name:str

class ExecuteTask(BaseModel):
    task_name: str
    action_performed: str
    summary: str
    simulated_data: Optional[str] = None

def callmodel(prompt,schema):
    response=chat.send_message(prompt, config=types.GenerateContentConfig(
        response_schema=schema,
        response_mime_type="application/json",
        system_instruction="Answer in 30 words"
    ))
    return response.text  

def plan_goal():
    Goal = "Book 2 tickets for Interstellar in Hyderabad tomorrow evening"
    plan_prompt= f"Goal: {Goal}. Break it into clear, numbered steps"
    plans=callmodel(plan_prompt,list[PlanSteps])
    plans = json.loads(plans)
    steps = [plan['step_name'].strip() for plan in plans if plan['step_name'].strip()]
    return steps

def execute_step(step):
    print("--------------------------------")
    action_prompt = f"Execute this task : {step}. Describe what you did and summarise the result.simulate the task if required"
    result = callmodel(action_prompt,ExecuteTask)
    result = json.loads(result)

    print("Task : ",result['task_name'])
    print("Action : ",result['action_performed'])
    print("Summary : ",result['summary'])
    if result['simulated_data']:
        print("Data : ",result['simulated_data'].strip())

def run_agent():
    steps = plan_goal()
    for step in steps:
        print(step)
        execute_step(step)
    print("\n completed steps \n")


if __name__ == "__main__":
    client = genai.Client()
    model = "gemini-3.5-flash-lite"
    chat = client.chats.create(
        model=model

        )
    run_agent()
