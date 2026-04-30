import asyncio
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

from dotenv import load_dotenv
load_dotenv()

from schemas.project_context import ProjectContext
from agents.intent_agent import intent_agent
from agents.research_agent import research_agent
from agents.requirements_agent import requirements_agent
from agents.srs_agent import srs_agent
from utils.markdown_generator import generate_srs_markdown


# ============================================================
# INPUT HELPERS
# ============================================================

def collect_optional_list(prompt: str) -> list:
    """Prompt for a comma-separated list; return empty list if skipped."""
    raw = input(prompt).strip()
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def collect_project_context() -> ProjectContext:
    print("=== PROJECT DETAILS ===")
    print("(Optional fields can be left blank — press Enter to skip)\n")

    name = input("Project name: ").strip()
    while not name:
        name = input("Project name (required): ").strip()

    print("\nDescribe your project idea (press Enter twice when done):")
    lines = []
    while True:
        line = input()
        if line == "" and lines:
            break
        lines.append(line)
    description = " ".join(lines).strip()

    target_users = collect_optional_list("\nTarget users (comma-separated, e.g. 'freelancers, SMBs'): ")
    platforms = collect_optional_list("Platforms (e.g. 'web, mobile, desktop'): ")
    constraints = collect_optional_list("Known constraints (e.g. 'GDPR compliance, $5k budget'): ")
    goals = collect_optional_list("Key goals (e.g. 'reduce churn, launch MVP in 3 months'): ")

    return ProjectContext(
        name=name,
        description=description,
        target_users=target_users,
        platforms=platforms,
        constraints=constraints,
        goals=goals,
    )


# ============================================================
# MAIN PIPELINE
# ============================================================

async def run_pipeline():
    print("🚀 Agentic Researcher — SRS Generator\n")

    # --------------------------------------------------------
    # 1️⃣ PROJECT CONTEXT (User Input)
    # --------------------------------------------------------
    context = collect_project_context()

    if not context.description:
        print("No project description provided. Exiting.")
        return

    project_prompt = context.to_prompt()
    print(f"\n--- Project context built ---\n{project_prompt}\n")

    # --------------------------------------------------------
    # 2️⃣ INTENT AGENT
    # --------------------------------------------------------
    print("=== INTENT OUTPUT ===")
    intent_output = await intent_agent.run(project_prompt)
    print(json.dumps(intent_output, indent=2))

    # --------------------------------------------------------
    # 3️⃣ RESEARCH AGENT (all search queries)
    # --------------------------------------------------------
    print("\n=== RESEARCH OUTPUT ===")
    search_queries = intent_output.get("search_queries") or [f"{context.name} software"]
    print(f"Running {len(search_queries)} search queries: {search_queries}")
    research_output = await research_agent.run(search_queries)
    print(json.dumps(research_output, indent=2))

    # --------------------------------------------------------
    # 4️⃣ REQUIREMENTS AGENT
    # --------------------------------------------------------
    print("\n=== REQUIREMENTS OUTPUT ===")
    requirements_output = await requirements_agent.run(
        project_prompt=project_prompt,
        intent_output=intent_output,
        research_output=research_output
    )
    print(json.dumps(requirements_output, indent=2))

    # --------------------------------------------------------
    # 5️⃣ SRS AGENT
    # --------------------------------------------------------
    print("\n=== SRS OUTPUT ===")
    srs_output = await srs_agent.run(
        project_title=context.name,
        requirements_output=requirements_output,
        research_output=research_output
    )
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
