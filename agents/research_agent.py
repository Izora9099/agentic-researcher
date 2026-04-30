import os
import json
import asyncio

from openai import OpenAI
from strands import Agent
from strands.tools import tool
from tools.web_search_tool import WebSearchTool

_web_search_instance = WebSearchTool()


@tool
def web_search_tool(query: str, num_results: int = 5) -> list:
    """Search the web for information about a given query."""
    return _web_search_instance.search(query, num_results)


class ResearchAgent:
    SYSTEM_PROMPT = """You are a market research analyst for a software product pipeline.

Given raw web search results gathered across multiple queries, extract structured competitive intelligence.
Respond with ONLY valid JSON — no explanation, no markdown, no code fences.
The JSON must have exactly these keys:
{
  "competitors": [
    {"name": "<string>", "strengths": ["<string>", ...], "weaknesses": ["<string>", ...]}
  ],
  "common_features": ["<string>", ...],
  "user_pain_points": ["<string>", ...],
  "opportunities": ["<string>", ...]
}

Base your analysis strictly on the search results provided. Be specific and factual."""

    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("OPENROUTER_API_KEY not found. Did you load .env?")
        self.client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")
        self.model = os.getenv("OPENROUTER_MODEL", "allenai/olmo-3.1-32b-think:free")
        self._searcher = WebSearchTool()

    async def run(self, search_queries: list) -> dict:
        """Run all search queries, deduplicate results, synthesize into ResearchOutput."""
        loop = asyncio.get_running_loop()

        # Run all queries and collect unique results
        all_results = []
        seen_urls = set()
        for query in search_queries:
            results = await loop.run_in_executor(
                None, lambda q=query: self._searcher.search(q, num_results=5)
            )
            for r in results:
                if r["url"] not in seen_urls:
                    seen_urls.add(r["url"])
                    all_results.append(r)

        source_urls = [r["url"] for r in all_results]

        if not all_results:
            return {
                "competitors": [],
                "common_features": [],
                "user_pain_points": [],
                "opportunities": [],
                "source_urls": []
            }

        user_message = f"""Analyze these web search results and extract competitive intelligence:

{json.dumps(all_results, indent=2)}

Identify named competitors, common product features in the space, user pain points, and market opportunities."""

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
            data = json.loads(text_output)
        except json.JSONDecodeError:
            data = {
                "competitors": [],
                "common_features": [],
                "user_pain_points": [],
                "opportunities": []
            }

        data["source_urls"] = source_urls
        return data


research_agent = ResearchAgent()
