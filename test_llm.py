from openai import OpenAI
import os
from dotenv import load_dotenv

# 🔑 Load .env file into environment
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

response = client.chat.completions.create(
    model=os.getenv("OPENROUTER_MODEL"),
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say OK and nothing else."}
    ],
    temperature=0
)

print("LLM RESPONSE:")
print(response.choices[0].message.content)
