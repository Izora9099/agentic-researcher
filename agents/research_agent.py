# agents/research_agent.py

from strands import Agent
from tools.web_search_tool import WebSearchTool

# instance of the class
web_search_instance = WebSearchTool()

# callable tool function
def web_search_tool(query: str, num_results: int = 5):
    """Callable tool for Strands Agent"""
    return web_search_instance.search(query, num_results)

# add metadata
web_search_tool.name = "web_search"
web_search_tool.description = "Mock web search tool"

# Research Agent
research_agent = Agent(
    name="Research Agent",
    system_prompt="""
You research existing products and user sentiment.
Use the provided web search tool to gather competitor info, features, and user feedback.
Return structured output only.
""",
    tools=[web_search_tool]
)
