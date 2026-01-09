# agents/intent_agent.py
import os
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

    async def run(self, prompt: str):
        import asyncio
        loop = asyncio.get_running_loop()

        # Run sync OpenRouter call in executor
        response = await loop.run_in_executor(
            None,
            lambda: self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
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
