from strands import Agent
from schemas.requirements_output import RequirementsOutput


requirements_agent = Agent(
    name="Requirements Agent",
    system_prompt="""
You translate research insights into software requirements.
Generate clear, testable functional and non-functional requirements.
Also list assumptions and constraints.
Return structured output only.
""",
    output_type=RequirementsOutput
)
