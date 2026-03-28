from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key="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")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "What is Langgraph?"}],
)

print(response.choices[0].message.content)