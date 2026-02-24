# import python built-in os
import os

from dotenv import load_dotenv
from anthropic import Anthropic

# loads values from .env file
load_dotenv()

# instantiate anthropic client obj and fetch api key from os
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# creating response obj and call message api, max_tokens limits the models prediction
response = client.messages.create(
    max_tokens=300,
    model="claude-sonnet-4-6",
    messages=[
        {"role": "user", "content": "Explain What an agent is in 3 bullet points."}
    ])

print(response.content[0].text)