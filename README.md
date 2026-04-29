# Agentic Researcher

An agentic pipeline that takes a plain-English project idea and produces a
structured Software Requirements Specification (SRS) document. The system uses
LLM agents to understand intent, research the space, synthesise requirements,
and write professional documentation — automatically.

---

## Table of Contents

1. [What This System Does](#what-this-system-does)
2. [Pipeline Architecture](#pipeline-architecture)
3. [Current Status](#current-status)
4. [Prerequisites](#prerequisites)
5. [Setup](#setup)
6. [Environment Variables](#environment-variables)
7. [Running the System](#running-the-system)
8. [Project Structure](#project-structure)
9. [Working Cross-Platform](#working-cross-platform)
10. [Choosing a Free LLM Model](#choosing-a-free-llm-model)
11. [Roadmap](#roadmap)

---

## What This System Does

You describe a software idea in plain English. The system runs it through a
multi-stage agentic pipeline and outputs a Markdown SRS document to the
`outputs/` folder. The document covers project type, key concepts, competitive
research, functional requirements, non-functional requirements, assumptions, and
constraints.

**Example input:**
> A task management app for remote teams with AI-powered prioritisation and
> Slack integration.

**Example output:** `outputs/Task_Management_Application_SRS_20260429_183000.md`

---

## Pipeline Architecture

The system is a sequential four-stage agentic pipeline. Each stage passes
structured data to the next.

```
User Input (plain text)
        │
        ▼
┌─────────────────────┐
│   1. Intent Agent   │  Extracts: project type, key concepts,
│   (OpenRouter LLM)  │  search queries, assumptions
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  2. Research Agent  │  Searches the web for: competitors,
│  (Web Search Tool)  │  user reviews, existing solutions,
│                     │  pain points, market opportunities
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│ 3. Requirements     │  Synthesises research into functional
│    Agent            │  and non-functional requirements,
│  (Strands Agent)    │  assumptions, and constraints
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  4. SRS Agent       │  Structures everything into a formal
│  (Strands Agent)    │  SRS document schema
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│ Markdown Generator  │  Writes a timestamped .md file to
│  (utils/)           │  outputs/ named after the project
└─────────────────────┘
```

### Data schemas

Each stage communicates via Pydantic models defined in `schemas/`:

| Schema | Fields |
|---|---|
| `IntentOutput` | `assumed_project_type`, `key_concepts`, `search_queries`, `assumptions` |
| `ResearchOutput` | `competitors`, `common_features`, `user_pain_points`, `opportunities` |
| `RequirementsOutput` | `functional_requirements`, `non_functional_requirements`, `assumptions`, `constraints` |
| `SRSOutput` | `title`, `introduction`, sections for each requirement category |

---

## Current Status

Be aware of what is real and what is placeholder before working on this system.

| Stage | Status | Notes |
|---|---|---|
| Intent Agent | **Working** | Calls OpenRouter LLM, extracts structured JSON |
| Web Search | **Mocked** | Returns fake hardcoded results — no real network call |
| Research Agent | **Defined, not wired** | Strands Agent exists but is not called in the pipeline |
| Requirements Agent | **Defined, not wired** | Strands Agent exists but is not called in the pipeline |
| SRS Agent | **Defined, not wired** | Strands Agent exists but is not called in the pipeline |
| Markdown Output | **Working** | Writes a real `.md` file to `outputs/` |

The pipeline currently produces a useful output, but stages 2–4 use static
placeholder data. Real web search (Tavily) and full agent wiring are the next
milestones. See [Roadmap](#roadmap).

---

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.11 or higher | The `.venv` in this repo uses Python 3.13 |
| pip | Any recent | Comes with Python |
| OpenRouter account | — | Free tier is sufficient |
| Git | Any | For version control |

> **Do not use the system Python on Windows.** The system Python may be an
> older version (e.g. 3.8) that does not have any project packages installed.
> Always use the virtual environment described in [Setup](#setup).

---

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd agentic-researcher
```

### 2. Create and activate the virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

You will see `(.venv)` at the start of your terminal prompt when the
environment is active. You must activate it every time you open a new terminal.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a file named `.env` in the project root with the following contents:

```env
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=meta-llama/llama-3.3-70b-instruct:free
```

See [Environment Variables](#environment-variables) for details and
[Choosing a Free LLM Model](#choosing-a-free-llm-model) for model options.

---

## Environment Variables

All configuration lives in `.env` in the project root. This file is **not
committed to git** (it is listed in `.gitignore`).

| Variable | Required | Description |
|---|---|---|
| `OPENROUTER_API_KEY` | Yes | Your OpenRouter API key. Get one free at openrouter.ai |
| `OPENROUTER_MODEL` | No | The model to use. Defaults to `allenai/olmo-3.1-32b-think:free` if not set |
| `TAVILY_API_KEY` | Not yet | Will be required once real web search is implemented |

### Getting an OpenRouter API key

1. Go to [openrouter.ai](https://openrouter.ai) and create a free account
2. Navigate to **Keys** in your dashboard
3. Create a new key and paste it into `.env`

The free tier gives you access to a wide range of free models (marked `:free`)
with no credit card required.

---

## Running the System

Make sure your virtual environment is active, then:

```bash
python main.py
```

You will be prompted to describe your project:

```
🚀 Running Agentic Researcher Pipeline

Describe your project idea (press Enter twice when done):
A booking platform for freelance photographers with AI-powered
portfolio matching and integrated payments.
                    ← press Enter on a blank line to submit
```

The pipeline runs and prints each stage's output to the terminal. When
complete, the SRS document is saved to the `outputs/` folder:

```
✅ SRS Markdown generated at: outputs/Freelance_Photography_Platform_SRS_20260429_183000.md
```

### Troubleshooting

**`ModuleNotFoundError`** — You are using the system Python, not the venv.
Activate the virtual environment first (see [Setup](#setup) step 2).

**`OPENROUTER_API_KEY not found`** — You have not created a `.env` file, or it
is in the wrong directory. It must be in the project root alongside `main.py`.

**`429 Rate Limited`** — The free model is temporarily overloaded upstream.
Wait 60 seconds and try again, or switch to a different free model in `.env`.
See [Choosing a Free LLM Model](#choosing-a-free-llm-model).

**`402 Payment Required`** — The model you selected requires credits. Switch to
a model with a `:free` suffix in `.env`.

---

## Project Structure

```
agentic-researcher/
│
├── main.py                     # Entry point. Runs the full pipeline.
│
├── agents/                     # One file per pipeline agent
│   ├── intent_agent.py         # Stage 1: Extracts structured intent from user input
│   ├── research_agent.py       # Stage 2: Web research (currently mocked)
│   ├── requirements_agent.py   # Stage 3: Synthesises requirements (defined, not wired)
│   └── srs_agent.py            # Stage 4: Formats the SRS document (defined, not wired)
│
├── schemas/                    # Pydantic models for inter-agent data
│   ├── project_context.py      # Input schema
│   ├── intent_output.py        # Output of Intent Agent
│   ├── research_output.py      # Output of Research Agent
│   ├── requirements_output.py  # Output of Requirements Agent
│   └── srs_output.py           # Output of SRS Agent
│
├── tools/                      # Tools available to agents
│   ├── web_search_tool.py      # Web search tool (currently returns mock data)
│   └── web_search.py           # Stub — not in use
│
├── utils/
│   └── markdown_generator.py   # Converts SRS JSON to a formatted Markdown file
│
├── outputs/                    # Generated SRS documents land here (git-ignored)
│
├── document/                   # Placeholder for future document assembly logic
│
├── orchestrator.py             # Placeholder for future orchestration logic
├── test_llm.py                 # Standalone script to verify OpenRouter connectivity
│
├── .env                        # Local config — NOT committed (contains API keys)
├── .gitattributes              # Enforces LF line endings across platforms
├── .gitignore
└── requirements.txt            # All Python dependencies, pinned
```

### Key files to understand first

If you are new to the project, read these files in this order:

1. `main.py` — understand the pipeline flow end to end
2. `agents/intent_agent.py` — the only fully wired agent; good reference for how agents work here
3. `schemas/` — understand the data contracts between stages
4. `tools/web_search_tool.py` — understand what needs replacing with a real API
5. `utils/markdown_generator.py` — understand how the final output is produced

---

## Working Cross-Platform

This project is developed on both Windows and Debian Linux. The setup is
designed to work cleanly on both without manual changes.

### What is handled automatically

- **Line endings**: `.gitattributes` enforces LF in the repository. Git handles
  conversion transparently on checkout for both platforms.
- **Windows-only packages**: `pywin32` in `requirements.txt` uses a platform
  marker (`; sys_platform == "win32"`) so pip silently skips it on Linux.

### What you must do on each machine

Create a fresh `.venv` on each machine using that machine's Python. Do this
once per machine after cloning:

```bash
# Windows
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Debian / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Never commit the `.venv` folder — it is machine-specific and listed in
`.gitignore`.

---

## Choosing a Free LLM Model

The system uses OpenRouter to access LLMs. Free models (`:free` suffix) are
available but can be rate-limited during peak hours. To list all currently
available free models on your account:

```bash
python - <<'EOF'
import os, requests
from dotenv import load_dotenv
load_dotenv()
r = requests.get(
    "https://openrouter.ai/api/v1/models",
    headers={"Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}"}
)
for m in r.json()["data"]:
    if ":free" in m["id"]:
        print(m["id"])
EOF
```

Recommended models for this system (good JSON instruction following):

| Model | Notes |
|---|---|
| `meta-llama/llama-3.3-70b-instruct:free` | Strong, follows JSON instructions reliably |
| `openai/gpt-oss-20b:free` | Reliable fallback when others are rate-limited |
| `google/gemma-3-27b-it:free` | Good general purpose |

Set your chosen model in `.env`:

```env
OPENROUTER_MODEL=meta-llama/llama-3.3-70b-instruct:free
```

If you hit a 429 error, wait a minute or switch to a different model.

---

## Roadmap

The following work is planned in rough priority order.

### Next — Real Web Search

Replace the mock `WebSearchTool` with a real integration using the
[Tavily API](https://tavily.com) (free tier: 1,000 searches/month). Tavily
fetches and extracts full page content from search results, making it suitable
for feeding directly into LLM agents. A `TAVILY_API_KEY` environment variable
will be added once this is implemented.

### Then — Wire Up the Full Agent Pipeline

`requirements_agent.py` and `srs_agent.py` are defined but not yet called in
`main.py`. Once real research data is flowing, these agents will be activated
to synthesise requirements and generate the SRS from actual research findings
rather than static placeholder data.

### Then — Richer SRS Output

The current SRS is a flat Markdown document. The intended final output is a
comprehensive stakeholder-grade document that includes:

- Executive summary
- Competitive landscape section drawn from real research
- User personas and pain points sourced from reviews and forums
- Prioritised feature list with rationale
- Technical constraints and integration notes
- References with links to actual sources found during research

### Future

- Web UI for input and document preview
- PDF export
- Multiple output formats (DOCX, Confluence-compatible Markdown)
