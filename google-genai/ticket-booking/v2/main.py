from datetime import date
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import book_tickets, cancel_booking, search_shows

load_dotenv()

TOOLS = {"search_shows": search_shows, "book_tickets": book_tickets, "cancel_booking": cancel_booking}
SYSTEM_PROMPT = (Path(__file__).parent / "system.md").read_text(encoding="utf-8")


def run_tool(call):
    print(f"  [tool] {call.name}({call.args})")
    try:
        result = TOOLS[call.name](**call.args)
    except Exception as e:
        result = {"error": f"{type(e).__name__}: {e}"}
    return types.Part(function_response=types.FunctionResponse(
        id=call.id, name=call.name, response=result))


def ask(chat, message):
    response = chat.send_message(message)
    for _ in range(5):
        if not response.function_calls:
            return response.text
        response = chat.send_message([run_tool(call) for call in response.function_calls])
    raise RuntimeError("Too many tool calls, stopping")


if __name__ == "__main__":
    client = genai.Client()
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=f"{SYSTEM_PROMPT}\nToday is {date.today()}.",
            tools=list(TOOLS.values()),
            automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
        ),
    )
    while (user := input("You: ")).strip().lower() != "exit":
        if user.strip():
            print("Agent:", ask(chat, user))