import asyncio
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

from dotenv import load_dotenv
load_dotenv()

from schemas.project_context import ProjectContext
from agents.intent_agent import intent_agent
from agents.research_agent import web_search_tool
from utils.markdown_generator import generate_srs_markdown


# ============================================================
# MOCK DATA (PRESERVED — COMMENTED OUT)
# ============================================================

# USE_MOCK = True

# MOCK_INTENT_OUTPUT = {
#     "assumed_project_type": "Social media scheduling SaaS",
#     "key_concepts": [
#         "content scheduling",
#         "multi-platform posting",
#         "AI content generation"
#     ],
#     "search_queries": [
#         "social media scheduler SaaS",
#         "Hootsuite alternatives",
#         "AI social media post generator user reviews"
#     ],
#     "assumptions": [
#         "Target users include content creators and small businesses"
#     ]
# }

# MOCK_RESEARCH_OUTPUT = {
#     "competitors": [
#         {
#             "name": "Hootsuite",
#             "strengths": ["Multi-platform support", "Analytics"],
#             "weaknesses": ["Expensive", "Complex UI"]
#         },
#         {
#             "name": "Buffer",
#             "strengths": ["Simple interface", "Affordable"],
#             "weaknesses": ["Limited automation", "Weak AI features"]
#         }
#     ],
#     "common_features": [
#         "Post scheduling",
#         "Multi-account management",
#         "Basic analytics"
#     ],
#     "user_pain_points": [
#         "High subscription costs",
#         "Lack of intelligent content suggestions",
#         "Steep learning curve"
#     ],
#     "opportunities": [
#         "AI-powered post creation",
#         "Affordable pricing for small teams",
#         "Cleaner UX"
#     ]
# }

# MOCK_REQUIREMENTS_OUTPUT = {...}
# MOCK_SRS_OUTPUT = {...}


# ============================================================
# MAIN PIPELINE
# ============================================================

async def run_pipeline():
    print("🚀 Running Agentic Researcher Pipeline\n")

    # --------------------------------------------------------
    # 1️⃣ PROJECT CONTEXT (User Input)
    # --------------------------------------------------------
    print("Describe your project idea (press Enter twice when done):")
    lines = []
    while True:
        line = input()
        if line == "" and lines:
            break
        lines.append(line)
    project_prompt = " ".join(lines).strip()

    if not project_prompt:
        print("No input provided. Exiting.")
        return

    # --------------------------------------------------------
    # 2️⃣ INTENT AGENT (REAL LLM)
    # --------------------------------------------------------
    print("=== INTENT OUTPUT ===")
    intent_output = await intent_agent.run(project_prompt)
    print(json.dumps(intent_output, indent=2))

    # --------------------------------------------------------
    # 3️⃣ RESEARCH (TEMP: MOCK TOOL FUNCTION)
    # --------------------------------------------------------
    print("\n=== RESEARCH OUTPUT ===")
    search_query = (intent_output.get("search_queries") or ["software tools research"])[0]
    search_results = web_search_tool(search_query)

    research_output = {
        "search_results": search_results
    }

    print(json.dumps(research_output, indent=2))

    # --------------------------------------------------------
    # 4️⃣ REQUIREMENTS (TEMP STATIC PLACEHOLDER)
    # --------------------------------------------------------
    print("\n=== REQUIREMENTS OUTPUT ===")
    requirements_output = {
        "functional_requirements": [
            "Schedule posts across multiple social media platforms",
            "Generate AI-assisted post content"
        ],
        "non_functional_requirements": [
            "System response time under 2 seconds",
            "Support at least 10,000 concurrent users"
        ],
        "assumptions": [
            "Users connect at least one social media account"
        ],
        "constraints": [
            "Operate within limited cloud budget"
        ]
    }

    print(json.dumps(requirements_output, indent=2))

    # --------------------------------------------------------
    # 5️⃣ SRS STRUCTURE (INPUT TO MARKDOWN)
    # --------------------------------------------------------
    project_title = intent_output.get("assumed_project_type", "Project")
    srs_output = {
        "title": project_title,
        "introduction": (
            "This document defines the requirements for Post.it, "
            "a social media scheduling platform with AI-assisted content creation."
        ),
        "functional_requirements": requirements_output["functional_requirements"],
        "non_functional_requirements": requirements_output["non_functional_requirements"],
        "assumptions": requirements_output["assumptions"],
        "constraints": requirements_output["constraints"],
        "references": [
            "https://hootsuite.com",
            "https://buffer.com"
        ]
    }

    print("\n=== SRS OUTPUT ===")
    print(json.dumps(srs_output, indent=2))

    # --------------------------------------------------------
    # 6️⃣ MARKDOWN GENERATION
    # --------------------------------------------------------
    md_path = generate_srs_markdown(srs_output)
    print(f"\n✅ SRS Markdown generated at: {md_path}")


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    asyncio.run(run_pipeline())
