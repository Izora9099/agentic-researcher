# tools/web_search_tool.py
import requests

class WebSearchTool:
    def __init__(self, api_key):
        self.api_key = api_key

    def search(self, query, num_results=5):
        # Example using SerpAPI
        # (Replace with actual API call)
        return [
            {"title": "Example Result", "url": "https://example.com", "snippet": "Example snippet"}
        ]
