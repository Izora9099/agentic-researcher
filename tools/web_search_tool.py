# tools/web_search_tool.py

from typing import List, Dict

class WebSearchTool:
    """Mock web search tool for testing."""

    def search(self, query: str, num_results: int = 5) -> List[Dict]:
        print(f"[WebSearchTool] Mock search for: {query}")
        results = [
            {"title": f"{query} - Example Result 1", "url": "https://example.com/1", "snippet": "Snippet 1"},
            {"title": f"{query} - Example Result 2", "url": "https://example.com/2", "snippet": "Snippet 2"},
        ]
        return results[:num_results]
