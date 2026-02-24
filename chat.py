import os
# used to store conversation history 
import json

# importing typing helpers for clarity 
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from anthropic import Anthropic

# store conversation history in file
HISTORY_PATH = "chat_history.json"

def loadHistory() -> List[Dict[str, Any]]:
    # load save chat history, if no file exist return empty list 
    if not os.path.exists(HISTORY_PATH):
        return []
    try:
        with open(HISTORY_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
    except Exception:
        pass
    return []

def saveHistory(messages: List[Dict[str, Any]]) -> None:
    # save conversation history 
    with open(HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)

def main():
    # load environment var from .env into process memory 
    load_dotenv()

    # Retrieve API from .env 
    apiKey = os.getenv("ANTHROPIC_API_KEY")

    # rETRIEVE MODEL FROM .ENV 
    model = os.getenv("ANTHROPIC_MODEL")

    # safety check - fail early if missin apikey 
    if not apiKey:
        raise ValueError("Missing Api key in .env file")
    if not model:
        raise ValueError("Missing model in .env file")

    # Create Anthropic client object using api key, this handles all api communication
    client = Anthropic(api_key=apiKey)

    # load previous conversation history -> if any
    messages = loadHistory()

    print("Claude CLI chat")
    print("Type /exit to quit \n")

    while True:
        # read user input from terminal
        userInput = input("you> ")

        # Exit condition
        if userInput.lower() == "/exit":
            print("Exiting chat........")
            break

        # Add user message to conversation history
        messages.append({
            "role": "user",
            "content": userInput
        })

        # Send full conversation history to model on every prompt
        # Why? model does not remeber previous call
        response = client.messages.create(
            model=model,
            max_tokens=400,
            messages=messages
        )

        # Extract the first text block from model's response
        assistant_reply = response.content[0].text

        # print response to terminal
        print(f"assistant> {assistant_reply}\n")

        # append model reply to history
        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        # save updated conversation
        saveHistory(messages)

# entry point
if __name__ == "__main__":
    main()