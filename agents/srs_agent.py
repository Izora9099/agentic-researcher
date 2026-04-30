import os
import json
import asyncio

from openai import OpenAI


class SRSAgent:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("OPENROUTER_API_KEY not found. Did you load .env?")

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = os.getenv("OPENROUTER_MODEL", "allenai/olmo-3.1-32b-think:free")

    SYSTEM_PROMPT = """You are a software architect writing a Software Requirements Specification (SRS).

Given a project title, requirements, and research references, produce a structured SRS document.
Respond with ONLY valid JSON — no explanation, no markdown, no code fences.
The JSON must have exactly these keys:
{
  "title": "<string>",
  "introduction": "<string: 2-3 sentences describing the system>",
  "functional_requirements": ["<string>", ...],
  "non_functional_requirements": ["<string>", ...],
  "assumptions": ["<string>", ...],
  "constraints": ["<string>", ...],
  "references": ["<url or citation>", ...]
}

Write the introduction and all content specifically for the project described. Do not use generic placeholder text."""

    async def run(self, project_title: str, requirements_output: dict, research_output: dict) -> dict:
        references = research_output.get("source_urls", [])

        user_message = f"""Project title: {project_title}

Requirements:
{json.dumps(requirements_output, indent=2)}

Reference URLs from research:
{json.dumps(references, indent=2)}

Generate a complete SRS for this project."""

        loop = asyncio.get_running_loop()
        response = await loop.run_in_executor(
            None,
            lambda: self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=2000,
                response_format={"type": "json_object"}
            )
        )

        text_output = response.choices[0].message.content
        try:
            return json.loads(text_output)
        except json.JSONDecodeError:
            return {
                "title": project_title,
                "introduction": "",
                "functional_requirements": requirements_output.get("functional_requirements", []),
                "non_functional_requirements": requirements_output.get("non_functional_requirements", []),
                "assumptions": requirements_output.get("assumptions", []),
                "constraints": requirements_output.get("constraints", []),
                "references": references
            }


srs_agent = SRSAgent()
