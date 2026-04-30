import os
import json
import asyncio

from openai import OpenAI


class RequirementsAgent:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("OPENROUTER_API_KEY not found. Did you load .env?")

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = os.getenv("OPENROUTER_MODEL", "allenai/olmo-3.1-32b-think:free")

    SYSTEM_PROMPT = """You are a software requirements analyst.

Given a project description, its intent analysis, and web research results, produce a structured requirements document.
Respond with ONLY valid JSON — no explanation, no markdown, no code fences.
The JSON must have exactly these keys:
{
  "functional_requirements": ["<string>", ...],
  "non_functional_requirements": ["<string>", ...],
  "assumptions": ["<string>", ...],
  "constraints": ["<string>", ...]
}

Base the requirements on the actual project described. Do not use generic placeholder text."""

    async def run(self, project_prompt: str, intent_output: dict, research_output: dict) -> dict:
        user_message = f"""Project description: {project_prompt}

Intent analysis:
{json.dumps(intent_output, indent=2)}

Research findings:
{json.dumps(research_output, indent=2)}

Generate realistic functional and non-functional requirements for this specific project."""

        loop = asyncio.get_running_loop()
        response = await loop.run_in_executor(
            None,
            lambda: self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=1500,
                response_format={"type": "json_object"}
            )
        )

        text_output = response.choices[0].message.content
        try:
            return json.loads(text_output)
        except json.JSONDecodeError:
            return {
                "functional_requirements": [],
                "non_functional_requirements": [],
                "assumptions": [],
                "constraints": []
            }


requirements_agent = RequirementsAgent()
