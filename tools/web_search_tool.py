import os
from typing import List, Dict
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])


class WebSearchTool:
    def search(self, query: str, num_results: int = 5) -> List[Dict]:
        response = _client.search(query, max_results=num_results)
        return [
            {
                "title": r.get("title", ""),
                "url": r.get("url", ""),
                "snippet": r.get("content", ""),
            }
            for r in response.get("results", [])
        ]
