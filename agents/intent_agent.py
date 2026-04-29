# agents/intent_agent.py
import os
import json
import asyncio

from openai import OpenAI

class IntentAgent:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("OPENROUTER_API_KEY not found. Did you load .env?")

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = os.getenv(
            "OPENROUTER_MODEL",
            "allenai/olmo-3.1-32b-think:free"
        )

    SYSTEM_PROMPT = """You are an intent extraction agent for a software research pipeline.

Given a project description, respond with ONLY valid JSON — no explanation, no markdown, no code fences.
The JSON must have exactly these keys:
{
  "assumed_project_type": "<string: category of the software>",
  "key_concepts": ["<string>", ...],
  "search_queries": ["<string>", "<string>", "<string>"],
  "assumptions": ["<string>", ...]
}"""

    async def run(self, prompt: str):
        loop = asyncio.get_running_loop()

        # Run sync OpenRouter call in executor
        response = await loop.run_in_executor(
            None,
            lambda: self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                response_format={"type": "json_object"}
            )
        )

        # response.choices[0].message.content is a string
        text_output = response.choices[0].message.content

        # Attempt to parse JSON from the LLM output
        try:
            data = json.loads(text_output)
            return data
        except json.JSONDecodeError:
            # fallback to raw string
            return {
                "assumed_project_type": text_output,
                "key_concepts": [],
                "search_queries": [],
                "assumptions": []
            }
# ✅ Create a ready-to-use instance for imports

intent_agent = IntentAgent()
